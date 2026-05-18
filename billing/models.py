from decimal import Decimal

from django.db import models
from django.urls import reverse


class PaymentEntry(models.Model):
    class PaymentMethod(models.TextChoices):
        PIX = "pix", "Pix"
        CASH = "dinheiro", "Dinheiro"
        CARD = "cartao", "Cartão"
        TRANSFER = "transferencia", "Transferência"
        BOLETO = "boleto", "Boleto"
        OTHER = "outro", "Outro"

    class PaymentStatus(models.TextChoices):
        PENDING = "pendente", "Pendente"
        PARTIAL = "parcial", "Parcial"
        PAID = "recebido", "Recebido"
        CANCELED = "cancelado", "Cancelado"

    service_order = models.ForeignKey(
        "service_orders.ServiceOrder",
        on_delete=models.CASCADE,
        related_name="payments",
        verbose_name="ordem de serviço",
    )
    payment_method = models.CharField(
        "forma de pagamento",
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.PIX,
    )
    status = models.CharField(
        "status do recebimento",
        max_length=15,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
    )
    amount_due = models.DecimalField(
        "valor previsto",
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    amount_received = models.DecimalField(
        "valor recebido",
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    due_date = models.DateField("vencimento", null=True, blank=True)
    received_at = models.DateField("recebido em", null=True, blank=True)
    notes = models.TextField("observações", blank=True)
    created_at = models.DateTimeField("criado em", auto_now_add=True)
    updated_at = models.DateTimeField("atualizado em", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "recebimento"
        verbose_name_plural = "recebimentos"

    def __str__(self):
        return f"Recebimento OS {self.service_order.order_number}"

    def get_absolute_url(self):
        return reverse("billing:list")
