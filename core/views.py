from datetime import date, timedelta

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.decorators.cache import never_cache
from django.db.models import Count, Sum
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views.generic import RedirectView, TemplateView

from billing.models import PaymentEntry
from customers.models import Customer
from equipment.models import Equipment
from scheduling.models import ServiceVisit
from service_orders.models import ServiceOrder


class HomeRedirectView(RedirectView):
    pattern_name = "core:dashboard"


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "core/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        today = date.today()
        week_limit = today + timedelta(days=7)
        orders = ServiceOrder.objects.select_related("customer", "equipment", "assigned_to")
        payments = PaymentEntry.objects.select_related("service_order", "service_order__customer")

        context.update(
            {
                "metrics": {
                    "clientes": Customer.objects.count(),
                    "equipamentos": Equipment.objects.count(),
                    "os_abertas": orders.exclude(status=ServiceOrder.Status.COMPLETED).exclude(
                        status=ServiceOrder.Status.CANCELED
                    ).count(),
                    "recebimentos_pendentes": payments.exclude(
                        status=PaymentEntry.PaymentStatus.PAID
                    ).count(),
                },
                "active_orders": orders.exclude(
                    status__in=[ServiceOrder.Status.COMPLETED, ServiceOrder.Status.CANCELED]
                )[:10],
                "recently_serviced": orders.filter(status=ServiceOrder.Status.COMPLETED).order_by("-finished_at")[:6],
                "upcoming_maintenances": Equipment.objects.filter(next_maintenance_date__isnull=False).select_related("customer").order_by("next_maintenance_date")[:6],
                "billing_summary": payments.aggregate(
                    previsto=Sum("amount_due"),
                    recebido=Sum("amount_received"),
                ),
            }
        )
        return context


def manifest_view(request):
    return render(
        request,
        "core/manifest.webmanifest",
        content_type="application/manifest+json",
    )


@never_cache
def service_worker_view(request):
    return render(
        request,
        "core/service-worker.js",
        content_type="application/javascript",
    )
