"""
Configuración de URLs para el proyecto news_project.

Incluye las rutas para:
- Panel de administración de Django
- Aplicación de noticias
- Sistema de autenticación
- Archivos media (imágenes)
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from news.views import CustomLoginView, CustomLogoutView

urlpatterns = [
    # Panel de administración
    path('admin/', admin.site.urls),
    
    # URLs de la aplicación de noticias
    path('', include('news.urls')),
    
    # URLs de autenticación personalizadas
    path('accounts/login/', CustomLoginView.as_view(), name='login'),
    path('accounts/logout/', CustomLogoutView.as_view(), name='logout'),
]

# Servir archivos media en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
