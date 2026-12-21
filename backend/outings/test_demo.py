from django.contrib.auth.models import User
from django.core.management import call_command
from rest_framework.test import APITestCase

from .models import Venue


class DemoTests(APITestCase):
    def test_browser(self):
        for _ in range(2):
            call_command("load_demo")
        self.assertEqual(Venue.objects.count(), 5)
        self.client.force_login(User.objects.create_user("organizer"))
        code = self.client.post("/api/rooms/", {"title": "Поездка"}).data["code"]
        for page in ["", "register/", "venues/", "rooms/", "rooms/join/", f"rooms/{code}/",
                     f"rooms/{code}/preferences/", f"rooms/{code}/vote/",
                     f"rooms/{code}/recommend/", f"rooms/{code}/result/", f"rooms/{code}/roulette/"]:
            with self.subTest(page=page):
                response = self.client.get("/api/" + page, HTTP_ACCEPT="text/html")
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "<form")
        self.client.force_login(User.objects.create_user("manager", is_superuser=True, is_staff=True))
        self.assertContains(self.client.get("/admin/outings/venue/"), "Полевая академия")
