from django.db import models
from django.urls import reverse


class Customer(models.Model):
    class DocumentType(models.TextChoices):
        CPF = "cpf", "CPF"
        CNPJ = "cnpj", "CNPJ"
        NONE = "none", "Não informado"

    full_name = models.CharField("nome completo", max_length=180)
    document_type = models.CharField(
        "tipo de documento",
        max_length=10,
        choices=DocumentType.choices,
        default=DocumentType.NONE,
    )
    document_number = models.CharField("documento", max_length=30, blank=True)
    phone_primary = models.CharField("telefone principal", max_length=20)
    phone_secondary = models.CharField("telefone secundário", max_length=20, blank=True)
    email = models.EmailField("e-mail", blank=True)
    postal_code = models.CharField("CEP", max_length=12, blank=True)
    street = models.CharField("logradouro", max_length=180, blank=True)
    number = models.CharField("número", max_length=20, blank=True)
    neighborhood = models.CharField("bairro", max_length=120, blank=True)
    city = models.CharField("cidade", max_length=120, blank=True)
    state = models.CharField("UF", max_length=2, blank=True)
    reference_point = models.CharField("referência", max_length=180, blank=True)
    notes = models.TextField("observações internas", blank=True)
    created_at = models.DateTimeField("criado em", auto_now_add=True)
    updated_at = models.DateTimeField("atualizado em", auto_now=True)

    class Meta:
        ordering = ["full_name"]
        verbose_name = "cliente"
        verbose_name_plural = "clientes"

    def __str__(self):
        return self.full_name

    def get_absolute_url(self):
        return reverse("customers:detail", args=[self.pk])

    @property
    def full_address(self):
        parts = [
            self.street,
            self.number,
            self.neighborhood,
            self.city,
            self.state,
        ]
        return ", ".join([part for part in parts if part])
