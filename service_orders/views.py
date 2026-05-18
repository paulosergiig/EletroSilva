from datetime import date, timedelta
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from .forms import ServiceOrderCloseForm, ServiceOrderCreateForm, ServiceOrderForm, ServiceOrderPhotoForm, TechnicalNoteForm
from .models import ServiceOrder


class ServiceOrderListView(LoginRequiredMixin, ListView):
    model = ServiceOrder
    template_name = "service_orders/order_list.html"
    context_object_name = "orders"
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset().select_related("customer", "equipment", "assigned_to")
        search = self.request.GET.get("q", "").strip()
        status = self.request.GET.get("status", "").strip()
        if search:
            query = Q(customer__full_name__icontains=search) | Q(equipment__brand__icontains=search) | Q(
                equipment__model__icontains=search
            )
            if search.isdigit():
                query |= Q(order_number=int(search))
            queryset = queryset.filter(query)
        if status:
            queryset = queryset.filter(status=status)
        return queryset


class ServiceOrderDetailView(LoginRequiredMixin, DetailView):
    model = ServiceOrder
    template_name = "service_orders/order_detail.html"
    context_object_name = "order"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["note_form"] = TechnicalNoteForm()
        context["photo_form"] = ServiceOrderPhotoForm()
        return context


class ServiceOrderCreateView(LoginRequiredMixin, CreateView):
    model = ServiceOrder
    form_class = ServiceOrderCreateForm
    template_name = "service_orders/order_form.html"

    def get_initial(self):
        initial = super().get_initial()
        if customer_id := self.request.GET.get("customer"):
            initial["customer"] = customer_id
        if equipment_id := self.request.GET.get("equipment"):
            initial["equipment"] = equipment_id
        return initial

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class ServiceOrderUpdateView(LoginRequiredMixin, UpdateView):
    model = ServiceOrder
    form_class = ServiceOrderForm
    template_name = "service_orders/order_form.html"


class ServiceOrderCloseView(LoginRequiredMixin, UpdateView):
    model = ServiceOrder
    form_class = ServiceOrderCloseForm
    template_name = "service_orders/order_form.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_title"] = f"Finalizar OS #{self.object.order_number}"
        context["submit_btn_text"] = "Fechar OS"
        return context

    def form_valid(self, form):
        response = super().form_valid(form)
        delay = form.cleaned_data.get("next_maintenance_delay")
        if delay:
            months = int(delay)
            # Approximate months to days (30 days/month)
            next_date = date.today() + timedelta(days=months * 30)
            equipment = self.object.equipment
            equipment.next_maintenance_date = next_date
            equipment.maintenance_status = "pendente"
            equipment.save()
            messages.success(self.request, f"Retorno pós-venda agendado automaticamente para {next_date.strftime('%d/%m/%Y')}.")
        return response


@login_required
def add_technical_note(request, pk):
    order = get_object_or_404(ServiceOrder, pk=pk)
    form = TechnicalNoteForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        note = form.save(commit=False)
        note.service_order = order
        note.author = request.user
        note.save()
        messages.success(request, "Observação técnica registrada com sucesso.")
    else:
        messages.error(request, "Não foi possível salvar a observação técnica.")
    return redirect(order.get_absolute_url())


@login_required
def add_photo(request, pk):
    order = get_object_or_404(ServiceOrder, pk=pk)
    form = ServiceOrderPhotoForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        photo = form.save(commit=False)
        photo.service_order = order
        photo.uploaded_by = request.user
        photo.save()
        messages.success(request, "Foto enviada com sucesso.")
    else:
        messages.error(request, "Não foi possível enviar a foto.")
    return redirect(order.get_absolute_url())


class ServiceOrderPDFView(LoginRequiredMixin, View):
    def get(self, request, pk):
        order = get_object_or_404(
            ServiceOrder.objects.select_related("customer", "equipment", "assigned_to"),
            pk=pk,
        )
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=32, rightMargin=32, topMargin=32, bottomMargin=32)
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            "TitleBrand",
            parent=styles["Title"],
            textColor=colors.HexColor("#003070"),
            fontSize=20,
            leading=24,
        )
        story = [
            Paragraph(f"EletroSilva - Ordem de Servico #{order.order_number}", title_style),
            Spacer(1, 16),
        ]
        data = [
            ["Cliente", order.customer.full_name],
            ["Telefone", order.customer.phone_primary],
            ["Equipamento", f"{order.equipment.get_equipment_type_display()} - {order.equipment.brand} {order.equipment.model}"],
            ["Status", order.get_status_display()],
            ["Tecnico", order.assigned_to.get_full_name() if order.assigned_to else "-"],
            ["Valor final", f"R$ {order.final_value:.2f}"],
        ]
        table = Table(data, colWidths=[120, 360])
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#e7eef8")),
                    ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#1f2937")),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d2d9e3")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("PADDING", (0, 0), (-1, -1), 8),
                ]
            )
        )
        story.extend(
            [
                table,
                Spacer(1, 18),
                Paragraph(f"<b>Problema relatado</b><br/>{order.complaint}", styles["BodyText"]),
                Spacer(1, 12),
                Paragraph(f"<b>Diagnostico</b><br/>{order.diagnosis or '-'}", styles["BodyText"]),
                Spacer(1, 12),
                Paragraph(f"<b>Solucao aplicada</b><br/>{order.solution or '-'}", styles["BodyText"]),
                Spacer(1, 12),
                Paragraph(f"<b>Pecas e materiais</b><br/>{order.parts_used or '-'}", styles["BodyText"]),
            ]
        )
        doc.build(story)
        buffer.seek(0)
        return FileResponse(buffer, as_attachment=True, filename=f"os-{order.order_number}.pdf")
