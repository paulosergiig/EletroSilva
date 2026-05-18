from django.urls import path

from .views import ReportsHomeView, export_service_orders_xlsx


app_name = "reports"

urlpatterns = [
    path("", ReportsHomeView.as_view(), name="home"),
    path("ordens.xlsx", export_service_orders_xlsx, name="orders-xlsx"),
]
