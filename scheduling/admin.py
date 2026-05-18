from django.contrib import admin

from .models import ServiceVisit


@admin.register(ServiceVisit)
class ServiceVisitAdmin(admin.ModelAdmin):
    list_display = ("service_order", "technician", "scheduled_date", "shift")
    search_fields = ("service_order__order_number", "service_order__customer__full_name", "technician__username")
    list_filter = ("shift", "scheduled_date")
