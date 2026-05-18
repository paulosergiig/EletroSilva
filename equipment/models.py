from django.db import models
from django.urls import reverse


class Equipment(models.Model):
    class EquipmentType(models.TextChoices):
        AIR_CONDITIONER = "ar-condicionado", "Ar-condicionado"
        FRIDGE = "geladeira", "Geladeira"
        FREEZER = "freezer", "Freezer"
        WATER_COOLER = "bebedouro", "Bebedouro"
        WINE_CELLAR = "adega", "Adega"
        COLD_ROOM = "camara-fria", "Câmara fria"
        OTHER = "outro", "Outro"

    customer = models.ForeignKey(
        "customers.Customer",
        on_delete=models.CASCADE,
        related_name="equipment_items",
        verbose_name="cliente",
    )
    equipment_type = models.CharField(
        "tipo de equipamento",
        max_length=30,
        choices=EquipmentType.choices,
    )
    brand = models.CharField("marca", max_length=80)
    model = models.CharField("modelo", max_length=120, blank=True)
    serial_number = models.CharField("número de série", max_length=80, blank=True)
    installation_site = models.CharField("local de instalação", max_length=180, blank=True)
    cooling_capacity = models.CharField("capacidade / BTUs", max_length=60, blank=True)
    purchase_date = models.DateField("data de compra", null=True, blank=True)
    notes = models.TextField("observações técnicas", blank=True)
    next_maintenance_date = models.DateField("próxima manutenção", null=True, blank=True)
    maintenance_status = models.CharField(
        "status da próxima manutenção",
        max_length=20,
        choices=[("pendente", "Pendente programada"), ("os_aberta", "OS de manutenção aberta"), ("concluida", "Já realizada")],
        default="pendente",
    )
    created_at = models.DateTimeField("criado em", auto_now_add=True)
    updated_at = models.DateTimeField("atualizado em", auto_now=True)

    class Meta:
        ordering = ["customer__full_name", "equipment_type", "brand"]
        verbose_name = "equipamento"
        verbose_name_plural = "equipamentos"

    def __str__(self):
        return f"{self.get_equipment_type_display()} - {self.brand}"

    def get_absolute_url(self):
        return reverse("equipment:detail", args=[self.pk])
