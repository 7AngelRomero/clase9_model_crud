"""
URLs de la aplicación news.
Define las rutas para todas las vistas del CRUD de noticias.
"""

from django.urls import path
from . import views

# Namespace para las URLs de la aplicación
app_name = 'news'

urlpatterns = [
    # URL para la lista de noticias (página principal)
    path('', views.NewsListView.as_view(), name='list'),
    
    # URL para ver el detalle de una noticia específica
    path('noticia/<int:pk>/', views.NewsDetailView.as_view(), name='detail'),
    
    # URL para crear una nueva noticia (solo usuarios autenticados)
    path('crear/', views.NewsCreateView.as_view(), name='create'),
    
    # URL para editar una noticia existente (solo el autor)
    path('editar/<int:pk>/', views.NewsUpdateView.as_view(), name='update'),
    
    # URL para eliminar una noticia (solo el autor)
    path('eliminar/<int:pk>/', views.NewsDeleteView.as_view(), name='delete'),
]