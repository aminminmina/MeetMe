from django.core.management.base import BaseCommand
from django.db import transaction

from modules.preference_settings.preferences import AGRO_VENUES
from outings.models import Venue


class Command(BaseCommand):
    help = "Добавить недостающие учебные места без перезаписи справочника"

    @transaction.atomic
    def handle(self, *args, **options):
        count = 0
        for item in AGRO_VENUES:
            data = item.copy()
            data.pop("id")
            _, created = Venue.objects.get_or_create(name=data.pop("name"), defaults=data)
            count += created
        self.stdout.write(f"Добавлено мест: {count}")
