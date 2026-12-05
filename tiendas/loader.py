"""Lectura y limpieza de datos/tiendas.xlsx.

Todo lo que se decide sobre los datos sucios vive aquí y está documentado en
DECISIONES.md. El resultado es una lista de tiendas ya normalizadas y segura de
mostrar; las filas descartadas quedan registradas con su motivo.
"""
from __future__ import annotations

import logging
import re
import unicodedata
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote

from django.conf import settings
from openpyxl import load_workbook

log = logging.getLogger(__name__)

# Ciudades que llegan escritas de otra forma pero son la misma (clave ya sin tildes).
CITY_ALIASES = {"santiago de cali": "cali"}
MAX_TEXT = 200


@dataclass(frozen=True)
class Tienda:
    id: str
    nombre: str
    ciudad: str
    ciudad_slug: str
    direccion: str
    telefono: str  # para mostrar
    telefono_tel: str  # para href="tel:"
    horario: str
    observaciones: str
    maps_url: str
    ubicacion_exacta: bool  # False si no hay coordenadas y se navega por dirección


@dataclass(frozen=True)
class Ciudad:
    slug: str
    nombre: str
    total: int


@dataclass
class Catalogo:
    tiendas: list[Tienda] = field(default_factory=list)
    ciudades: list[Ciudad] = field(default_factory=list)
    descartadas: list[tuple[str, str]] = field(default_factory=list)  # (id, motivo)


