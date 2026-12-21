from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import RegisterView, RoomViewSet, VenueViewSet

router = DefaultRouter()
router.register("rooms", RoomViewSet, basename="room")
router.register("venues", VenueViewSet)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("", include(router.urls)),
]
