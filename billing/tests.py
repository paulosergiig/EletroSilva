from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from customers.models import Customer
from equipment.models import Equipment
from service_orders.models import ServiceOrder

from .models import PaymentEntry


class BillingFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="financeiro", password="senha123forte")
        customer = Customer.objects.create(full_name="Paula", phone_primary="11999999999")
        equipment = Equipment.objects.create(customer=customer, equipment_type="geladeira", brand="Electrolux")
        self.order = ServiceOrder.objects.create(customer=customer, equipment=equipment, complaint="Teste")
        self.client.login(username="financeiro", password="senha123forte")

    def test_create_payment(self):
        response = self.client.post(
            reverse("billing:create"),
            {
                "service_order": self.order.pk,
                "payment_method": "pix",
                "status": "pendente",
                "amount_due": "350.00",
                "amount_received": "0.00",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(PaymentEntry.objects.count(), 1)
