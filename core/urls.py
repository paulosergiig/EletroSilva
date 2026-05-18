from django.urls import path

from .views import DashboardView, HomeRedirectView, manifest_view, service_worker_view


app_name = "core"

urlpatterns = [
    path("", HomeRedirectView.as_view(), name="home"),
    path("painel/", DashboardView.as_view(), name="dashboard"),
    path("manifest.webmanifest", manifest_view, name="manifest"),
    path("service-worker.js", service_worker_view, name="service-worker"),
]
