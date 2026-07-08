from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.views.generic.edit import CreateView, UpdateView
from django.views.generic.detail import DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django import forms
from .models import Profile

class UserCreationFormWithEmail(UserCreationForm):
    email = forms.EmailField(required=True, help_text="Requerido. 254 caracteres máximo.")

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este email ya está registrado.")
        return email

class RegisterView(CreateView):
    form_class = UserCreationFormWithEmail
    template_name = "registration/register.html"
    success_url = reverse_lazy("login")

class ProfileView(LoginRequiredMixin, DetailView):
    model = Profile
    template_name = "registration/profile.html"

    def get_object(self):
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        return profile

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = Profile
    fields = ["avatar", "bio", "link"]
    template_name = "registration/profile_form.html"
    success_url = reverse_lazy("profile")

    def get_object(self):
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        return profile