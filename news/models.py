from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone


class News(models.Model):
    """
    Modelo para representar una noticia.
    
    Campos:
    - titulo: Título principal de la noticia
    - subtitulo: Subtítulo o descripción breve
    - autor: Usuario que creó la noticia (ForeignKey a User)
    - fecha: Fecha de creación (auto-generada)
    - encargos: Campo para responsabilidades o asignaciones
    - cuerpo: Contenido principal de la noticia
    - imagen: Imagen adjunta (opcional)
    """
    titulo = models.CharField(
        max_length=200,
        verbose_name="Título",
        help_text="Título principal de la noticia"
    )
    
    subtitulo = models.CharField(
        max_length=300,
        verbose_name="Subtítulo",
        help_text="Subtítulo o descripción breve",
        blank=True
    )
    
    autor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Autor",
        help_text="Usuario que creó la noticia"
    )
    
    fecha = models.DateTimeField(
        default=timezone.now,
        verbose_name="Fecha de publicación"
    )
    
    encargos = models.TextField(
        verbose_name="Encargos",
        help_text="Responsabilidades o asignaciones relacionadas",
        blank=True
    )
    
    cuerpo = models.TextField(
        verbose_name="Cuerpo de la noticia",
        help_text="Contenido principal de la noticia"
    )
    
    imagen = models.ImageField(
        upload_to='noticias/',
        verbose_name="Imagen",
        help_text="Imagen adjunta a la noticia",
        blank=True,
        null=True
    )
    
    class Meta:
        verbose_name = "Noticia"
        verbose_name_plural = "Noticias"
        ordering = ['-fecha']  # Ordenar por fecha descendente
    
    def __str__(self):
        """Representación en string del modelo."""
        return self.titulo
    
    def get_absolute_url(self):
        """URL absoluta para ver el detalle de la noticia."""
        return reverse('news:detail', kwargs={'pk': self.pk})
