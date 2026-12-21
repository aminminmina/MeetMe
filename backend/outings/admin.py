from django.contrib import admin

from .models import Member, Preference, Room, Venue, Vote


@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "avg_check")
    search_fields = ("name",)
    list_filter = ("category",)

    def has_delete_permission(self, request, obj=None):
        # Удаление через API проверяет ссылки внутри снимков каталога.
        return False


@admin.register(Member, Preference, Room, Vote)
class SessionAdmin(admin.ModelAdmin):
    """Изменения проходят через сценарии комнаты."""

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
