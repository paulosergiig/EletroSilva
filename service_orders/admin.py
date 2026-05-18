from django.contrib import admin

from .models import ServiceOrder, ServiceOrderPhoto, TechnicalNote


class TechnicalNoteInline(admin.TabularInline):
    model = TechnicalNote
    extra = 0


class ServiceOrderPhotoInline(admin.TabularInline):
    model = ServiceOrderPhoto
    extra = 0


@admin.register(ServiceOrder)
class ServiceOrderAdmin(admin.ModelAdmin):
    list_display = ("order_number", "customer", "service_type", "status", "assigned_to", "final_value")
    search_fields = ("order_number", "customer__full_name", "equipment__brand", "equipment__model")
    list_filter = ("status", "service_type", "priority")
    inlines = [TechnicalNoteInline, ServiceOrderPhotoInline]
