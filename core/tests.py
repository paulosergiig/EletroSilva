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
        self.assertContains(response, f'action="{reverse("logout")}"')
        self.assertContains(response, 'method="post"')

    def test_logout_uses_post_and_ends_session(self):
        User.objects.create_user(username="tecnico", password="senha123forte")
        self.client.login(username="tecnico", password="senha123forte")

        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("login"))
        self.assertEqual(response["Clear-Site-Data"], '"cache", "storage"')
        response = self.client.get(reverse("core:dashboard"))
        self.assertRedirects(response, f'{reverse("login")}?next={reverse("core:dashboard")}')

    def test_logout_accepts_cached_get_link(self):
        User.objects.create_user(username="tecnico", password="senha123forte")
        self.client.login(username="tecnico", password="senha123forte")

        response = self.client.get(reverse("logout"))

        self.assertRedirects(response, reverse("login"))
        self.assertEqual(response["Clear-Site-Data"], '"cache", "storage"')
        response = self.client.get(reverse("core:dashboard"))
        self.assertRedirects(response, f'{reverse("login")}?next={reverse("core:dashboard")}')

    def test_manifest_is_available(self):
        response = self.client.get(reverse("core:manifest"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("application/manifest+json", response["Content-Type"])
