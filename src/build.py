#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador estático del sitio de Veraly Grupo Jurídico.
No hay build en CI: este script se ejecuta localmente y emite HTML final
en las rutas limpias del sitemap (carpeta/index.html). GitHub Pages sirve
esos archivos tal cual. Fuente de verdad del copy: especificación funcional v1.0.

Uso:  python3 src/build.py
"""
import os, json, html, re, shutil, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ----------------------------------------------------------------------------
# Configuración del sitio
# ----------------------------------------------------------------------------
SITE = {
    "name": "Veraly Grupo Jurídico",
    "legal_name": "VERALY ABOGADOS S.A.S.",
    "nit": "902.052.667-7",
    "claim": "Defensa en delitos financieros",
    "base_url": "https://veraly.com.co",
    "locale": "es-CO",
    "email": "contacto@veraly.com.co",
    "phone_display": "+57 322 512 6199",
    "phone_href": "+573225126199",
    "whatsapp": "573225126199",  # WhatsApp de la firma (mismo número de contacto)
    "address": "Calle 16 # 4-68, oficina 1207, Bogotá",
    "hours": "Lunes a viernes, 8:00 a 18:00",
    # Agendamiento (Cal.com). Placeholder hasta conectar el calendario de la firma.
    "cal_link": "",  # p.ej. "veraly/consulta"  (TODO: cuenta Cal.com de la firma)
    # Redes sociales existentes (se enlazan en el pie y en sameAs del JSON-LD).
    # LinkedIn: dejar vacío hasta que exista la página de la firma (M16).
    "instagram": "https://www.instagram.com/veraly.col/",
    "linkedin": "",
    # Verificación de Google Search Console: dejar vacío hasta tener el código (M17).
    "gsc_verification": "",
}

# Isotipo "Convergencia" reutilizado del brandbook (cinco V hacia un punto).
LOGO_SVG = ('<svg viewBox="-140 -140 280 280" fill="none" aria-hidden="true" focusable="false">'
    '<g stroke="currentColor" stroke-width="17.6" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M -29.2 -120.8 L 0.0 -39.6 L 39.6 -72.0"/>'
    '<path d="M 105.6 -64.8 L 37.6 -12.0 L 80.4 15.6"/>'
    '<path d="M 94.4 80.4 L 23.2 32.0 L 10.0 81.2"/>'
    '<path d="M -47.2 114.8 L -23.2 32.0 L -74.0 34.8"/>'
    '<path d="M -124.0 -9.6 L -37.6 -12.0 L -56.0 -59.6"/></g>'
    '<circle cx="0" cy="0" r="16.0" fill="currentColor"/></svg>')

ICON_CHEVRON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
ICON_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>'
ICON_CLOSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'

# ----------------------------------------------------------------------------
# Datos: socios (dato cerrado) y artículos de arranque
# Formación/cargos PENDIENTES (decisión 03) — marcados como placeholder.
# ----------------------------------------------------------------------------
# Nombres confirmados por la firma (correo del 22 de diciembre de 2026). Los slugs
# conservan la forma anterior para no romper las URL ya publicadas.
SOCIOS = [
    {"slug": "kewin-santiago-canizales", "nombre": "Santiago Canizales Mesa",
     "practica": "Derecho tributario y migratorio",
     "aporte": "Analiza las contingencias tributarias sobre los flujos del esquema y las consecuencias migratorias que alcanzan a vinculados extranjeros."},
    {"slug": "miguel-bayter", "nombre": "Miguel Enrique Bayter Bechara",
     "practica": "Derecho corporativo",
     "aporte": "Aborda las controversias societarias sobre los actos anteriores a la intervención y la responsabilidad de administradores, revisores fiscales y terceros."},
    {"slug": "juan-david-naar", "nombre": "Juan David Sánchez Naar",
     "practica": "Derecho penal y derecho informático",
     "aporte": "Conduce la defensa penal por los artículos 316 y 316A y la evidencia digital del esquema, desde los actos urgentes hasta el juicio oral."},
    # Reincorporado a petición de la firma (correo del 17 de noviembre de 2026).
    {"slug": "javier-francisco-pisciotti-bayter", "nombre": "Javier Francisco Pisciotti Bayter", "iniciales": "JP",
     "practica": "Derecho laboral y de seguros",
     "aporte": "Resuelve las reclamaciones laborales de la sociedad intervenida y la exposición de las pólizas y garantías vinculadas al recaudo."},
]

ARTICLES = [
    {
        "slug": "diferencia-entre-estafa-y-captacion-masiva",
        "tema": "El fenómeno", "perfil": "A · B", "author": "juan-david-naar",
        "date_iso": "2026-08-12", "date_disp": "12 AGO 2026",
        "title": "Diferencia entre estafa y captación masiva",
        "h1": "¿Qué diferencia hay entre estafa y captación masiva?",
        "desc": "Estafa y captación masiva son delitos distintos: cambian el proceso, la defensa y la vía de recuperación. La captación activa un trámite administrativo.",
        "answer": "La estafa y la captación masiva y habitual son tipos penales distintos. La captación, además del proceso penal del artículo 316, activa un procedimiento administrativo especial ante la Superintendencia de Sociedades, con un mecanismo de devolución que la estafa no tiene. La calificación correcta cambia la estrategia completa.",
        "cta_target": "afectados",
    },
    {
        "slug": "captacion-con-libranzas-y-factoring",
        "tema": "El fenómeno", "perfil": "A · B · C", "author": "miguel-bayter",
        "date_iso": "2026-07-28", "date_disp": "28 JUL 2026",
        "title": "Captación montada sobre contratos legales: libranzas y factoring",
        "seo_title": "Libranzas y factoring: cuándo son captación · Veraly",
        "h1": "¿Cuándo un esquema de libranzas o factoring se convierte en captación?",
        "desc": "Contratos legales como libranzas y factoring pueden configurar captación cuando superan los umbrales o el rendimiento no tiene explicación razonable.",
        "answer": "Un esquema de libranzas o factoring, que son contratos legales en sí mismos, puede configurar captación masiva cuando el pasivo con el público supera los umbrales del artículo 2.18.2.1 del Decreto 1068 de 2015 o cuando el rendimiento ofrecido no tiene explicación financiera razonable, en los términos del artículo 6 del Decreto 4334 de 2008. Además, la Ley 1902 de 2018 introdujo un supuesto propio de la libranza, sin umbral alguno.",
        "cta_target": "cumplimiento",
    },
    {
        "slug": "que-hace-la-superintendencia-de-sociedades",
        "tema": "La intervención", "perfil": "A", "author": "miguel-bayter",
        "date_iso": "2026-07-10", "date_disp": "10 JUL 2026",
        "title": "Qué hace la Superintendencia de Sociedades con una captadora",
        "seo_title": "Qué hace la Supersociedades con una captadora · Veraly",
        "h1": "¿Qué hace la Superintendencia de Sociedades cuando interviene una captadora?",
        "desc": "La ruta administrativa del Decreto 4334 de 2008: toma de posesión, devolución de recursos y plazos, en paralelo al proceso penal.",
        "answer": "La Superintendencia de Sociedades ordena la toma de posesión de los bienes de la captadora mediante el procedimiento del Decreto 4334 de 2008. Sus decisiones tienen carácter jurisdiccional, efectos de cosa juzgada frente a todos y son de única instancia. A partir de ahí se abre el trámite de devolución de recursos a los afectados.",
        "cta_target": "afectados",
    },
    {
        "slug": "la-buena-fe-del-tercero-proveedor",
        "tema": "La defensa", "perfil": "B", "author": "juan-david-naar",
        "date_iso": "2026-06-24", "date_disp": "24 JUN 2026",
        "title": "La buena fe del tercero proveedor",
        "h1": "¿Qué es la buena fe del tercero proveedor en un proceso de captación?",
        "desc": "El estándar que, según la Sentencia C-145 de 2009, puede dejar fuera de la intervención a empleados y proveedores que actuaron de buena fe.",
        "answer": "La Sentencia C-145 de 2009 condicionó el artículo 5 del Decreto Ley 4334 de 2008 para que la intervención no alcance a los terceros de buena fe distintos de quienes entregaron recursos, como empleados y proveedores que actuaron en el ámbito de sus actividades lícitas ordinarias. Acreditar esa buena fe es un trabajo documental: contratos, controles, comunicaciones y decisiones registradas.",
        "cta_target": "defensa",
    },
]

# Cinco prácticas (composición de la firma, sin nombres — decisión del cliente).
PRACTICAS = [
    {"slug": "contractual-y-constitucional", "rama": "Contractual y constitucional",
     "aporte": "El debido proceso en un trámite de única instancia y el andamiaje contractual anterior a la toma de posesión."},
    {"slug": "tributaria-y-migratoria", "rama": "Tributaria y migratoria",
     "aporte": "Las contingencias tributarias sobre los flujos del esquema y las consecuencias migratorias de los vinculados."},
    {"slug": "corporativa", "rama": "Corporativa",
     "aporte": "Las controversias societarias sobre los actos anteriores a la intervención y la responsabilidad de administradores, revisores fiscales y terceros."},
    {"slug": "penal-e-informatica", "rama": "Penal e informática",
     "aporte": "La defensa penal por los artículos 316 y 316A y la evidencia digital, desde los actos urgentes hasta el juicio oral."},
    {"slug": "empresarial-y-laboral", "rama": "Empresarial y laboral",
     "aporte": "El análisis de la operación de la empresa y sus relaciones laborales para identificar obligaciones y anticipar contingencias en un caso de captación."},
]

TEMAS = ["El fenómeno", "La intervención", "La defensa", "La recuperación", "Prevención empresarial"]


def tres_vias_rows():
    """Las tres vías/responsabilidades como filas alternadas (compartido home + /firma)."""
    vias = [
        ("01", "VÍA ADMINISTRATIVA", "Ante la Superintendencia de Sociedades",
         "Las decisiones de toma de posesión para devolver tienen efectos de cosa juzgada erga omnes, se adoptan en única instancia y tienen carácter jurisdiccional (art. 3 del Decreto Ley 4334 de 2008). Contra la providencia que ordena las medidas no procede recurso alguno; contra la que acepta o rechaza las solicitudes de devolución procede reposición dentro de los tres días siguientes.", "via-admin", wave_svg()),
        ("02", "VÍA PENAL", "Artículos 316 y 316A del Código Penal",
         "Captación masiva y habitual, con prisión de 120 a 240 meses, y el tipo autónomo de no reintegro. A ellos suelen sumarse estafa agravada, lavado de activos y concierto para delinquir.", "via-penal", globe_svg()),
        ("03", "VÍA CIVIL", "Responsabilidad patrimonial",
         "Persigue el patrimonio personal de administradores, revisores fiscales, contadores y vinculados solventes por el faltante que la masa de la intervención no alcanza a cubrir.", "via-civil", wave_svg()),
    ]
    rows = ""
    for i, (num, eyb, h, d, ikey, media) in enumerate(vias):
        canvas = (f'<canvas class="via-canvas" data-icon="{ikey}" data-max="2300" '
                  f'data-dot="1.45" data-fit="0.84" aria-hidden="true"></canvas>')
        solid = solid_icon_svg(ikey, "ico-solid ico-solid--via", pad=18)
        media_html = (f'<div class="fr-media"><div class="fr-par">{media}{solid}{canvas}</div>'
                      f'<span class="fr-index" aria-hidden="true">{num}</span></div>')
        text_html = (f'<div class="fr-text">'
                     f'<p class="fr-eyebrow">{eyb}</p><h2>{esc(h)}</h2>'
                     f'<p class="lead" style="margin-top:1rem;color:var(--dim)">{esc(d)}</p></div>')
        inner = (media_html + text_html) if i % 2 == 0 else (text_html + media_html)
        rows += f'<div class="frow">{inner}</div>'
    return rows

def socio_by_slug(slug):
    return next(s for s in SOCIOS if s["slug"] == slug)

def esc(s):
    return html.escape(s, quote=True)

# ----------------------------------------------------------------------------
# Enlaces de navegación
# ----------------------------------------------------------------------------
SITUACIONES = [
    ("/afectados-por-captacion-masiva/", "Perdí dinero en un esquema de captación",
     "Vías administrativa, penal y civil, y los plazos que corren.", "afectado"),
    ("/defensa-en-captacion-masiva/", "Me investigan o me vincularon",
     "Defensa en los tres frentes para investigados y vinculados.", "investigado"),
    ("/cumplimiento-en-recaudo-masivo/", "Mi empresa recauda de muchas personas",
     "Revisión de encuadre frente a los umbrales de captación.", "empresa"),
]

# ----------------------------------------------------------------------------
# Plantillas compartidas
# ----------------------------------------------------------------------------
def brand(link=True, small=True):
    inner = (f'<span class="brand-mark" aria-hidden="true" style="width:30px;height:30px;color:currentColor;display:inline-block">{LOGO_SVG}</span>'
             f'<span class="brand-name"><b>Veraly</b>{" <i>Grupo Jurídico</i>" if small else ""}</span>')
    if link:
        return f'<a class="brand" href="/" aria-label="Veraly Grupo Jurídico, inicio">{inner}</a>'
    return f'<span class="brand">{inner}</span>'

def header_html(active=""):
    def cur(key):
        return ' aria-current="page"' if active == key else ''
    situ = "".join(
        f'<li><a href="{url}" data-situacion="{tag}"{cur(tag)}>{esc(t)}</a></li>'
        for url, t, d, tag in SITUACIONES)
    prac = "".join(
        f'<li><a href="/equipo/{p["slug"]}/">{esc(p["rama"])}</a></li>'
        for p in PRACTICAS)
    mega = (f'<div class="submenu submenu--mega">'
            f'<div class="submenu-col"><span class="submenu-h">Según su situación</span>'
            f'<ul>{situ}</ul></div>'
            f'<div class="submenu-col"><span class="submenu-h">Por práctica</span>'
            f'<ul>{prac}</ul></div></div>')
    # enlaces reutilizados (pill de escritorio y menú móvil)
    def links(prefix=""):
        return f'''<a href="/firma/"{cur('firma')}>La firma</a>
        <a href="/equipo/"{cur('equipo')}>Prácticas</a>
        <div class="has-sub">
          <button type="button" aria-haspopup="true">Soluciones {ICON_CHEVRON}</button>
          {mega}
        </div>
        <a href="/analisis/"{cur('analisis')}>Análisis</a>'''
    return f'''<a class="skip-link" href="#main">Saltar al contenido</a>
<header class="site-header floating">
  <div class="container nav">
    {brand()}
    <button class="nav-toggle" aria-label="Abrir menú" aria-expanded="false" aria-controls="nav-menu">{ICON_MENU}</button>
    <div class="nav-cluster">
      <nav class="nav-pill" aria-label="Navegación principal">{links()}</nav>
      <a class="nav-cta-btn" href="/contacto/"{cur('contacto')}>Contacto<span class="nav-cta-ico" aria-hidden="true"></span></a>
    </div>
    <div class="nav-menu-wrap" id="nav-menu">
      <ul class="nav-menu">
        <li><a href="/firma/"{cur('firma')}>La firma</a></li>
        <li><a href="/equipo/"{cur('equipo')}>Prácticas</a></li>
        <li class="has-sub">
          <button type="button" aria-haspopup="true">Soluciones {ICON_CHEVRON}</button>
          {mega}
        </li>
        <li><a href="/analisis/"{cur('analisis')}>Análisis</a></li>
        <li class="nav-cta"><a class="btn btn--primary" href="/contacto/"{cur('contacto')}>Contacto</a></li>
      </ul>
    </div>
  </div>
</header>'''

def _social_links():
    """Enlaces a las redes existentes (no vacías). Orden: Instagram, LinkedIn."""
    out = []
    if SITE.get("instagram"):
        out.append(("Instagram", SITE["instagram"]))
    if SITE.get("linkedin"):
        out.append(("LinkedIn", SITE["linkedin"]))
    return out

def _social_row():
    links = _social_links()
    if not links:
        return ""
    anchors = " ".join(
        f'<a href="{esc(url)}" target="_blank" rel="noopener me" data-pos="footer">{esc(name)}</a>'
        for name, url in links)
    return f'<div class="fm-row fm-row--social"><dt>Redes</dt><dd>{anchors}</dd></div>'

def footer_html():
    wa = (f'<a class="btn btn--ghost" href="https://wa.me/{SITE["whatsapp"]}" target="_blank" rel="noopener" data-whatsapp data-pos="footer">WhatsApp</a>'
          if SITE["whatsapp"] else '')
    soluciones = "".join(
        f'<a href="{url}">{esc(t)}</a>' for url, t, d, tag in SITUACIONES)
    return f'''<footer class="site-footer">
  <div class="container footer-top">
    <div class="footer-invite">
      <p class="eyebrow">Contacto</p>
      <p class="footer-lede">Hablemos de su caso<br>con la debida reserva.</p>
      <div class="footer-cta">
        {agendar_btn("Solicitar una consulta")}
        {wa}
      </div>
    </div>
    <dl class="footer-meta">
      <div class="fm-row"><dt>Correo</dt><dd><a href="mailto:{SITE["email"]}">{esc(SITE["email"])}</a></dd></div>
      <div class="fm-row"><dt>Teléfono</dt><dd><a href="tel:{SITE["phone_href"]}" data-pos="footer">{esc(SITE["phone_display"])}</a></dd></div>
      <div class="fm-row"><dt>Oficina</dt><dd>{esc(SITE["address"])}</dd></div>
      <div class="fm-row"><dt>Horario</dt><dd>{esc(SITE["hours"])}</dd></div>
      {_social_row()}
    </dl>
  </div>

  <div class="container footer-nav">
    <nav class="fn-col" aria-label="Navegación del pie">
      <h2>Navegación</h2>
      <a href="/firma/">La firma</a>
      <a href="/equipo/">Prácticas</a>
      <a href="/analisis/">Análisis</a>
      <a href="/preguntas-frecuentes/">Preguntas frecuentes</a>
      <a href="/contacto/">Contacto</a>
    </nav>
    <nav class="fn-col" aria-label="Soluciones">
      <h2>Soluciones</h2>
      {soluciones}
    </nav>
    <nav class="fn-col" aria-label="Legal">
      <h2>Legal</h2>
      <a href="/aviso-de-privacidad/">Aviso de privacidad</a>
      <a href="/aviso-legal/">Aviso legal</a>
      <a href="/politica-de-cookies/">Política de cookies</a>
    </nav>
  </div>

  <a class="container footer-brand" href="/" aria-label="Veraly Grupo Jurídico, inicio">
    <span class="footer-brand-mark" aria-hidden="true">{LOGO_SVG}</span>
    <span class="footer-brand-name"><b>Veraly</b> <i>Grupo Jurídico</i></span>
  </a>

  <div class="container footer-baseline">
    <span class="fb-copy">© 2026 · {esc(SITE["name"])}</span>
  </div>
</footer>'''

def mobile_bar_html():
    wa = (f'<a class="btn btn--ghost" href="https://wa.me/{SITE["whatsapp"]}" data-whatsapp data-pos="mobilebar">WhatsApp</a>'
          if SITE["whatsapp"] else
          '<a class="btn btn--ghost" href="/contacto/" data-pos="mobilebar">Escribir</a>')
    return f'''<div class="mobile-bar is-on">
  {agendar_btn("Solicitar una consulta")}
  {wa}
</div>'''

def burst_svg():
    import math
    parts = []
    N = 64
    for i in range(N):
        ang = 2 * math.pi * i / N
        r1 = 10
        r2 = 92 + (i % 8) * 12
        x1 = 140 + math.cos(ang) * r1; y1 = 140 + math.sin(ang) * r1
        x2 = 140 + math.cos(ang) * r2; y2 = 140 + math.sin(ang) * r2
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="currentColor" stroke-width="0.7"/>')
        parts.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="1.3" fill="currentColor"/>')
    return ('<svg class="burst" viewBox="0 0 280 280" fill="none" aria-hidden="true" '
            'style="color:var(--accent)">' + "".join(parts) + '</svg>')


def hero_media(variant=1):
    """Capa de video en loop para el fondo de los heroes. Hay cinco tomas
    (1–5; origen y licencia en assets/video/CREDITOS.md) que se reparten entre páginas para que cada
    hero muestre una escena distinta. El póster (fotograma real de la misma
    toma) se ve de inmediato, así no hay destello de fondo al cambiar de página."""
    try:
        v = int(str(variant))
    except ValueError:
        v = 1
    if v < 1 or v > 5:
        v = 1
    return (f'<div class="hero-media" aria-hidden="true">'
            f'<video class="hero-media-el" autoplay muted loop playsinline preload="auto" '
            f'poster="/assets/video/poster-{v}.webp">'
            f'<source src="/assets/video/hero-{v}.webm" type="video/webm">'
            f'<source src="/assets/video/hero-{v}.mp4" type="video/mp4">'
            f'</video>'
            f'</div>')


_tl_counter = [0]

def tl_video_media():
    """Media de galería tipo timeline: cada llamada usa una escena distinta (de
    las cinco tomas) para que no se repita el mismo preview. El póster se ve por
    defecto y el video real se reproduce al pasar el cursor."""
    _tl_counter[0] += 1
    v = ((_tl_counter[0] - 1) % 5) + 1
    return (f'<div class="pr-tl-media pr-tl-media--video">'
            f'<div class="pr-tl-par">'
            f'<img class="pr-tl-poster" src="/assets/video/poster-{v}.webp" alt="" aria-hidden="true" width="1280" height="720" loading="lazy">'
            f'<video class="pr-tl-anim" muted loop playsinline preload="none" '
            f'poster="/assets/video/poster-{v}.webp">'
            f'<source src="/assets/video/hero-{v}.webm" type="video/webm">'
            f'<source src="/assets/video/hero-{v}.mp4" type="video/mp4"></video>'
            f'</div>'
            f'</div>')


def pixels_strip(n=48, on_every=5):
    cells = "".join(
        f'<i class="{"on" if (k % on_every == 0 or k % on_every == 1) else ""}"></i>'
        for k in range(n))
    return f'<div class="pixel-strip"><div class="container"><div class="pixels" aria-hidden="true">{cells}</div></div></div>'


def convergence_svg():
    # Cinco trazos que convergen a un punto (traducción del isotipo a diagrama).
    import math
    parts = []
    cx, cy = 200, 150
    for i in range(5):
        ang = math.radians(-90 + i * 72)
        x = cx + math.cos(ang) * 130
        y = cy + math.sin(ang) * 110
        parts.append(f'<path class="trace-on" d="M {x:.0f} {y:.0f} L {cx} {cy}"/>')
        parts.append(f'<circle class="node" cx="{x:.0f}" cy="{y:.0f}" r="7"/>')
    parts.append(f'<circle class="dot" cx="{cx}" cy="{cy}" r="9"/>')
    return ('<svg class="circuit" viewBox="0 0 400 300" fill="none" aria-hidden="true" '
            'style="max-width:min(520px,100%);margin-inline:auto">' + "".join(parts) + '</svg>')


def globe_svg():
    import math
    cx, cy, R = 200, 150, 120
    dots = []
    for lat in range(-80, 81, 12):
        ry = math.sin(math.radians(lat))
        rx = math.cos(math.radians(lat))
        for lon in range(0, 360, 10):
            cl = math.cos(math.radians(lon))
            if cl < -0.15:  # solo hemisferio visible
                continue
            x = cx + R * rx * math.sin(math.radians(lon))
            y = cy + R * ry
            op = 0.25 + 0.55 * max(0, cl)
            r = 1.1 + 0.7 * max(0, cl)
            dots.append(f'<circle class="pt" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" opacity="{op:.2f}"/>')
    ring = (f'<ellipse cx="{cx}" cy="{cy}" rx="{R+18}" ry="{(R+18)*0.32:.0f}" fill="none" '
            f'stroke="currentColor" stroke-width="1" opacity="0.25" transform="rotate(-18 {cx} {cy})"/>')
    return ('<svg class="media-svg" viewBox="0 0 400 300" fill="none" aria-hidden="true" '
            'preserveAspectRatio="xMidYMid slice">' + ring + "".join(dots) + '</svg>')


def wave_svg():
    import math
    W, H = 400, 300
    dots = []
    for li in range(9):
        base = 120 + li * 16
        amp = 26 - li * 1.2
        for xi in range(0, 80):
            x = xi / 79 * W
            y = base + amp * math.sin(xi / 79 * math.pi * 2.4 + li * 0.5)
            op = 0.18 + 0.5 * (xi / 79)
            dots.append(f'<circle class="pt" cx="{x:.1f}" cy="{y:.1f}" r="1.3" opacity="{op:.2f}"/>')
    return ('<svg class="media-svg" viewBox="0 0 400 300" fill="none" aria-hidden="true" '
            'preserveAspectRatio="xMidYMid slice">' + "".join(dots) + '</svg>')


# ----------------------------------------------------------------------------
# Iconos de línea a medida para las tarjetas "Tres situaciones".
# Trazo fino, mismo lenguaje del isotipo. Cada <path>/<circle> lleva
# pathLength="1" (clase .ln) para dibujarse por scroll vía CSS; los puntos
# llevan clase .dot (aparecen por escala/opacidad). viewBox 96×96.
# ----------------------------------------------------------------------------
def _fic(inner):
    # Marca geométrica sólida (formas rellenas, estilo bold). Cada forma lleva
    # clase .sh para aparecer escalonada al entrar en viewport.
    return ('<svg class="fic fic--solid" viewBox="0 0 96 96" aria-hidden="true" focusable="false">'
            + inner + '</svg>')

def icon_recuperacion():
    # Moneda sólida con flecha al alza (hueco): recuperar el dinero.
    return _fic(
        '<path class="sh" fill-rule="evenodd" d="M21 48 a27 27 0 1 0 54 0 a27 27 0 1 0 -54 0'
        'M48 31 L63 47 L55 47 L55 65 L41 65 L41 47 L33 47 Z"/>')

def icon_defensa():
    # Escudo sólido con visto (hueco): defensa.
    return _fic(
        '<path class="sh" fill-rule="evenodd" d="M48 14 L76 25 V47 C76 65 63 75 48 81 C33 75 20 65 20 47 V25 Z'
        'M44 61 L30 47 L36 41 L44 49 L62 31 L68 37 Z"/>')

def icon_recaudo():
    # Edificio sólido con ventanas y puerta (huecos): la empresa.
    return _fic(
        '<path class="sh" d="M26 36 L48 21 L70 36 Z"/>'
        '<path class="sh" fill-rule="evenodd" d="M31 36 H65 V80 H31 Z'
        'M37 43 H45 V52 H37 Z M51 43 H59 V52 H51 Z'
        'M37 57 H45 V66 H37 Z M51 57 H59 V66 H51 Z'
        'M43 80 V68 H53 V80 Z"/>')


# ----------------------------------------------------------------------------
# Iconos SÓLIDOS de respaldo — MISMAS formas que legal-icons.js ICONS{}.
# Se usan como respaldo accesible: se muestran con prefers-reduced-motion y
# cuando el lienzo de partículas no llega a pintarse (algunos navegadores
# móviles). Así el icono SIEMPRE aparece; la animación queda para quien no
# tiene restricciones de movimiento. viewBox 96×96.
# ----------------------------------------------------------------------------
_ICON_SHAPES = {
    "recuperacion": [{"r": "evenodd", "d": "M21 48 a27 27 0 1 0 54 0 a27 27 0 1 0 -54 0M48 31 L63 47 L55 47 L55 65 L41 65 L41 47 L33 47 Z"}],
    "defensa": [{"r": "evenodd", "d": "M48 14 L76 25 V47 C76 65 63 75 48 81 C33 75 20 65 20 47 V25 ZM44 61 L30 47 L36 41 L44 49 L62 31 L68 37 Z"}],
    "recaudo": [{"d": "M26 36 L48 21 L70 36 Z"}, {"r": "evenodd", "d": "M31 36 H65 V80 H31 ZM37 43 H45 V52 H37 ZM51 43 H59 V52 H51 ZM37 57 H45 V66 H37 ZM51 57 H59 V66 H51 ZM43 80 V68 H53 V80 Z"}],
    "via-admin": [{"d": "M14 33 L48 15 L82 33 Z"}, {"rect": [17, 35, 62, 8, 2]}, {"rect": [20, 46, 8, 28, 2]}, {"rect": [33, 46, 8, 28, 2]}, {"rect": [47, 46, 8, 28, 2]}, {"rect": [60, 46, 8, 28, 2]}, {"rect": [14, 76, 68, 8, 2]}],
    "via-penal": [{"d": "M22 24 H30 V72 H22 Z"}, {"r": "evenodd", "d": "M30 24 H72 V72 H30 ZM38 33 H64 V36 H38 ZM38 42 H64 V45 H38 ZM38 51 H64 V54 H38 ZM38 60 H56 V63 H38 Z"}],
    "via-civil": [{"d": "M20 50 L48 25 L76 50", "s": 4.5}, {"d": "M28 50 V82 H68 V50", "s": 4.5}, {"d": "M42 61 V56 a6 6 0 0 1 12 0 V61", "s": 3.6}, {"r": "evenodd", "d": "M39 61 H57 Q59 61 59 63 V75 Q59 77 57 77 H39 Q37 77 37 75 V63 Q37 61 39 61 ZM48 65 a2.6 2.6 0 1 0 0.1 0 ZM47 68 H49 V74 H47 Z"}],
    "metodo-verificar": [{"d": "M20 48 a28 28 0 1 0 56 0 a28 28 0 1 0 -56 0", "s": 4}, {"d": "M35 49 L45 59 L63 37", "s": 5}],
    "metodo-hechos": [{"d": "M30 14 H58 L68 24 V82 H30 Z", "s": 4}, {"d": "M58 14 V24 H68", "s": 3.4}, {"d": "M38 37 H60", "s": 3}, {"d": "M38 47 H60", "s": 3}, {"d": "M38 57 H60", "s": 3}, {"d": "M38 67 H52", "s": 3}],
    "metodo-actores": [{"d": "M48 20 a10 10 0 1 0 0.1 0 Z"}, {"d": "M30 72 C30 56 66 56 66 72 L66 78 L30 78 Z"}, {"d": "M21 34 a7 7 0 1 0 0.1 0 Z"}, {"d": "M9 70 C9 58 33 58 33 70 L33 78 L9 78 Z"}, {"d": "M75 34 a7 7 0 1 0 0.1 0 Z"}, {"d": "M63 70 C63 58 87 58 87 70 L87 78 L63 78 Z"}],
    "metodo-rutas": [{"rect": [16, 24, 34, 6, 3]}, {"d": "M50 18 L68 27 L50 36 Z"}, {"rect": [16, 45, 34, 6, 3]}, {"d": "M50 39 L68 48 L50 57 Z"}, {"rect": [16, 66, 34, 6, 3]}, {"d": "M50 60 L68 69 L50 78 Z"}],
}

def _convergence_shapes():
    # Isotipo: cinco galones que convergen a un punto (mapeado a 96×96, igual que
    # en legal-icons.js: x' = 48 + x*0.3).
    S, O = 0.3, 48
    def m(x, y):
        return f"{O + x * S:.1f} {O + y * S:.1f}"
    arms = [
        [-29.2, -120.8, 0, -39.6, 39.6, -72.0],
        [105.6, -64.8, 37.6, -12.0, 80.4, 15.6],
        [94.4, 80.4, 23.2, 32.0, 10.0, 81.2],
        [-47.2, 114.8, -23.2, 32.0, -74.0, 34.8],
        [-124.0, -9.6, -37.6, -12.0, -56.0, -59.6],
    ]
    shp = [{"d": f"M{m(a[0], a[1])} L{m(a[2], a[3])} L{m(a[4], a[5])}", "s": 30 * S} for a in arms]
    shp.append({"d": f"M{O - 4.8} {O} a4.8 4.8 0 1 0 9.6 0 a4.8 4.8 0 1 0 -9.6 0"})
    return shp

def solid_icon_svg(key, cls="ico-solid", pad=0):
    """SVG sólido del icono <key> (relleno para figuras sólidas, trazo para las
    de contorno), a juego con la versión de partículas. <pad> agrega margen al
    viewBox para que, al rellenar un panel completo, la figura quede centrada y
    más pequeña (equivalente al data-fit del lienzo)."""
    shapes = _convergence_shapes() if key == "metodo-convergencia" else _ICON_SHAPES.get(key, [])
    parts = []
    for s in shapes:
        if "rect" in s:
            x, y, w, h, r = s["rect"]
            parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="currentColor"/>')
        elif s.get("s"):
            parts.append(f'<path d="{s["d"]}" fill="none" stroke="currentColor" stroke-width="{s["s"]}" '
                         f'stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            parts.append(f'<path d="{s["d"]}" fill="currentColor" fill-rule="{s.get("r", "nonzero")}"/>')
    vb = f"{-pad} {-pad} {96 + 2 * pad} {96 + 2 * pad}"
    return (f'<svg class="{cls}" viewBox="{vb}" aria-hidden="true" focusable="false">'
            + "".join(parts) + '</svg>')


def proceso_stepper():
    steps = [
        ("01", "Verificar", "Verificamos el conflicto antes de aceptar",
         "Cada consulta pasa por un protocolo interno: si la firma ya interviene en ese proceso por la orilla contraria, se declina y se explica por qué. Es la primera prueba de integridad.",
         "metodo-verificar", burst_svg()),
        ("02", "Hechos", "Reconstruimos los hechos",
         "Qué ocurrió, con qué documentos, en qué fechas y con qué trazabilidad financiera del esquema. El caso se sostiene sobre el expediente, no sobre la versión.",
         "metodo-hechos", wave_svg()),
        ("03", "Actores", "Ubicamos a cada actor",
         "Quién ocupó cada posición, captador, administrador, revisor, contador, proveedor o afectado, y qué consecuencia jurídica arrastra. La defensa empieza por saber si usted debe estar ahí.",
         "metodo-actores", globe_svg()),
        ("04", "Rutas", "Ordenamos las tres vías",
         "Qué vías están abiertas, cuáles ya precluyeron y en qué orden conviene activarlas. La estrategia está en decidir el orden de cada una y contra quién se dirige.",
         "metodo-rutas", wave_svg()),
        ("05", "Convergencia", "Cinco prácticas, un expediente",
         "Las cinco prácticas trabajan el mismo caso desde sus ramas del derecho. El resultado no se reparte por especialidad: se construye en la intersección.",
         "metodo-convergencia", convergence_svg()),
    ]
    rail = "".join(f'<li class="{"on" if i == 0 else ""}"><span>0{i + 1}</span></li>' for i in range(len(steps)))
    steps_html = ""
    for i, (num, chip, h, d, ikey, media) in enumerate(steps):
        active = " active" if i == 0 else ""
        canvas = (f'<canvas class="step-canvas" data-icon="{ikey}" data-max="2600" '
                  f'data-dot="1.2" data-fit="0.96" data-net data-glow aria-hidden="true"></canvas>')
        solid = solid_icon_svg(ikey, "ico-solid ico-solid--step", pad=16)
        steps_html += f'''<div class="step{active}" data-i="{i}">
  <div class="step-visual">{media}{solid}{canvas}</div>
  <div class="step-body">
    <p class="step-chip"><span class="step-n">{num}</span><span class="step-l">{esc(chip)}</span></p>
    <h2>{esc(h)}</h2>
    <p class="step-d">{esc(d)}</p>
  </div>
</div>'''
    return f'''<section class="stepper" id="metodo">
  <div class="section stepper-intro"><div class="container tc">
    <p class="eyebrow">Por qué esta firma</p>
    <h2 style="max-width:18ch">El método, paso a paso</h2>
    <p class="lead" style="margin-top:1rem;max-width:56ch">No hay atajos ni promesas: hay un método. Así se construye un caso de fraude financiero en Veraly.</p>
  </div></div>
  <div class="stepper-track">
    <div class="stepper-sticky"><div class="stepper-inner">
      {steps_html}
      <ol class="stepper-rail" aria-hidden="true">{rail}</ol>
    </div></div>
  </div>
</section>'''


def marco_reveal(eyebrow="El marco que trabajamos", phrases=None, cards=None, section_id="marco"):
    if phrases is None:
        phrases = [
            "Trabajamos figuras jurídicas, || no casos sueltos.",
            "Cada intervención se ordena sobre un marco normativo preciso.",
            "Decreto 4334, artículos 316 y 316A, y la jurisprudencia que los interpreta.",
        ]
    if cards is None:
        # URLs oficiales (TODO: verificar/ajustar por la firma — decisión pendiente).
        cards = [
            ("Decreto 4334 / 2008", "Intervención", "https://www.secretariasenado.gov.co/senado/basedoc/decreto_4334_2008.html"),
            ("Art. 316 CP", "Captación masiva", "https://www.secretariasenado.gov.co/senado/basedoc/ley_0599_2000_pr012.html"),
            ("Art. 316A CP", "No reintegro", "https://www.secretariasenado.gov.co/senado/basedoc/ley_0599_2000_pr012.html"),
            ("Decreto 1068 / 2015", "Umbrales", "https://www.secretariasenado.gov.co/senado/basedoc/decreto_1068_2015.html"),
            ("Ley 1902 / 2018", "Libranzas", "https://www.secretariasenado.gov.co/senado/basedoc/ley_1902_2018.html"),
            ("Sentencia C‑145 / 2009", "Presunciones", "https://www.corteconstitucional.gov.co/relatoria/2009/C-145-09.htm"),
        ]
    def words(s):
        # "||" fuerza un salto de línea (sin contar como palabra en el reveal).
        return " ".join(
            "<br>" if w == "||" else f'<span class="w">{esc(w)}</span>'
            for w in s.split(" "))
    phr = "".join(
        f'<p class="reveal-phrase{" active" if i == 0 else ""}" data-i="{i}">{words(s)}</p>'
        for i, s in enumerate(phrases))
    rc = "".join(
        f'<a class="rc" href="{u}" target="_blank" rel="noopener" data-norma="{esc(k)}">'
        f'<span class="t-k">{esc(k)}</span><span class="t-d">{esc(d)}</span>'
        f'<span class="rc-go" aria-hidden="true">Ver norma <i>↗</i></span></a>'
        for k, d, u in cards)
    cards_html = f'<div class="reveal-cards">{rc}</div>' if cards else ""
    # Sin tarjetas (solo frases) => rotación automática por tiempo, sin fijar
    # la sección; con tarjetas => reveal por scroll.
    auto = ' data-autorotate="1"' if not cards else ''
    return f'''<section class="reveal" id="{section_id}">
  <div class="reveal-track"{auto}>
    <div class="reveal-sticky">
      <p class="eyebrow reveal-eyebrow">{esc(eyebrow)}</p>
      <div class="reveal-phrases">{phr}</div>
      {cards_html}
    </div>
  </div>
</section>'''


def agendar_btn(label="Solicitar una consulta", primary=True, href="/contacto/"):
    # Canal principal = formulario. El botón lleva al formulario de /contacto/
    # (no a una agenda): la firma verifica el conflicto de interés antes de la
    # primera conversación, así que una reserva directa no aplica. WhatsApp es la
    # vía rápida.
    cls = "btn btn--primary" if primary else "btn btn--ghost"
    return f'<a class="{cls}" href="{href}" data-pos="cta">{esc(label)}</a>'


def assistant_html():
    # Botón flotante de WhatsApp, en color de marca (menta sobre teal).
    if not SITE["whatsapp"]:
        return ""
    return f'''<aside aria-label="Contacto rápido"><a class="wa-fab" href="https://wa.me/{SITE["whatsapp"]}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp" data-whatsapp data-pos="fab">
  <svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 .5C7.4.5.5 7.4.5 16c0 2.8.7 5.4 2 7.7L.5 31.5l8-2.1c2.2 1.2 4.8 1.9 7.5 1.9 8.6 0 15.5-6.9 15.5-15.5S24.6.5 16 .5zm0 28c-2.5 0-4.8-.7-6.8-1.8l-.5-.3-4.7 1.2 1.3-4.6-.3-.5C3.9 20.4 3.2 18.3 3.2 16 3.2 8.9 8.9 3.2 16 3.2S28.8 8.9 28.8 16 23.1 28.5 16 28.5zm7-9.6c-.4-.2-2.3-1.1-2.6-1.3-.4-.1-.6-.2-.9.2-.3.4-1 1.3-1.2 1.5-.2.2-.4.3-.8.1-.4-.2-1.6-.6-3.1-1.9-1.1-1-1.9-2.3-2.1-2.7-.2-.4 0-.6.2-.8.2-.2.4-.4.5-.7.2-.2.2-.4.3-.6.1-.3 0-.5 0-.7 0-.2-.9-2.1-1.2-2.9-.3-.7-.6-.6-.9-.7h-.7c-.2 0-.6.1-1 .5-.3.4-1.3 1.3-1.3 3.1s1.3 3.6 1.5 3.9c.2.3 2.6 4 6.3 5.6.9.4 1.6.6 2.1.8.9.3 1.7.2 2.3.1.7-.1 2.3-.9 2.6-1.8.3-.9.3-1.6.2-1.8-.1-.1-.3-.2-.7-.4z"/></svg>
  <span class="wa-fab-label">WhatsApp</span>
</a></aside>'''


def jsonld(objects):
    if not objects:
        return ""
    out = []
    for o in objects:
        out.append('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>')
    return "\n".join(out)

_ver_cache = {}

def _asset_ver(path):
    """Huella corta del contenido del archivo. El servidor guarda css/js siete
    días en el navegador: sin esto, quien ya visitó el sitio vería el HTML nuevo
    con los estilos (o los videos) anteriores."""
    if path not in _ver_cache:
        f = os.path.join(ROOT, path.lstrip("/"))
        _ver_cache[path] = (hashlib.md5(open(f, "rb").read()).hexdigest()[:8]
                            if os.path.isfile(f) else "")
    return _ver_cache[path]

def version_assets(html_text):
    def rep(m):
        v = _asset_ver(m.group(2))
        return f'{m.group(1)}{m.group(2)}?v={v}"' if v else m.group(0)
    return re.sub(r'((?:href|src|poster)=")(/assets/(?:css|js|video|img)/[^"?#]+)"', rep, html_text)

def hero_preload(body):
    """El póster del hero es lo primero que se ve: se pide antes que el video."""
    m = re.search(r'<div class="hero-media"[^>]*><video[^>]*poster="([^"]+)"', body)
    return (f'\n<link rel="preload" href="{m.group(1)}" as="image" fetchpriority="high">' if m else "")

def document(meta, body):
    return version_assets(_document(meta, body))

def _document(meta, body):
    canonical = SITE["base_url"] + meta["path"]
    title = meta["title"]
    desc = meta["description"]
    og_type = meta.get("og_type", "website")
    og_image = SITE["base_url"] + meta.get("og_image", "/assets/og/og-cover.jpg")
    schema = jsonld(meta.get("schema", []))
    body_class = meta.get("body_class", "")
    mobile_bar = mobile_bar_html() if meta.get("mobile_bar") else ""
    return f'''<!doctype html>
<html lang="{SITE["locale"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canonical)}">
<meta name="robots" content="{esc(meta.get("robots", "index,follow,max-image-preview:large"))}">{(chr(10) + '<meta name="google-site-verification" content="' + esc(SITE["gsc_verification"]) + '">') if SITE.get("gsc_verification") else ''}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{esc(SITE["name"])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(canonical)}">
<meta property="og:locale" content="es_CO">
<meta property="og:image" content="{esc(og_image)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(SITE["name"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(og_image)}">
<meta name="theme-color" content="#05292C">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/icon-32.png">
<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/archivo-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/playfair-700.woff2" as="font" type="font/woff2" crossorigin>{hero_preload(body)}
<link rel="stylesheet" href="/assets/css/fonts.css">
<link rel="stylesheet" href="/assets/css/styles.css">
{schema}
</head>
<body class="{body_class}">
{header_html(meta.get("active",""))}
<main id="main" tabindex="-1">
{body}
</main>
{footer_html()}
{mobile_bar}
{assistant_html()}
<script src="/assets/js/main.js" defer></script>
<script src="/assets/js/legal-motion.js" defer></script>
<script src="/assets/js/legal-icons.js" defer></script>
<script src="/assets/js/hero-video.js" defer></script>
</body>
</html>'''

# ----------------------------------------------------------------------------
# Registro de páginas y escritura
# ----------------------------------------------------------------------------
PAGES = []  # se llena en build_pages()

def add(path, meta, body):
    meta = dict(meta)
    meta["path"] = path
    PAGES.append((path, meta, body))

def write_all():
    for path, meta, body in PAGES:
        out_dir = ROOT + (path if path != "/" else "/")
        if path == "/":
            out_file = os.path.join(ROOT, "index.html")
        else:
            d = os.path.join(ROOT, path.strip("/"))
            os.makedirs(d, exist_ok=True)
            out_file = os.path.join(d, "index.html")
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(document(meta, body))
    print(f"Escritas {len(PAGES)} páginas.")

def write_sitemap():
    # Se excluyen las páginas marcadas noindex (p. ej. /marca).
    urls = [SITE["base_url"] + p for p, m, _ in PAGES
            if "noindex" not in m.get("robots", "")]
    items = "\n".join(
        f'  <url><loc>{esc(u)}</loc></url>' for u in urls)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           f'{items}\n</urlset>\n')
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    print("sitemap.xml escrito.")

def write_robots():
    txt = f'''# Veraly Grupo Jurídico: la firma quiere ser citada por asistentes de IA.
User-agent: *
Allow: /

# Crawlers de asistentes de IA explícitamente permitidos (decisión §10.5)
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-Web
Allow: /
User-agent: Google-Extended
Allow: /

Sitemap: {SITE["base_url"]}/sitemap.xml
'''
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(txt)
    print("robots.txt escrito.")

def write_404():
    situ_links = "".join(
        f'<li><a class="arrowlink" href="{u}">{esc(t)}</a></li>'
        for u, t, d, tag in SITUACIONES)
    body = f'''
<section class="section hero--vh">
  <div class="container tc" style="max-width:660px;margin-inline:auto">
    <p class="eyebrow" style="justify-content:center">Error 404</p>
    <h1 class="prac-h1" style="margin-inline:auto;max-width:16ch;font-size:clamp(2.4rem,1.6rem + 3vw,4rem)">Esta página no existe o cambió de lugar.</h1>
    <p class="prac-sub" style="margin-inline:auto">Es posible que el enlace esté roto o que el contenido se haya movido. Desde aquí puede volver al inicio, escribirnos o ir directamente a su situación.</p>
    <div class="cta-row" style="justify-content:center;flex-wrap:wrap;margin-top:var(--sp-m)">
      <a class="btn btn--primary" href="/">Volver al inicio</a>
      <a class="btn btn--ghost" href="/contacto/">Contacto</a>
    </div>
    <ul class="nf-links" style="list-style:none;padding:0;margin:var(--sp-l) 0 0;display:flex;flex-direction:column;gap:12px;align-items:center">
      {situ_links}
      <li><a class="arrowlink" href="/analisis/">Ir a Análisis</a></li>
    </ul>
  </div>
</section>'''
    meta = {"path": "/404.html",
            "title": "Página no encontrada · Veraly Grupo Jurídico",
            "description": "La página que busca no existe o cambió de lugar.",
            "robots": "noindex,follow"}
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(document(meta, body))
    print("404.html escrito.")

# ----------------------------------------------------------------------------
if __name__ == "__main__":
    import build_pages  # define las páginas usando add()
    build_pages.build(globals())
    write_all()
    write_sitemap()
    write_robots()
    write_404()
