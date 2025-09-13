from django.shortcuts import render
from django.views.generic import *
from django.urls import reverse_lazy
from .models import *

class PersonaListView(ListView):
    model = Persona
    template_name = "personas/lista.html"
    context_object_name = "personas"
    paginate_by = 10 # atributo opcional, útil para paginar la lista.

class PersonaUpdateView(UpdateView):
    model = Persona
    fields = ['nombre', 'edad', 'correo']
    template_name = "personas/form.html"
    success_url = reverse_lazy("personas:lista")

class PersonaCreateView(CreateView):
    model = Persona
    fields = ['nombre', 'edad', 'correo']
    template_name = "personas/form.html"
    success_url = reverse_lazy("personas:lista")

class PersonaDeleteView(DeleteView):
    model = Persona
    template_name = "personas/confirmar_eliminar.html"
    success_url = reverse_lazy("personas:lista")
