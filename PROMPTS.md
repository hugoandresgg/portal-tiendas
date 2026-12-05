# Prompts y dirección de la IA

Herramienta: Claude Code (Claude Sonnet 5.5). Reglas permanentes en [CLAUDE.md](CLAUDE.md).

## Prompt principal
Se entregó a la IA el enunciado completo (`ENUNCIADO.md`) junto con `marca/colores.md`, `datos/tiendas.xlsx` y `.gitignore`, sin instrucciones adicionales: el enunciado hizo de prompt.

## Cómo se dirigió y revisó (orden real del trabajo)
1. Inspeccionar el Excel **antes** de escribir código, para listar las imperfecciones (ciudades con variantes, duplicado T011, cerradas, coordenadas vacías, teléfonos mixtos, `<script>` en observaciones).
2. Capa de datos primero (`loader.py`), verificada imprimiendo el resultado fila por fila.
3. Diseño con la paleta; se calculó el contraste y se quitaron dos colores que la IA había inventado para el hover (se reemplazaron por anillos con colores de la paleta) y el borde gris fuera de paleta.
4. Capturas en 390 px y 1200 px y revisión de consola.
5. Tests; el único fallo fue un test mal escrito (contaba `aria-hidden`), no la página.
6. `check --deploy`: se añadió CSRF por higiene; HSTS subdominios/preload se dejan fuera a propósito.

> Candidato: si usaste prompts adicionales, añádelos aquí tal cual los escribiste.
