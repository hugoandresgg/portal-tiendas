from django.shortcuts import render
from django.views.decorators.http import require_GET

from .loader import get_catalog


@require_GET
def index(request):
    cat = get_catalog()
    # ?ciudad= solo se acepta si es una ciudad que existe; cualquier otro valor se ignora.
    slug = request.GET.get("ciudad", "")
    ciudad = next((c for c in cat.ciudades if c.slug == slug), None)
    return render(request, "tiendas/index.html", {
        "tiendas": cat.tiendas,
        "ciudades": cat.ciudades,
        "ciudad_activa": ciudad.slug if ciudad else "",
        "total": sum(1 for t in cat.tiendas if not ciudad or t.ciudad_slug == ciudad.slug),
    })
