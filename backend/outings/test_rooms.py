from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Room


class RoomTests(APITestCase):
    def setUp(self):
        self.owner, self.guest = [User.objects.create_user(name) for name in ("owner", "guest")]
        self.client.force_authenticate(self.owner)
        self.root = "/api/rooms/"
        response = self.client.post(self.root, {"title": "Суббота"})
        self.assertEqual(response.status_code, 201)
        self.room = response.data
        self.url = self.root + self.room["code"] + "/"

    def test_isolation_and_roles(self):
        self.client.force_authenticate(self.guest)
        self.assertEqual(self.client.get(self.root).data, [])
        self.assertEqual(self.client.get(self.url).status_code, 404)
        join = self.root + "join/"
        data = {"invitation": self.room["invite_link"]}
        self.assertEqual(self.client.post(join, data).status_code, 200)
        self.assertEqual(self.client.post(join, data).status_code, 400)
        self.assertEqual(self.client.patch(self.url, {"title": "Чужая"}).status_code, 403)
        self.assertEqual(self.client.delete(self.url).status_code, 403)
        self.client.force_authenticate(self.owner)
        self.assertEqual(self.client.patch(self.url, {"title": "Воскресенье"}).status_code, 200)
        self.assertEqual(self.client.delete(self.url).status_code, 204)
        self.assertFalse(Room.objects.exists())

    def test_capacity(self):
        for i in range(6):
            self.client.force_authenticate(User.objects.create_user(f"user{i}"))
            response = self.client.post(self.root + "join/", {"invitation": self.room["code"].lower()})
            self.assertEqual(response.status_code, 200 if i < 5 else 400)
        self.assertEqual(Room.objects.get().members.count(), 6)
