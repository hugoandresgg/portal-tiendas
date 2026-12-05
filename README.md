# Portal de tiendas · La Poción

Página pública donde una clienta elige su ciudad, ve las tiendas cercanas y toca **Cómo llegar**.
Django 5 + Python 3.11 o superior. Sin base de datos: lee `datos/tiendas.xlsx`.

## Correrlo desde cero

```bash
git clone <este-repo> && cd portal-tiendas
python3 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
DJANGO_DEBUG=1 python manage.py runserver               # Windows PowerShell: $env:DJANGO_DEBUG=1; python manage.py runserver
```

Abre <http://localhost:8000>. Para probar el filtro directo: <http://localhost:8000/?ciudad=cali>.

Tests: `DJANGO_DEBUG=1 python manage.py test`

Si editas `datos/tiendas.xlsx` la página se actualiza sola (se recarga cuando cambia el archivo).
Las tiendas que se descartan quedan en la consola del servidor con su motivo.

## Variables de entorno (ver `.env.example`)

| Variable | Para qué |
|---|---|
| `DJANGO_DEBUG` | `1` en local. Sin definir es `0` (modo producción) |
| `DJANGO_SECRET_KEY` | Obligatoria si `DEBUG=0` |
| `DJANGO_ALLOWED_HOSTS` | Dominios permitidos, separados por coma |

Producción: `python manage.py collectstatic --noinput` y servir `portal.wsgi` con gunicorn o similar
detrás de HTTPS (WhiteNoise sirve los estáticos).

## Cómo se integra a la intranet Django

`tiendas/` es una app autocontenida (loader, vista, plantilla, estáticos, tests).

1. Copiar `tiendas/` al proyecto de la intranet y añadirla a `INSTALLED_APPS`.
2. Montarla con `path("tiendas/", include("tiendas.urls"))` (o en un subdominio público).
3. Definir `TIENDAS_XLSX` en los settings, o reemplazar `loader.get_catalog()` por una consulta a un
   modelo `Tienda` en PostgreSQL: la plantilla y la vista solo usan la dataclass `Tienda`, así que no cambian.
4. Mantener las rutas públicas fuera del login de la intranet y copiar `tiendas.middleware.SecurityHeadersMiddleware`
   (o ajustar la CSP si la intranet carga otros recursos).

Más detalle de decisiones en [DECISIONES.md](DECISIONES.md). Instrucciones a la IA: [CLAUDE.md](CLAUDE.md) y [PROMPTS.md](PROMPTS.md).
