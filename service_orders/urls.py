from django.urls import path

from .views import (
    ServiceOrderCreateView,
    ServiceOrderDetailView,
    ServiceOrderListView,
    ServiceOrderPDFView,
    ServiceOrderUpdateView,
    ServiceOrderCloseView,
    add_photo,
    add_technical_note,
)


app_name = "service_orders"

urlpatterns = [
    path("", ServiceOrderListView.as_view(), name="list"),
    path("nova/", ServiceOrderCreateView.as_view(), name="create"),
    path("<int:pk>/", ServiceOrderDetailView.as_view(), name="detail"),
    path("<int:pk>/editar/", ServiceOrderUpdateView.as_view(), name="update"),
    path("<int:pk>/fechar/", ServiceOrderCloseView.as_view(), name="close"),
    path("<int:pk>/pdf/", ServiceOrderPDFView.as_view(), name="pdf"),
    path("<int:pk>/nota/", add_technical_note, name="add-note"),
    path("<int:pk>/foto/", add_photo, name="add-photo"),
]
