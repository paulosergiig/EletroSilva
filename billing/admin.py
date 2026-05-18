from django.contrib import admin

from .models import PaymentEntry


@admin.register(PaymentEntry)
class PaymentEntryAdmin(admin.ModelAdmin):
    list_display = ("service_order", "payment_method", "status", "amount_due", "amount_received", "due_date")
    search_fields = ("service_order__order_number", "service_order__customer__full_name")
    list_filter = ("status", "payment_method")
