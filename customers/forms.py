from django import forms

from accounts.forms import StyledFormMixin

from .models import Customer


class CustomerForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "full_name",
            "document_type",
            "document_number",
            "phone_primary",
            "phone_secondary",
            "email",
            "postal_code",
            "street",
            "number",
            "neighborhood",
            "city",
            "state",
            "reference_point",
            "notes",
        ]
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
