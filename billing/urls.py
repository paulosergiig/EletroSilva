from django.urls import path

from .views import PaymentEntryCreateView, PaymentEntryListView, PaymentEntryUpdateView


app_name = "billing"

urlpatterns = [
    path("", PaymentEntryListView.as_view(), name="list"),
    path("novo/", PaymentEntryCreateView.as_view(), name="create"),
    path("<int:pk>/editar/", PaymentEntryUpdateView.as_view(), name="update"),
]
