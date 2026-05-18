from django import forms

from accounts.forms import StyledFormMixin

from .models import PaymentEntry


class PaymentEntryForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = PaymentEntry
        fields = [
            "service_order",
            "payment_method",
            "status",
            "amount_due",
            "amount_received",
            "due_date",
            "received_at",
            "notes",
        ]
        widgets = {
            "due_date": forms.DateInput(attrs={"type": "date"}),
            "received_at": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
