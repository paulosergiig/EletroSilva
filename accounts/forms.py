from django import forms

from .models import UserProfile


class StyledFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "form-check-input"
            else:
                field.widget.attrs["class"] = "form-control"
            if isinstance(field.widget, forms.DateInput):
                field.widget.attrs.setdefault("type", "date")
            if isinstance(field.widget, forms.DateTimeInput):
                field.widget.attrs.setdefault("type", "datetime-local")
            if isinstance(field.widget, forms.NumberInput):
                field.widget.attrs.setdefault("step", "0.01")


class UserProfileForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["role_label", "phone", "whatsapp", "is_field_technician", "notes"]
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
