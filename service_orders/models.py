from decimal import Decimal

from django.conf import settings
from django.db import models
from django.db.models import Max
from django.urls import reverse


def service_order_photo_path(instance, filename):
    return f"os_fotos/{instance.service_order.order_number}/{filename}"


class ServiceOrder(models.Model):
    class Status(models.TextChoices):
        OPEN = "aberta", "Aberta"
        SCHEDULED = "agendada", "Agendada"
        IN_PROGRESS = "em-atendimento", "Em atendimento"
        WAITING_PART = "aguardando-peca", "Aguardando peça"
        COMPLETED = "concluida", "Concluída"
        CANCELED = "cancelada", "Cancelada"

    class ServiceType(models.TextChoices):
        DIAGNOSIS = "diagnostico", "Diagnóstico"
        PREVENTIVE = "preventiva", "Preventiva"
        CORRECTIVE = "corretiva", "Corretiva"
        INSTALLATION = "instalacao", "Instalação"
        CLEANING = "higienizacao", "Higienização"
        RETURN = "retorno", "Retorno"

    class Priority(models.TextChoices):
        LOW = "baixa", "Baixa"
        NORMAL = "normal", "Normal"
        HIGH = "alta", "Alta"
        URGENT = "urgente", "Urgente"

    order_number = models.PositiveIntegerField("número da OS", unique=True, editable=False)
    customer = models.ForeignKey(
        "customers.Customer",
        on_delete=models.PROTECT,
        related_name="service_orders",
        verbose_name="cliente",
    )
    equipment = models.ForeignKey(
        "equipment.Equipment",
        on_delete=models.PROTECT,
        related_name="service_orders",
        verbose_name="equipamento",
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="assigned_service_orders",
        null=True,
        blank=True,
        verbose_name="técnico responsável",
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="created_service_orders",
        null=True,
        blank=True,
        verbose_name="criado por",
    )
    service_type = models.CharField(
        "tipo de atendimento",
        max_length=20,
        choices=ServiceType.choices,
        default=ServiceType.DIAGNOSIS,
    )
    status = models.CharField(
        "status",
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN,
    )
    priority = models.CharField(
        "prioridade",
        max_length=12,
        choices=Priority.choices,
        default=Priority.NORMAL,
    )
    complaint = models.TextField("problema relatado")
    diagnosis = models.TextField("diagnóstico", blank=True)
    solution = models.TextField("solução aplicada", blank=True)
    parts_used = models.TextField("peças e materiais", blank=True)
    internal_notes = models.TextField("observações internas", blank=True)
    estimated_value = models.DecimalField(
        "valor estimado",
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    discount_value = models.DecimalField(
        "desconto",
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    final_value = models.DecimalField(
        "valor final",
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    opened_at = models.DateTimeField("aberta em", auto_now_add=True)
    scheduled_for = models.DateTimeField("agendada para", null=True, blank=True)
    started_at = models.DateTimeField("iniciada em", null=True, blank=True)
    finished_at = models.DateTimeField("concluída em", null=True, blank=True)
    created_at = models.DateTimeField("criada em", auto_now_add=True)
    updated_at = models.DateTimeField("atualizada em", auto_now=True)

    class Meta:
        ordering = ["-opened_at"]
        verbose_name = "ordem de serviço"
        verbose_name_plural = "ordens de serviço"

    def __str__(self):
        return f"OS {self.order_number} - {self.customer.full_name}"

    def save(self, *args, **kwargs):
        if not self.order_number:
            current_max = ServiceOrder.objects.aggregate(max_number=Max("order_number"))["max_number"]
            self.order_number = (current_max or 0) + 1
        self.final_value = max(Decimal("0.00"), self.estimated_value - self.discount_value)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("service_orders:detail", args=[self.pk])

    @property
    def status_badge(self):
        return {
            self.Status.OPEN: "secondary",
            self.Status.SCHEDULED: "primary",
            self.Status.IN_PROGRESS: "warning",
            self.Status.WAITING_PART: "info",
            self.Status.COMPLETED: "success",
            self.Status.CANCELED: "danger",
        }.get(self.status, "secondary")


class TechnicalNote(models.Model):
    service_order = models.ForeignKey(
        ServiceOrder,
        on_delete=models.CASCADE,
        related_name="technical_notes",
        verbose_name="ordem de serviço",
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="autor",
    )
    content = models.TextField("observação")
    created_at = models.DateTimeField("criada em", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "observação técnica"
        verbose_name_plural = "observações técnicas"

    def __str__(self):
        return f"Nota da OS {self.service_order.order_number}"


class ServiceOrderPhoto(models.Model):
    service_order = models.ForeignKey(
        ServiceOrder,
        on_delete=models.CASCADE,
        related_name="photos",
        verbose_name="ordem de serviço",
    )
    caption = models.CharField("legenda", max_length=140, blank=True)
    image = models.ImageField("foto", upload_to=service_order_photo_path)
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="enviada por",
    )
    created_at = models.DateTimeField("enviada em", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "foto da OS"
        verbose_name_plural = "fotos da OS"

    def __str__(self):
        return f"Foto da OS {self.service_order.order_number}"
