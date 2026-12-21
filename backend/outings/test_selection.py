from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Member, Room, Venue


class SelectionTests(APITestCase):
    def setUp(self):
        self.people = [User.objects.create_user(name) for name in ("ann", "bob")]
        self.room = Room.objects.create(code="GARDEN", title="Сад", organizer=self.people[0])
        for person in self.people:
            Member.objects.create(room=self.room, user=person)
        self.url = "/api/rooms/GARDEN/"
        self.data = dict(address="Станция", lat=54, lon=37, budget=400, categories=["агропарк"])
        self.venue = Venue.objects.create(name="Сад", lat=54, lon=37, category="агропарк", avg_check=200)

    def send(self, index, action, data=None, expected=200):
        self.client.force_authenticate(self.people[index])
        response = self.client.post(self.url + action + "/", data or {}, format="json")
        self.assertEqual(response.status_code, expected, response.data)
        return response.data

    def prepare(self):
        for i in range(2):
            self.send(i, "preferences", self.data)
        return self.send(0, "recommend")

    def test_waiting_and_empty_selection(self):
        self.send(0, "preferences", dict(self.data, budget=-5), 400)
        self.send(0, "preferences", dict(self.data, categories=["кино"]), 400)
        self.send(0, "preferences", self.data)
        self.assertEqual(self.send(0, "recommend")["status"], "waiting")
        self.send(1, "preferences", dict(self.data, budget=100))
        self.assertEqual(self.send(0, "recommend")["recommendations"], [])
        self.send(1, "preferences", dict(self.data, budget=300))
        catalog = self.send(0, "recommend")
        self.assertEqual(catalog["effective_budget"], 300)
        self.assertEqual(catalog["recommendations"][0]["name"], "Сад")
        self.send(0, "preferences", self.data)
        self.room.refresh_from_db()
        self.assertIsNone(self.room.catalog)

    def test_private_preferences_and_frozen_group(self):
        self.prepare()
        self.client.force_authenticate(User.objects.create_user("other"))
        self.assertEqual(self.client.post("/api/rooms/join/", {"invitation": "GARDEN"}).status_code, 400)
        self.client.force_authenticate(self.people[1])
        self.assertNotIn("address", str(self.client.get(self.url).data))
        self.assertEqual(self.client.get(self.url + "preferences/").data["address"], "Станция")
        self.assertEqual(self.client.delete(self.url + "preferences/").status_code, 204)
        self.assertEqual(self.send(0, "recommend")["status"], "waiting")

    def test_unanimous_result(self):
        self.prepare()
        yes = {"variant_id": self.venue.pk, "liked": True}
        self.send(0, "vote", dict(yes, liked="false"), 400)
        self.send(0, "vote", dict(yes, variant_id=999), 400)
        self.send(0, "vote", yes)
        self.send(0, "preferences", self.data, 400)
        self.send(0, "result", expected=400)
        self.send(1, "vote", dict(yes, liked=False))
        self.send(1, "vote", yes)
        self.send(1, "result", expected=403)
        self.send(0, "roulette", expected=400)
        outcome = self.send(0, "result")
        self.assertEqual(outcome["status"], "match_found")
        self.assertEqual(self.client.get(self.url).data["result"], outcome)
        self.send(1, "vote", yes, 400)
        self.send(0, "roulette", expected=400)

    def test_roulette_and_catalog_snapshot(self):
        second = Venue.objects.create(name="Поле", lat=54, lon=37, category="агропарк", avg_check=200)
        self.prepare()
        admin = User.objects.create_user("admin", is_superuser=True, is_staff=True)
        self.client.force_authenticate(admin)
        self.assertEqual(self.client.delete(f"/api/venues/{second.pk}/").status_code, 400)
        second.name = "Другое название"
        second.save()
        for i in range(2):
            self.send(i, "vote", {"variant_id": self.venue.pk, "liked": False})
            self.send(i, "vote", {"variant_id": second.pk, "liked": i == 0})
        self.assertEqual(self.send(0, "result")["status"], "no_match")
        self.assertEqual(self.client.get(self.url).data["status"], "active")
        self.send(1, "roulette", expected=403)
        self.assertEqual(self.send(0, "roulette")["selected"]["name"], "Поле")
        self.assertEqual(self.client.get(self.url).data["status"], "completed")
