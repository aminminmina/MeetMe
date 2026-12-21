from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import Venue


class VenueTests(APITestCase):
    def test_permissions_and_search(self):
        url = "/api/venues/"
        data = dict(name="Медовый двор", category="экоферма", lat=54, lon=37, avg_check=200)
        self.assertEqual(self.client.get(url).status_code, 403)
        visitor = User.objects.create_user("guest")
        admin = User.objects.create_user("manager", is_staff=True, is_superuser=True)
        self.client.force_authenticate(visitor)
        self.assertEqual(self.client.post(url, data).status_code, 403)
        self.client.force_authenticate(admin)
        self.assertEqual(self.client.post(url, dict(data, lat=100)).status_code, 400)
        self.assertEqual(self.client.post(url, data).status_code, 201)
        detail = f"{url}{Venue.objects.get().pk}/"
        self.assertEqual(self.client.patch(detail, {"avg_check": 300}).status_code, 200)
        self.client.force_authenticate(visitor)
        result = self.client.get(url, {"search": "двор"}).data
        self.assertEqual(result[0]["avg_check"], 300)
        self.assertEqual(self.client.delete(detail).status_code, 403)
        self.client.force_authenticate(admin)
        self.assertEqual(self.client.delete(detail).status_code, 204)
