from django import forms

from accounts.forms import StyledFormMixin

from .models import Equipment


class EquipmentForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Equipment
        fields = [
            "customer",
            "equipment_type",
            "brand",
            "model",
            "serial_number",
            "installation_site",
            "cooling_capacity",
            "purchase_date",
            "notes",
            "next_maintenance_date",
            "maintenance_status",
        ]
        widgets = {
            "purchase_date": forms.DateInput(attrs={"type": "date"}),
            "next_maintenance_date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
