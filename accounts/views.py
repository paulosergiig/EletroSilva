from django.contrib.auth import get_user_model, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.decorators.cache import never_cache
from django.views.generic import ListView, UpdateView

from .forms import UserProfileForm
from .models import UserProfile

User = get_user_model()


@never_cache
def logout_view(request):
    logout(request)
    response = redirect("login")
    response["Clear-Site-Data"] = '"cache", "storage"'
    return response


class ProfileView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = UserProfile
    form_class = UserProfileForm
    template_name = "accounts/profile.html"
    success_url = reverse_lazy("accounts:profile")
    success_message = "Perfil atualizado com sucesso!"

    def get_object(self, queryset=None):
        profile, _ = UserProfile.objects.get_or_create(user=self.request.user)
        return profile

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["team_total"] = User.objects.count()
        return context


class TeamListView(LoginRequiredMixin, ListView):
    model = User
    template_name = "accounts/team_list.html"
    context_object_name = "team_members"

    def get_queryset(self):
        queryset = User.objects.select_related("profile").prefetch_related("groups").order_by(
            "first_name",
            "username",
        )
        if search := self.request.GET.get("q", "").strip():
            queryset = queryset.filter(
                Q(username__icontains=search)
                | Q(first_name__icontains=search)
                | Q(last_name__icontains=search)
                | Q(email__icontains=search)
            )
        return queryset
