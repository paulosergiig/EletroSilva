from django.contrib import admin

from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone_primary", "city", "state", "created_at")
    search_fields = ("full_name", "phone_primary", "email", "document_number")
    list_filter = ("city", "state", "document_type")
