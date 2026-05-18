from django import forms

from accounts.forms import StyledFormMixin

from .models import ServiceVisit


class ServiceVisitForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = ServiceVisit
        fields = [
            "service_order",
            "technician",
            "scheduled_date",
            "shift",
            "visit_address",
            "notes",
        ]
        widgets = {
            "scheduled_date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
