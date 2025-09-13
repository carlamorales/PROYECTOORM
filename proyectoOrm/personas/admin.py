from django.contrib import admin
from .models import *

@admin.register(Persona)
class PersonaAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "edad")
    search_fields = ("nombre", "correo")
    