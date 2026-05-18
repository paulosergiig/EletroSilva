from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from accounts.views import logout_view


urlpatterns = [
    path("admin/", admin.site.urls),
    path(
        "entrar/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html",
            redirect_authenticated_user=True,
        ),
        name="login",
    ),
    path("sair/", logout_view, name="logout"),
    path("conta/", include("accounts.urls")),
    path("clientes/", include("customers.urls")),
    path("equipamentos/", include("equipment.urls")),
    path("ordens/", include("service_orders.urls")),
    path("agenda/", include("scheduling.urls")),
    path("recebimentos/", include("billing.urls")),
    path("relatorios/", include("reports.urls")),
    path("", include("core.urls")),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
