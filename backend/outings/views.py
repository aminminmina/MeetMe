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
