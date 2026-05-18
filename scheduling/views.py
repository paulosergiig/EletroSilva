from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, ListView, UpdateView

from .forms import ServiceVisitForm
from .models import ServiceVisit


class ServiceVisitListView(LoginRequiredMixin, ListView):
    model = ServiceVisit
    template_name = "scheduling/visit_list.html"
    context_object_name = "visits"
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset().select_related("service_order", "service_order__customer", "technician")
        technician = self.request.GET.get("technician", "").strip()
        if technician:
            queryset = queryset.filter(technician__id=technician)
        return queryset


class ServiceVisitCreateView(LoginRequiredMixin, CreateView):
    model = ServiceVisit
    form_class = ServiceVisitForm
    template_name = "scheduling/visit_form.html"

    def get_initial(self):
        initial = super().get_initial()
        if service_order_id := self.request.GET.get("order"):
            initial["service_order"] = service_order_id
        return initial


class ServiceVisitUpdateView(LoginRequiredMixin, UpdateView):
    model = ServiceVisit
    form_class = ServiceVisitForm
    template_name = "scheduling/visit_form.html"
