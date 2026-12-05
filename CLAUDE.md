# Reglas para la IA — portal de tiendas La Poción

## Producto
Portal público de tiendas: leer `datos/tiendas.xlsx`, mostrar tiendas (móvil primero), filtro por ciudad solo con ciudades con tiendas, botón «Cómo llegar» por tienda.

## Marca (`marca/colores.md` manda)
- Fondo blanco. Rosa `#E50076` = botones y acentos. Púrpura `#5C0F8B` = piezas especiales/degradado con rosa, nunca reemplazado.
- Texto `#54565A` (carbón, nunca de fondo); secundario `#6B6D71`. Teal `#1DCAD3` y `#17A8B0` solo para datos/apoyo.
- Colores de producto: nunca de fondo ni todos a la vez. No inventar colores nuevos fuera de la paleta.
- Fuente: `'TTZ', system-ui, 'Segoe UI', Roboto, sans-serif`.

## Técnica
- Django, sin base de datos. Toda limpieza de datos en `tiendas/loader.py`, con tests.
- Sin servicios de pago ni API keys. Sin dependencias nuevas sin justificarlas.
- Seguridad: es público. Nada de `|safe`, `mark_safe`, scripts/estilos inline (CSP estricta), ni input del usuario sin validar.
- No inventar datos (p. ej. coordenadas faltantes). Documentar toda decisión sobre datos en `DECISIONES.md` (máx. 1 página).

## Diseño
Evitar el look genérico de IA (tarjetas grises, degradados al azar, emojis). Decisiones visuales con motivo de marca.

## Flujo
Commits pequeños y descriptivos; no aplastar historial. Antes de cerrar: correr tests, mirar la página en 390 px y en escritorio, revisar que no haya errores de consola.
