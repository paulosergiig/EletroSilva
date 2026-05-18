from django.urls import path

from .views import EquipmentCreateView, EquipmentDetailView, EquipmentListView, EquipmentUpdateView


app_name = "equipment"

urlpatterns = [
    path("", EquipmentListView.as_view(), name="list"),
    path("novo/", EquipmentCreateView.as_view(), name="create"),
    path("<int:pk>/", EquipmentDetailView.as_view(), name="detail"),
    path("<int:pk>/editar/", EquipmentUpdateView.as_view(), name="update"),
]
