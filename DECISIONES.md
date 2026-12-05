# Decisiones

## Qué decidí y por qué
- **Django, sin base de datos.** La intranet ya es Django: así `tiendas/` se copia tal cual. Con 12 filas, un modelo y migraciones serían ruido; el Excel se lee y se limpia en memoria (`loader.py`) y se recarga si cambia.
- **HTML renderizado en el servidor + un JS de 30 líneas.** Carga rápida en celular y funciona sin JS (el filtro es un `GET ?ciudad=`). El JS solo evita recargar.
- **Filtro = `<select>` nativo.** En móvil es lo más cómodo y accesible; con 5 ciudades un autocompletar no aporta. Solo ofrece ciudades con tiendas visibles, con su conteo.
- **Cómo llegar = enlace universal de Google Maps** (`/maps/dir/?api=1&destination=`). Sin API key ni tarjeta; en celular abre la app. Usa coordenadas; si faltan, usa la dirección.
- **Marca.** Fondo blanco; rosa solo en botón y acento; púrpura solo en la cabecera (degradado al rosa); carbón para texto; teal para datos (horario, borde, íconos). No usé colores de producto: no había categorías que distinguir. Los grises de borde derivan del gris claro. Verifiqué contraste: blanco sobre rosa 4,6:1.
- **Seguridad.** Autoescape de Django + se quita HTML del Excel al leerlo; CSP estricta (`default-src 'none'`, sin scripts ni estilos inline); X-Frame-Options, nosniff, Referrer y Permissions-Policy; solo GET; `?ciudad=` se valida contra la lista; `SECRET_KEY` obligatoria fuera de debug; HSTS y HTTPS forzado; sin sesiones ni admin. Enlaces externos con `noopener`.

## Qué dejé por fuera
Mapa embebido (exigiría un proveedor y sus claves), «cerca de mí» con geolocalización (permiso intrusivo; sin coordenadas fiables en 1 tienda), «abierto ahora» (los horarios son texto libre), panel para editar tiendas, fuente TTZ (no hay archivo: cae a `system-ui`), logo (no se entregó; uso el nombre en texto), limitador de peticiones (se pone en el proxy/CDN).

## Datos que venían mal
| Caso | Decisión |
|---|---|
| «Santiago de Cali» y «Cali»; «Bogota» y «Bogotá» | Una sola ciudad (alias + comparación sin tildes); se muestra la forma con tilde |
| T011 repite a T001 (otro formato, mayúsculas) | Se descarta T011; se detecta por nombre normalizado + ciudad |
| T009 y T012 «Cerrada» | No se muestran. Pereira desaparece del filtro porque solo tenía una cerrada |
| T007 sin coordenadas | Se muestra; Cómo llegar usa dirección + ciudad y la tarjeta lo avisa. No inventé coordenadas |
| Teléfonos en 6 formatos | Se normalizan a «(602) 555 0101» / «310 555 0103» y enlace `tel:+57…`; si no es válido no se muestra |
| T010 con `<script>` en observaciones | Se elimina la etiqueta y su contenido al leer, y además se escapa al pintar |
| T011 en MAYÚSCULAS | Se pasa a título (si se conserva la tienda) |

## Si fueran 2.000 tiendas en 4 países
Pasar a PostgreSQL con modelo `Tienda` (país, ciudad normalizada como tabla, lat/lng con índice; PostGIS para «más cercanas»), importación validada con reporte de errores en vez de leer el Excel en cada arranque, filtro País → Ciudad con búsqueda, paginación o carga por ciudad (JSON), mapa con agrupación de marcadores, geocodificar al importar, teléfonos con `phonenumbers`, i18n/zonas horarias por país, caché/CDN delante y limitación de peticiones.
