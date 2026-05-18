from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class DashboardViewTests(TestCase):
    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("core:dashboard"))
        self.assertEqual(response.status_code, 302)

    def test_authenticated_user_sees_dashboard(self):
        user = User.objects.create_user(username="tecnico", password="senha123forte")
        self.client.login(username="tecnico", password="senha123forte")
        response = self.client.get(reverse("core:dashboard"))
        self.assertContains(response, "Painel operacional")

    def test_manifest_is_available(self):
        response = self.client.get(reverse("core:manifest"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("application/manifest+json", response["Content-Type"])
