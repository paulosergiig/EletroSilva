from django.contrib.auth.models import User
from django.test import TestCase

from .models import UserProfile


class UserProfileSignalTests(TestCase):
    def test_profile_is_created_with_user(self):
        user = User.objects.create_user(username="atendimento", password="senha123forte")
        self.assertTrue(UserProfile.objects.filter(user=user).exists())
