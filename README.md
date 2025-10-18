# Portal de Noticias - Django CRUD App

Una aplicación web completa para la gestión de noticias desarrollada con Django, que implementa un sistema CRUD (Crear, Leer, Actualizar, Eliminar) con autenticación de usuarios y permisos granulares.

## 🚀 Características

- **CRUD Completo**: Crear, leer, actualizar y eliminar noticias
- **Autenticación**: Sistema de login/logout seguro
- **Permisos**: Solo usuarios autenticados pueden crear/editar noticias
- **Responsive**: Diseño adaptable con Bootstrap 5
- **Gestión de Imágenes**: Subida y visualización de imágenes
- **Panel de Administración**: Interfaz completa para administradores
- **Validación**: Validación tanto en frontend como backend

## 📋 Modelo de Datos

Cada noticia contiene:
- **Título**: Título principal (máx. 200 caracteres)
- **Subtítulo**: Descripción breve (máx. 300 caracteres)
- **Autor**: Usuario que creó la noticia (ForeignKey)
- **Fecha**: Fecha de publicación (auto-generada)
- **Encargos**: Responsabilidades relacionadas
- **Cuerpo**: Contenido principal de la noticia
- **Imagen**: Imagen adjunta (opcional)

## 🛠️ Tecnologías Utilizadas

- **Backend**: Django 5.2.7
- **Frontend**: Bootstrap 5.3.0, Font Awesome 6.0
- **Base de Datos**: SQLite (desarrollo)
- **Manejo de Imágenes**: Pillow 12.0.0
- **Estilos**: CSS personalizado + Bootstrap

## 📁 Estructura del Proyecto

```
clase9_model_crud/
├── news_project/           # Configuración principal del proyecto
│   ├── settings.py        # Configuraciones de Django
│   ├── urls.py           # URLs principales
│   └── wsgi.py           # Configuración WSGI
├── news/                  # Aplicación de noticias
│   ├── models.py         # Modelo News
│   ├── views.py          # Vistas basadas en clases
│   ├── urls.py           # URLs de la aplicación
│   ├── admin.py          # Configuración del admin
│   └── migrations/       # Migraciones de BD
├── templates/            # Templates HTML
│   ├── base.html        # Template base
│   ├── news/            # Templates de noticias
│   └── registration/    # Templates de autenticación
├── static/              # Archivos estáticos
│   ├── css/            # Estilos CSS
│   ├── js/             # JavaScript
│   └── img/            # Imágenes del sitio
├── media/              # Archivos subidos por usuarios
├── venv/               # Entorno virtual
└── requirements.txt    # Dependencias
```

## 🚀 Instalación y Configuración

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd clase9_model_crud
```

### 2. Crear y activar entorno virtual
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Realizar migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear superusuario
```bash
python manage.py createsuperuser
```

### 6. Ejecutar servidor de desarrollo
```bash
python manage.py runserver
```

La aplicación estará disponible en: `http://127.0.0.1:8000/`

## 👥 Usuarios y Permisos

### Usuarios Anónimos
- ✅ Ver lista de noticias
- ✅ Ver detalle de noticias
- ❌ Crear noticias
- ❌ Editar noticias
- ❌ Eliminar noticias

### Usuarios Autenticados
- ✅ Ver lista de noticias
- ✅ Ver detalle de noticias
- ✅ Crear nuevas noticias
- ✅ Editar sus propias noticias
- ✅ Eliminar sus propias noticias

### Administradores
- ✅ Acceso completo a todas las funcionalidades
- ✅ Panel de administración Django
- ✅ Gestión de usuarios

## 🎨 Características de la Interfaz

### Diseño Responsivo
- Adaptable a dispositivos móviles, tablets y desktop
- Navegación intuitiva con Bootstrap
- Iconos Font Awesome para mejor UX

### Funcionalidades Frontend
- Vista previa de imágenes al subirlas
- Contadores de caracteres en formularios
- Confirmación de eliminación con doble verificación
- Mensajes de éxito/error informativos
- Paginación automática

### Seguridad
- Protección CSRF en todos los formularios
- Logout con método POST (Django 5.x compatible)
- Validación de permisos en vistas
- Sanitización de datos de entrada

## 🔧 Configuración Adicional

### Variables de Entorno (Producción)
```python
# settings.py
DEBUG = False
ALLOWED_HOSTS = ['tu-dominio.com']
SECRET_KEY = 'tu-clave-secreta-segura'
```

### Base de Datos (Producción)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'nombre_bd',
        'USER': 'usuario',
        'PASSWORD': 'contraseña',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 📝 Uso de la Aplicación

### Para Usuarios
1. **Ver Noticias**: Accede a la página principal para ver todas las noticias
2. **Leer Detalle**: Haz clic en cualquier noticia para ver el contenido completo
3. **Iniciar Sesión**: Usa el botón "Iniciar Sesión" para acceder con tu cuenta
4. **Crear Noticia**: Una vez autenticado, usa "Nueva Noticia" para crear contenido
5. **Gestionar**: Edita o elimina tus propias noticias desde la vista de detalle

### Para Administradores
1. **Panel Admin**: Accede a `/admin/` para gestión completa
2. **Usuarios**: Crear y gestionar cuentas de usuario
3. **Noticias**: Moderar y gestionar todo el contenido
4. **Configuración**: Ajustar configuraciones del sistema

## 🧪 Testing

```bash
# Ejecutar tests
python manage.py test

# Ejecutar tests con cobertura
coverage run --source='.' manage.py test
coverage report
```

## 📚 Documentación Adicional

### Vistas Principales
- `NewsListView`: Lista paginada de noticias
- `NewsDetailView`: Detalle completo de una noticia
- `NewsCreateView`: Formulario para crear noticias (requiere login)
- `NewsUpdateView`: Formulario para editar noticias (solo autor)
- `NewsDeleteView`: Confirmación para eliminar noticias (solo autor)

### Templates
- `base.html`: Template base con navegación y estructura
- `news_list.html`: Lista de noticias con paginación
- `news_detail.html`: Vista detallada con sidebar informativo
- `news_form.html`: Formulario unificado para crear/editar
- `news_confirm_delete.html`: Confirmación de eliminación
- `login.html`: Formulario de autenticación

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crea un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👨‍💻 Autor

Desarrollado siguiendo las mejores prácticas de Django y las pautas PEP8 para código Python limpio y mantenible.

---

**Nota**: Este proyecto fue desarrollado con fines educativos para demostrar la implementación de un CRUD completo en Django con autenticación y permisos de usuario.