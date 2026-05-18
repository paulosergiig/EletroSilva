from django.urls import path

from .views import ServiceVisitCreateView, ServiceVisitListView, ServiceVisitUpdateView


app_name = "scheduling"

urlpatterns = [
    path("", ServiceVisitListView.as_view(), name="list"),
    path("nova/", ServiceVisitCreateView.as_view(), name="create"),
    path("<int:pk>/editar/", ServiceVisitUpdateView.as_view(), name="update"),
]
