from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class ReportsViewTests(TestCase):
    def test_excel_export_requires_login(self):
        response = self.client.get(reverse("reports:orders-xlsx"))
        self.assertEqual(response.status_code, 302)

    def test_reports_home_requires_login(self):
        response = self.client.get(reverse("reports:home"))
        self.assertEqual(response.status_code, 302)
