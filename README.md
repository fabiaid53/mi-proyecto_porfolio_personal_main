# Mi proyecto - Portfolio personal


Autor Fabiana A Dominguez


Sitio personal hecho con Django, HTML, CSS y JavaScript.

## Estructura

- `app_web/`: aplicación Django, vistas, rutas y templates.
- `static/css/`: estilos.
- `static/js/`: JavaScript.
- `static/img/`: imágenes del sitio.
- `mi_proyecto/`: configuración del proyecto Django.

## Ejecutar en Windows

Desde esta carpeta, crear y activar un entorno virtual e instalar dependencias:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Abrir http://127.0.0.1:8000/.

## Configuración de producción

La clave de Django se puede configurar con `DJANGO_SECRET_KEY`; no guardar claves reales en el repositorio. Antes de desplegar, establecer también `DJANGO_DEBUG=false` y `DJANGO_ALLOWED_HOSTS` con los dominios permitidos, separados por comas. La configuración predeterminada es solo para desarrollo local.
