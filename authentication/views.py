from django.shortcuts import render

# Create your views here.
#Authentication
from django.views.generic import CreateView

from django.contrib.auth.models import User

from django.contrib.auth.views import (
    LoginView
)

from .forms import UserRegisterForm

from django.urls import reverse_lazy

class UserRegisterView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = 'authentication/register.html'
    success_url = reverse_lazy("signin")

class UserLoginView(LoginView):
    template_name = 'authentication/login.html'