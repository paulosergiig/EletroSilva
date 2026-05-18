from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from customers.models import Customer
from equipment.models import Equipment

from .models import ServiceOrder


class ServiceOrderFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tec", password="senha123forte")
        self.customer = Customer.objects.create(full_name="Carlos", phone_primary="11999999999")
        self.equipment = Equipment.objects.create(
            customer=self.customer,
            equipment_type="ar-condicionado",
            brand="LG",
            model="Dual Inverter",
        )
        self.client.login(username="tec", password="senha123forte")

    def test_create_service_order(self):
        response = self.client.post(
            reverse("service_orders:create"),
            {
                "customer": self.customer.pk,
                "equipment": self.equipment.pk,
                "assigned_to": self.user.pk,
                "service_type": "diagnostico",
                "status": "aberta",
                "priority": "normal",
                "complaint": "Não está gelando.",
                "estimated_value": "250.00",
                "discount_value": "10.00",
            },
        )
        self.assertEqual(response.status_code, 302)
        order = ServiceOrder.objects.get()
        self.assertEqual(order.final_value, 240)

    def test_generate_pdf(self):
        order = ServiceOrder.objects.create(
            customer=self.customer,
            equipment=self.equipment,
            assigned_to=self.user,
            created_by=self.user,
            complaint="Teste",
        )
        response = self.client.get(reverse("service_orders:pdf", args=[order.pk]))
        self.assertEqual(response.status_code, 200)
