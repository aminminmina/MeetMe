from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response

from . import services
from .serializers import RoomSerializer, InvitationSerializer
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

    @action(detail=False, methods=["post"], serializer_class=InvitationSerializer)
    def join(self, request):
        form = self.get_serializer(data=request.data)
        form.is_valid(raise_exception=True)
        room = services.join_room(request.user, **form.validated_data)
        return Response(RoomSerializer(room).data)
