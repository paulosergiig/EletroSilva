from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import UserProfile

User = get_user_model()


GROUPS = {
    "administração": [],
    "atendimento": [
        "view_customer",
        "add_customer",
        "change_customer",
        "view_equipment",
        "add_equipment",
        "change_equipment",
        "view_serviceorder",
        "add_serviceorder",
        "change_serviceorder",
        "view_servicevisit",
        "add_servicevisit",
        "change_servicevisit",
    ],
    "técnico": [
        "view_customer",
        "view_equipment",
        "view_serviceorder",
        "change_serviceorder",
        "add_technicalnote",
        "add_serviceorderphoto",
        "view_servicevisit",
    ],
    "financeiro": [
        "view_serviceorder",
        "view_paymententry",
        "add_paymententry",
        "change_paymententry",
    ],
}


@receiver(post_migrate)
def ensure_groups(sender, **_kwargs):
    if sender.name != "accounts":
        return

    for group_name, permissions in GROUPS.items():
        group, _ = Group.objects.get_or_create(name=group_name)
        if permissions:
            group.permissions.set(Permission.objects.filter(codename__in=permissions))


@receiver(post_save, sender=User)
def ensure_profile(sender, instance, created, **_kwargs):
    if created:
        UserProfile.objects.get_or_create(user=instance)
