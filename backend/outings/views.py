from rest_framework import generics, permissions

from .serializers import RegistrationSerializer


class RegisterView(generics.CreateAPIView):
    """Создайте учётную запись и войдите через ссылку вверху страницы."""

    permission_classes = [permissions.AllowAny]
    serializer_class = RegistrationSerializer
