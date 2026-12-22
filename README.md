# Veraly Grupo Jurídico — Sitio web

Sitio institucional de Veraly Grupo Jurídico, despacho boutique especializado en
captación masiva y habitual (fraude financiero). Implementa la especificación
funcional v1.0 (Workstream 2, bloques #1 y #3).

## Publicación (dominio propio `veraly.com.co`)

Este repositorio se sirve con **GitHub Pages desde la rama `main`, carpeta raíz
(`/root`)**, con dominio propio `veraly.com.co` (archivo `CNAME`). El HTML de la
raíz ya usa rutas absolutas desde `/`, listo para el dominio.

Para publicar un cambio: editar en `src/`, regenerar y subir.

```bash
python3 src/build.py && python3 src/build_pages.py \
  && python3 src/build_pages_2.py && python3 src/build_pages_3.py
git add -A && git commit -m "..." && git push
```

El brandbook («Sistema de marca») vive como página aparte en `brandbook/`
(`veraly.com.co/brandbook/`); no lo genera el build. No hace falta `deploy_pages.py`
con el dominio propio: ese script solo sirve para una página de proyecto en un
subpath (`…github.io/REPO/`).

## Arquitectura

Sitio **estático** (HTML/CSS/JS sin dependencias) servido por GitHub Pages. Las
páginas se generan con un script Python a partir de plantillas y datos, y el HTML
final se commitea en rutas limpias (`carpeta/index.html`).

Arquitectura de dos capas:

- **Capa 1 · institucional:** `/`, `/firma`, `/equipo` (+ ficha por socio),
  `/contacto`.
- **Capa 2 · intención:** `/afectados-por-captacion-masiva`,
  `/defensa-en-captacion-masiva`, `/cumplimiento-en-recaudo-masivo`,
  `/analisis` (+ artículos).
- **Legales:** `/aviso-de-privacidad`, `/aviso-legal`, `/politica-de-cookies`.

El brandbook interactivo ("Sistema de marca") NO lo genera este build: vive como
página independiente en `brandbook/` dentro de la rama `gh-pages` (se sirve en
`…/VERALY/brandbook/`). No lo sobrescribas al desplegar.

## Estructura

```
index.html, <ruta>/index.html   Páginas generadas (NO editar a mano)
assets/css/  assets/js/  assets/fonts/   Sistema de diseño y fuentes autoalojadas
src/build.py                    Generador: configuración, plantillas, sitemap, robots
src/build_pages*.py             Contenido (copy final) de cada página
sitemap.xml, robots.txt         Generados por el build
```

## Regenerar el sitio

```bash
python3 src/build.py          # genera el HTML en la raíz del repo
python3 src/build_pages.py    # + build_pages_2.py, build_pages_3.py (copy de cada página)
```

El HTML de la raíz usa rutas absolutas desde `/` (listo para un dominio propio).

## Compilar para publicar

`src/deploy_pages.py` copia la salida a `docs/` reescribiendo las rutas al subpath
indicado:

```bash
python3 src/deploy_pages.py            # base /VERALY  (vista previa en GitHub Pages de proyecto)
python3 src/deploy_pages.py ""         # base /        (dominio propio, p. ej. veraly.com.co)
```

Para producción en dominio propio se usa la base `/`; verificar que
`grep -r "/VERALY" docs/` no devuelva nada antes de publicar.

## Diseño

Identidad "Convergencia": tema teal (`#05292C`) con acento menta (`#89F5E5`),
tipografías Playfair Display (títulos), Archivo (texto) y Jost (UI). Derivado del
brandbook. Objetivos: WCAG 2.1 AA, JS mínimo, HTML semántico citable por IA.

## Pendientes que condicionan la publicación

Marcados en el código con `TODO` / notas. Ver §17 de la especificación:

- **03** Formación, títulos y cargos de los cuatro socios publicados (bloquea `/equipo`).
- **05** Dominio canónico (`veraly.co` vs. dominio de Semrush) — bloquea despliegue.
- **06** Aprobación de aviso de privacidad y aviso legal.
- **07** Dirección física, teléfono y correo definitivos (footer/contacto).
- Config del formulario (endpoint), GA4 (`GA_ID`) y WhatsApp en `assets/js/main.js`.
- Guía de plazos (PDF, Perfil A) y cuestionario de encuadre (PDF, Perfil C).
