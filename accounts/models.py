from django.conf import settings
from django.db import models


class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="usuário",
    )
    role_label = models.CharField("cargo", max_length=100, blank=True)
    phone = models.CharField("telefone", max_length=30, blank=True)
    whatsapp = models.CharField("WhatsApp", max_length=30, blank=True)
    is_field_technician = models.BooleanField("atua em campo", default=False)
    notes = models.TextField("observações", blank=True)

    class Meta:
        verbose_name = "perfil de usuário"
        verbose_name_plural = "perfis de usuários"

    def __str__(self):
        return self.user.get_full_name() or self.user.username