def _fold(text: str) -> str:
    """minúsculas, sin tildes y sin espacios repetidos: para comparar, no para mostrar."""
    nfd = unicodedata.normalize("NFD", text)
    plain = "".join(c for c in nfd if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", plain).strip().lower()


def _text(value, limit: int = MAX_TEXT) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()[:limit]


def _strip_html(value: str) -> str:
    """Quita bloques <script>/<style> completos y cualquier otra etiqueta.

    La plantilla además escapa todo; esto evita mostrar basura como texto.
    """
    value = re.sub(r"(?is)<(script|style)\b.*?</\1\s*>", " ", value)
    value = re.sub(r"(?s)<[^>]*>", " ", value)
    value = value.replace("<", " ").replace(">", " ")
    return re.sub(r"\s+", " ", value).strip()


def _nombre(raw: str) -> str:
    return raw.title() if raw.isupper() else raw


def _telefono(raw, pais: str) -> tuple[str, str]:
    """Devuelve (texto para mostrar, número para tel:). Vacíos si no es usable."""
    texto = _text(raw, 40)
    digits = re.sub(r"\D", "", texto)
    if pais.casefold() == "colombia":
        if len(digits) == 12 and digits.startswith("57"):
            digits = digits[2:]
        if len(digits) == 10 and digits[0] == "3":  # celular
            return f"{digits[:3]} {digits[3:6]} {digits[6:]}", f"+57{digits}"
        if len(digits) == 10 and digits.startswith("60"):  # fijo con indicativo 60X
            return f"({digits[:3]}) {digits[3:6]} {digits[6:]}", f"+57{digits}"
    return "", ""  # formato desconocido: mejor no mostrar un número roto


def _coords(lat, lon) -> tuple[float, float] | None:
    try:
        lat, lon = float(lat), float(lon)
    except (TypeError, ValueError):
        return None
    if -90 <= lat <= 90 and -180 <= lon <= 180:
        return lat, lon
    return None


def _maps_url(coords, direccion: str, ciudad: str, pais: str) -> str:
    # Enlace universal de Google Maps: en celular abre la app de navegación.
    if coords:
        destino = f"{coords[0]},{coords[1]}"
    else:
        destino = ", ".join(p for p in (direccion, ciudad, pais) if p)
    return f"https://www.google.com/maps/dir/?api=1&destination={quote(destino, safe=',')}"


def _display_city(variants: list[str]) -> str:
    # Entre variantes de una misma ciudad: la que tenga tildes y, luego, la más corta.
    return sorted(variants, key=lambda v: (-sum(not c.isascii() for c in v), len(v)))[0]


def _read_rows(path: Path) -> list[dict]:
    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb.active
    rows = ws.iter_rows(values_only=True)
    header = [_fold(str(h)) if h is not None else "" for h in next(rows)]
    out = [dict(zip(header, r)) for r in rows if any(c is not None for c in r)]
    wb.close()
    return out


def build_catalog(path: Path) -> Catalogo:
    cat = Catalogo()
    candidatos: list[dict] = []

    for row in _read_rows(path):
        tid = _text(row.get("id"), 20) or "?"
        nombre = _text(row.get("nombre"), 120)
        ciudad_raw = _text(row.get("ciudad"), 80)
        direccion = _text(row.get("direccion"))
        if not nombre or not ciudad_raw or not direccion:
            cat.descartadas.append((tid, "faltan nombre, ciudad o dirección"))
            continue
        if _fold(_text(row.get("estado"), 30)) != "activa":
            cat.descartadas.append((tid, f"estado «{_text(row.get('estado'), 30)}»"))
            continue
        key = _fold(ciudad_raw)
        key = CITY_ALIASES.get(key, key)
        candidatos.append({"id": tid, "row": row, "nombre": _nombre(nombre),
                           "ciudad_raw": ciudad_raw, "ciudad_key": key, "direccion": direccion})

    # Duplicados: mismo nombre (sin mayúsculas/tildes) en la misma ciudad.
    vistos: dict[tuple[str, str], dict] = {}
    unicos: list[dict] = []
    for c in candidatos:
        k = (_fold(c["nombre"]), c["ciudad_key"])
        if k in vistos:
            cat.descartadas.append((c["id"], f"duplicada de {vistos[k]['id']}"))
            continue
        vistos[k] = c
        unicos.append(c)

    variantes: dict[str, list[str]] = {}
    for c in unicos:
        variantes.setdefault(c["ciudad_key"], []).append(c["ciudad_raw"])
    nombres = {k: _display_city(v) for k, v in variantes.items()}

    for c in unicos:
        row = c["row"]
        pais = _text(row.get("pais"), 60)
        ciudad = nombres[c["ciudad_key"]]
        coords = _coords(row.get("latitud"), row.get("longitud"))
        tel, tel_href = _telefono(row.get("telefono"), pais)
        cat.tiendas.append(Tienda(
            id=c["id"], nombre=c["nombre"], ciudad=ciudad,
            ciudad_slug=c["ciudad_key"].replace(" ", "-"),
            direccion=c["direccion"], telefono=tel, telefono_tel=tel_href,
            horario=_text(row.get("horario"), 120),
            observaciones=_strip_html(_text(row.get("observaciones"), 400))[:MAX_TEXT],
            maps_url=_maps_url(coords, c["direccion"], ciudad, pais),
            ubicacion_exacta=coords is not None,
        ))

    cat.tiendas.sort(key=lambda t: (_fold(t.ciudad), _fold(t.nombre)))
    conteo: dict[str, Ciudad] = {}
    for t in cat.tiendas:
        prev = conteo.get(t.ciudad_slug)
        conteo[t.ciudad_slug] = Ciudad(t.ciudad_slug, t.ciudad, (prev.total if prev else 0) + 1)
    cat.ciudades = sorted(conteo.values(), key=lambda c: _fold(c.nombre))

    for tid, motivo in cat.descartadas:
        log.warning("Tienda %s no se muestra: %s", tid, motivo)
    return cat


@lru_cache(maxsize=2)
def _cached(path: str, mtime: float) -> Catalogo:
    return build_catalog(Path(path))


def get_catalog() -> Catalogo:
    """Catálogo en memoria; se recarga solo si cambia el archivo."""
    path = Path(settings.TIENDAS_XLSX)
    return _cached(str(path), path.stat().st_mtime)
