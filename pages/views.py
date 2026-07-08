from .models import Page

from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin

class PageListView(ListView):
    model = Page

class PageDetailView(DetailView):
    model = Page

class PageCreateView(LoginRequiredMixin, CreateView):
    model = Page
    fields = ["title","content","order"]
    success_url = reverse_lazy("pages:pages")

class PageUpdateView(LoginRequiredMixin, UpdateView):
    model = Page
    fields = ["title","content","order"]
    template_name_suffix = "_update_form"

    def get_success_url(self):
        return reverse_lazy("pages:update", args=[self.object.id]) + "?ok"

class PageDeleteView(LoginRequiredMixin, DeleteView):
    model = Page
    success_url = reverse_lazy("pages:pages")