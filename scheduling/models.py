from django.conf import settings
from django.db import models
from django.urls import reverse


class ServiceVisit(models.Model):
    class Shift(models.TextChoices):
        MORNING = "manha", "Manhã"
        AFTERNOON = "tarde", "Tarde"
        EVENING = "noite", "Noite"
        FLEXIBLE = "flexivel", "Flexível"

    service_order = models.ForeignKey(
        "service_orders.ServiceOrder",
        on_delete=models.CASCADE,
        related_name="visits",
        verbose_name="ordem de serviço",
    )
    technician = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="service_visits",
        verbose_name="técnico",
    )
    scheduled_date = models.DateField("data da visita")
    shift = models.CharField("turno", max_length=12, choices=Shift.choices, default=Shift.MORNING)
    visit_address = models.CharField("endereço da visita", max_length=220)
    notes = models.TextField("observações", blank=True)
    created_at = models.DateTimeField("criada em", auto_now_add=True)
    updated_at = models.DateTimeField("atualizada em", auto_now=True)

    class Meta:
        ordering = ["scheduled_date", "shift"]
        verbose_name = "visita técnica"
        verbose_name_plural = "visitas técnicas"

    def __str__(self):
        return f"Visita OS {self.service_order.order_number} em {self.scheduled_date:%d/%m/%Y}"

    def get_absolute_url(self):
        return reverse("scheduling:list")
