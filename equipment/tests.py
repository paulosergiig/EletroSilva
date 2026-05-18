from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from customers.models import Customer

from .models import Equipment


class EquipmentFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tec", password="senha123forte")
        self.customer = Customer.objects.create(full_name="João", phone_primary="11999999999")
        self.client.login(username="tec", password="senha123forte")

    def test_create_equipment(self):
        response = self.client.post(
            reverse("equipment:create"),
            {
                "customer": self.customer.pk,
                "equipment_type": "geladeira",
                "brand": "Brastemp",
                "model": "BRM44",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Equipment.objects.count(), 1)
