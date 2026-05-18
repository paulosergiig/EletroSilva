from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Customer


class CustomerFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="atendente", password="senha123forte")
        self.client.login(username="atendente", password="senha123forte")

    def test_create_customer(self):
        response = self.client.post(
            reverse("customers:create"),
            {
                "full_name": "Maria Silva",
                "document_type": "cpf",
                "document_number": "12345678900",
                "phone_primary": "11999999999",
                "city": "São Paulo",
                "state": "SP",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Customer.objects.count(), 1)
