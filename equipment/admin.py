from django.contrib import admin

from .models import Equipment


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("equipment_type", "brand", "model", "customer")
    search_fields = ("brand", "model", "serial_number", "customer__full_name")
    list_filter = ("equipment_type", "brand")
