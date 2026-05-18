from django.contrib import admin

from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role_label", "phone", "is_field_technician")
    search_fields = ("user__username", "user__first_name", "user__last_name", "role_label")
    list_filter = ("is_field_technician",)
