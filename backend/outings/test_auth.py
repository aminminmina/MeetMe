import secrets

from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient


class RegistrationTests(TestCase):
    def test_registration_login_and_logout(self):
        client = APIClient(enforce_csrf_checks=True)
        data = {"username": "tourist", "password": secrets.token_urlsafe(24)}
        response = client.post("/api/register/", dict(data, is_staff=True, is_superuser=True), format="json")
        self.assertEqual(response.status_code, 201)
        self.assertNotIn("password", response.data)
        user = User.objects.get()
        self.assertFalse(user.is_staff or user.is_superuser)
        self.assertTrue(user.check_password(data["password"]))
        self.assertEqual(client.post("/api/register/", data).status_code, 400)
        url = "/api/auth/login/"
        self.assertEqual(client.get(url).status_code, 200)
        self.assertEqual(client.post(url, data).status_code, 403)
        data["csrfmiddlewaretoken"] = client.cookies["csrftoken"].value
        self.assertEqual(client.post(url, data).status_code, 302)
        self.assertIn("_auth_user_id", client.session)
        client.post("/api/auth/logout/", {"csrfmiddlewaretoken": client.cookies["csrftoken"].value})
        self.assertNotIn("_auth_user_id", client.session)

    def test_weak_password(self):
        response = self.client.post("/api/register/", {"username": "guest", "password": "1"})
        self.assertEqual(response.status_code, 400)
        self.assertFalse(User.objects.exists())
