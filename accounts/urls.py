from django.urls import path

from .views import ProfileView, TeamListView


app_name = "accounts"

urlpatterns = [
    path("perfil/", ProfileView.as_view(), name="profile"),
    path("equipe/", TeamListView.as_view(), name="team"),
]
