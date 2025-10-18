from django.shortcuts import render
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import News


class NewsListView(ListView):
    """
    Vista para mostrar la lista de todas las noticias.
    Accesible para todos los usuarios (autenticados y anónimos).
    """
    model = News
    template_name = 'news/news_list.html'
    context_object_name = 'noticias'
    paginate_by = 10  # Paginación de 10 noticias por página
    
    def get_queryset(self):
        """Obtener todas las noticias ordenadas por fecha descendente."""
        return News.objects.all().order_by('-fecha')


class NewsDetailView(DetailView):
    """
    Vista para mostrar el detalle de una noticia específica.
    Accesible para todos los usuarios.
    """
    model = News
    template_name = 'news/news_detail.html'
    context_object_name = 'noticia'


class NewsCreateView(LoginRequiredMixin, CreateView):
    """
    Vista para crear una nueva noticia.
    Solo accesible para usuarios autenticados.
    """
    model = News
    template_name = 'news/news_form.html'
    fields = ['titulo', 'subtitulo', 'encargos', 'cuerpo', 'imagen']
    success_url = reverse_lazy('news:list')
    
    def form_valid(self, form):
        """Asignar el usuario actual como autor antes de guardar."""
        form.instance.autor = self.request.user
        messages.success(self.request, 'Noticia creada exitosamente.')
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        """Añadir contexto adicional al template."""
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = 'Crear Nueva Noticia'
        context['boton_texto'] = 'Crear Noticia'
        return context


class NewsUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    """
    Vista para actualizar una noticia existente.
    Solo el autor de la noticia puede editarla.
    """
    model = News
    template_name = 'news/news_form.html'
    fields = ['titulo', 'subtitulo', 'encargos', 'cuerpo', 'imagen']
    success_url = reverse_lazy('news:list')
    
    def test_func(self):
        """Verificar que el usuario actual sea el autor de la noticia."""
        noticia = self.get_object()
        return self.request.user == noticia.autor
    
    def form_valid(self, form):
        """Mostrar mensaje de éxito al actualizar."""
        messages.success(self.request, 'Noticia actualizada exitosamente.')
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        """Añadir contexto adicional al template."""
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = 'Editar Noticia'
        context['boton_texto'] = 'Actualizar Noticia'
        return context


class NewsDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    """
    Vista para eliminar una noticia.
    Solo el autor de la noticia puede eliminarla.
    """
    model = News
    template_name = 'news/news_confirm_delete.html'
    success_url = reverse_lazy('news:list')
    context_object_name = 'noticia'
    
    def test_func(self):
        """Verificar que el usuario actual sea el autor de la noticia."""
        noticia = self.get_object()
        return self.request.user == noticia.autor
    
    def delete(self, request, *args, **kwargs):
        """Mostrar mensaje de éxito al eliminar."""
        messages.success(request, 'Noticia eliminada exitosamente.')
        return super().delete(request, *args, **kwargs)


class CustomLoginView(LoginView):
    """
    Vista personalizada para el login de usuarios.
    """
    template_name = 'registration/login.html'
    redirect_authenticated_user = True
    
    def form_valid(self, form):
        """Mostrar mensaje de bienvenida al hacer login."""
        messages.success(self.request, f'Bienvenido, {form.get_user().username}!')
        return super().form_valid(form)


class CustomLogoutView(LogoutView):
    """
    Vista personalizada para el logout de usuarios.
    Usa POST para evitar problemas con las últimas versiones de Django.
    """
    next_page = reverse_lazy('news:list')
    
    def dispatch(self, request, *args, **kwargs):
        """Mostrar mensaje de despedida al hacer logout."""
        if request.user.is_authenticated:
            messages.info(request, 'Has cerrado sesión exitosamente.')
        return super().dispatch(request, *args, **kwargs)
