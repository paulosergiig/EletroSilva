from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, ListView, UpdateView

from .forms import PaymentEntryForm
from .models import PaymentEntry


class PaymentEntryListView(LoginRequiredMixin, ListView):
    model = PaymentEntry
    template_name = "billing/payment_list.html"
    context_object_name = "payments"
    paginate_by = 12

    def get_queryset(self):
        return super().get_queryset().select_related("service_order", "service_order__customer")


class PaymentEntryCreateView(LoginRequiredMixin, CreateView):
    model = PaymentEntry
    form_class = PaymentEntryForm
    template_name = "billing/payment_form.html"

    def get_initial(self):
        initial = super().get_initial()
        if service_order_id := self.request.GET.get("order"):
            initial["service_order"] = service_order_id
        return initial


class PaymentEntryUpdateView(LoginRequiredMixin, UpdateView):
    model = PaymentEntry
    form_class = PaymentEntryForm
    template_name = "billing/payment_form.html"
