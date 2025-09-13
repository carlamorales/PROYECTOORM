from django.urls import path
from . import views

app_name = "personas"

urlpatterns = [
    path('', views.PersonaListView.as_view(), name='lista'),
    path('nueva/', views.PersonaCreateView.as_view(), name='crear'),
    path('<int:pk>/editar/', views.PersonaUpdateView.as_view(), name='editar'),
    path('<int:pk>/eliminar/', views.PersonaDeleteView.as_view(), name='eliminar')
]
