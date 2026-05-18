from openpyxl import Workbook

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.views.generic import TemplateView

from billing.models import PaymentEntry
from customers.models import Customer
from equipment.models import Equipment
from service_orders.models import ServiceOrder


class ReportsHomeView(LoginRequiredMixin, TemplateView):
    template_name = "reports/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["summary"] = {
            "clientes": Customer.objects.count(),
            "equipamentos": Equipment.objects.count(),
            "ordens_concluidas": ServiceOrder.objects.filter(status=ServiceOrder.Status.COMPLETED).count(),
            "pagamentos_recebidos": PaymentEntry.objects.filter(status=PaymentEntry.PaymentStatus.PAID).count(),
        }
        context["orders_by_status"] = ServiceOrder.objects.values_list("status", "order_number")
        context["latest_orders"] = ServiceOrder.objects.select_related("customer").order_by("-opened_at")[:8]
        return context


@login_required
def export_service_orders_xlsx(_request):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Ordens de servico"
    headers = ["OS", "Cliente", "Equipamento", "Status", "Tecnico", "Valor final"]
    sheet.append(headers)

    for order in ServiceOrder.objects.select_related("customer", "equipment", "assigned_to").order_by("-opened_at"):
        sheet.append(
            [
                order.order_number,
                order.customer.full_name,
                f"{order.equipment.get_equipment_type_display()} - {order.equipment.brand}",
                order.get_status_display(),
                order.assigned_to.get_full_name() if order.assigned_to else "",
                float(order.final_value),
            ]
        )

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="ordens-servico.xlsx"'
    workbook.save(response)
    return response
