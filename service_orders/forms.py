from django import forms

from accounts.forms import StyledFormMixin

from .models import ServiceOrder, ServiceOrderPhoto, TechnicalNote


class ServiceOrderForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = ServiceOrder
        fields = [
            "customer",
            "equipment",
            "assigned_to",
            "service_type",
            "status",
            "priority",
            "complaint",
            "diagnosis",
            "solution",
            "parts_used",
            "internal_notes",
            "estimated_value",
            "discount_value",
            "scheduled_for",
            "started_at",
            "finished_at",
        ]
        widgets = {
            "complaint": forms.Textarea(attrs={"rows": 3}),
            "diagnosis": forms.Textarea(attrs={"rows": 3}),
            "solution": forms.Textarea(attrs={"rows": 3}),
            "parts_used": forms.Textarea(attrs={"rows": 2}),
            "internal_notes": forms.Textarea(attrs={"rows": 2}),
            "scheduled_for": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "started_at": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "finished_at": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }


class ServiceOrderCreateForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = ServiceOrder
        fields = [
            "customer",
            "equipment",
            "assigned_to",
            "service_type",
            "status",
            "priority",
            "complaint",
            "scheduled_for",
        ]
        widgets = {
            "complaint": forms.Textarea(attrs={"rows": 3}),
            "scheduled_for": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }


class ServiceOrderCloseForm(StyledFormMixin, forms.ModelForm):
    next_maintenance_delay = forms.ChoiceField(
        label="Agendar Retorno / Manutenção (Pós-venda)",
        required=False,
        choices=[
            ("", "Não agendar automaticamente"),
            ("1", "Daqui a 1 mês"),
            ("3", "Daqui a 3 meses"),
            ("6", "Daqui a 6 meses"),
            ("12", "Daqui a 1 ano"),
        ],
        help_text="O sistema calculará a data e a deixará pendente no equipamento."
    )

    class Meta:
        model = ServiceOrder
        fields = [
            "status",
            "diagnosis",
            "solution",
            "parts_used",
            "estimated_value",
            "discount_value",
            "started_at",
            "finished_at",
        ]
        widgets = {
            "diagnosis": forms.Textarea(attrs={"rows": 3}),
            "solution": forms.Textarea(attrs={"rows": 3}),
            "parts_used": forms.Textarea(attrs={"rows": 2}),
            "started_at": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "finished_at": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["status"].choices = [
            ("concluida", "Concluída"),
            ("cancelada", "Cancelada")
        ]
        self.fields["status"].initial = "concluida"



class TechnicalNoteForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = TechnicalNote
        fields = ["content"]
        widgets = {"content": forms.Textarea(attrs={"rows": 3, "placeholder": "Descreva a observação técnica"})}


class ServiceOrderPhotoForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = ServiceOrderPhoto
        fields = ["caption", "image"]
