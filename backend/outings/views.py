from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response

from . import services
from .serializers import (EmptySerializer, InvitationSerializer, PreferenceSerializer, RoomSerializer, VoteSerializer)
from rest_framework import filters, viewsets
from rest_framework.exceptions import ValidationError

from .models import Room, Venue
from .serializers import VenueSerializer
from rest_framework import generics, permissions

from .serializers import RegistrationSerializer


class RegisterView(generics.CreateAPIView):
    """Создайте учётную запись и войдите через ссылку вверху страницы."""

    permission_classes = [permissions.AllowAny]
    serializer_class = RegistrationSerializer

    def get(self, request):
        return Response({"detail": "Укажите имя пользователя и пароль в форме POST."})


class VenueAccess(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS or request.user.is_superuser


class VenueViewSet(viewsets.ModelViewSet):
    """Справочник агролокаций. Изменения доступны администратору."""

    queryset = Venue.objects.order_by("id")
    serializer_class = VenueSerializer
    permission_classes = [permissions.IsAuthenticated, VenueAccess]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "category"]
    ordering_fields = ["name", "avg_check"]

    def perform_destroy(self, instance):
        catalogs = Room.objects.exclude(catalog=None).values_list("catalog", flat=True)
        if instance.vote_set.exists() or any(
            v["id"] == instance.pk for catalog in catalogs for v in catalog["recommendations"]
        ):
            raise ValidationError("Место используется в комнате.")
        instance.delete()


class RoomViewSet(viewsets.ModelViewSet):
    """Мои комнаты. Для входа отправьте приглашение в /api/rooms/join/."""

    serializer_class = RoomSerializer
    lookup_field = "code"

    def get_queryset(self):
        rooms = Room.objects.select_related("organizer").prefetch_related("members__user").order_by("id")
        user = self.request.user
        if not user.is_authenticated:
            return rooms.none()
        return rooms if user.is_superuser else rooms.filter(members__user=user)

    def manager(self):
        room = self.get_object()
        user = self.request.user
        if room.organizer_id != user.pk and not user.is_superuser:
            raise PermissionDenied("Требуются права организатора или администратора.")
        return room

    def perform_update(self, serializer):
        self.manager()
        serializer.save()

    def perform_destroy(self, instance):
        self.manager()
        instance.delete()

    @action(detail=False, methods=["get", "post"], serializer_class=InvitationSerializer)
    def join(self, request):
        if request.method == "GET":
            return Response({"detail": "Укажите код или ссылку в поле invitation."})
        form = self.get_serializer(data=request.data)
        form.is_valid(raise_exception=True)
        room = services.join_room(request.user, **form.validated_data)
        return Response(RoomSerializer(room).data)

    def membership(self, room):
        member = room.members.filter(user=self.request.user).first()
        if not member:
            raise PermissionDenied("Нужно вступить в комнату.")
        return member

    @action(detail=True, methods=["get", "post", "put", "delete"], serializer_class=PreferenceSerializer)
    def preferences(self, request, code=None):
        """Собственные настройки. Для записи передайте все поля."""
        room = self.get_object()
        member = self.membership(room)
        if request.method == "GET":
            return Response(self.get_serializer(member.preference).data if hasattr(member, "preference") else {})
        if request.method == "DELETE":
            services.preferences(room, member, None)
            return Response(status=204)
        form = self.get_serializer(data=request.data)
        form.is_valid(raise_exception=True)
        services.preferences(room, member, form.validated_data)
        return Response(self.get_serializer(member.preference).data)

    @action(detail=True, methods=["get", "post"], serializer_class=EmptySerializer)
    def recommend(self, request, code=None):
        """Сформировать каталог для группы."""
        room = self.get_object()
        if request.method == "GET":
            return Response(room.catalog or {})
        return Response(services.recommend(room))

    @action(detail=True, methods=["get", "post"], serializer_class=VoteSerializer)
    def vote(self, request, code=None):
        """Мои оценки. Повторный голос заменяет предыдущую оценку."""
        room = self.get_object()
        member = self.membership(room)
        if request.method == "GET":
            return Response([{"variant_id": v.venue_id, "liked": v.liked} for v in member.votes.all()])
        form = self.get_serializer(data=request.data)
        form.is_valid(raise_exception=True)
        return Response(services.vote(room, member, **form.validated_data))

    @action(detail=True, methods=["get", "post"], serializer_class=EmptySerializer)
    def result(self, request, code=None):
        """Проверить единогласие по всем оценкам."""
        if request.method == "GET":
            return Response(self.get_object().result or {})
        return Response(services.finish(self.manager()))

    @action(detail=True, methods=["get", "post"], serializer_class=EmptySerializer)
    def roulette(self, request, code=None):
        """Выбрать одно из мест с максимальной поддержкой."""
        if request.method == "GET":
            return Response(self.get_object().result or {})
        return Response(services.finish(self.manager(), roulette=True))
