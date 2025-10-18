from django.contrib import admin
from .models import News


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo News.
    
    Proporciona una interfaz completa para gestionar noticias desde el admin.
    """
    
    # Campos a mostrar en la lista
    list_display = (
        'titulo', 
        'autor', 
        'fecha', 
        'tiene_imagen',
        'preview_cuerpo'
    )
    
    # Campos por los que se puede filtrar
    list_filter = (
        'fecha',
        'autor',
    )
    
    # Campos en los que se puede buscar
    search_fields = (
        'titulo',
        'subtitulo', 
        'cuerpo',
        'autor__username',
        'autor__first_name',
        'autor__last_name'
    )
    
    # Campos de solo lectura
    readonly_fields = ('fecha',)
    
    # Organización de campos en el formulario
    fieldsets = (
        ('Información Básica', {
            'fields': ('titulo', 'subtitulo', 'autor')
        }),
        ('Contenido', {
            'fields': ('cuerpo', 'encargos', 'imagen')
        }),
        ('Metadatos', {
            'fields': ('fecha',),
            'classes': ('collapse',)
        })
    )
    
    # Ordenamiento por defecto
    ordering = ('-fecha',)
    
    # Número de elementos por página
    list_per_page = 20
    
    # Campos que son enlaces al detalle
    list_display_links = ('titulo',)
    
    def tiene_imagen(self, obj):
        """Indica si la noticia tiene imagen adjunta."""
        return bool(obj.imagen)
    
    tiene_imagen.boolean = True
    tiene_imagen.short_description = 'Imagen'
    
    def preview_cuerpo(self, obj):
        """Muestra un preview del cuerpo de la noticia."""
        return obj.cuerpo[:100] + '...' if len(obj.cuerpo) > 100 else obj.cuerpo
    
    preview_cuerpo.short_description = 'Preview del contenido'
    
    def save_model(self, request, obj, form, change):
        """Personalizar el guardado desde el admin."""
        if not change:  # Si es una nueva noticia
            obj.autor = request.user
        super().save_model(request, obj, form, change)
