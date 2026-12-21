from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase

from .models import Member, Preference, Room, Venue, Vote


class StorageTests(TestCase):
    def test_constraints_and_cleanup(self):
        user = get_user_model().objects.create_user("test")
        room = Room.objects.create(code="GARDEN", title="Сад", organizer=user)
        member = Member.objects.create(room=room, user=user)
        venue = Venue.objects.create(name="Сад", lat=55, lon=37, category="агропарк", avg_check=200)
        Vote.objects.create(member=member, venue=venue, liked=True)
        for model, data in [
            (Member, dict(room=room, user=user)),
            (Vote, dict(member=member, venue=venue, liked=False)),
            (Preference, dict(member=member, address="Сад", lat=55, lon=37,
                              budget=0, categories=["агропарк"])),
        ]:
            with self.assertRaises(IntegrityError), transaction.atomic():
                model.objects.create(**data)
        room.delete()
        self.assertFalse(Member.objects.exists())
        self.assertFalse(Vote.objects.exists())
        self.assertTrue(Venue.objects.exists())
