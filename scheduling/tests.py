from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from customers.models import Customer
from equipment.models import Equipment
from service_orders.models import ServiceOrder

from .models import ServiceVisit


class SchedulingFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="agenda", password="senha123forte")
        customer = Customer.objects.create(full_name="Lia", phone_primary="11999999999")
        equipment = Equipment.objects.create(customer=customer, equipment_type="freezer", brand="Consul")
        self.order = ServiceOrder.objects.create(customer=customer, equipment=equipment, complaint="Teste")
        self.client.login(username="agenda", password="senha123forte")

    def test_create_visit(self):
        response = self.client.post(
            reverse("scheduling:create"),
            {
                "service_order": self.order.pk,
                "technician": self.user.pk,
                "scheduled_date": "2026-04-10",
                "shift": "manha",
                "visit_address": "Rua Central, 100",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ServiceVisit.objects.count(), 1)
