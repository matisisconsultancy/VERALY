# -*- coding: utf-8 -*-
"""Definición del contenido de cada página. Copy final de la especificación v1.0."""

import os as _os

def build(g):
    add = g["add"]; esc = g["esc"]; SITE = g["SITE"]
    SOCIOS = g["SOCIOS"]; ARTICLES = g["ARTICLES"]; SITUACIONES = g["SITUACIONES"]
    socio_by_slug = g["socio_by_slug"]; TEMAS = g["TEMAS"]; jsonld = g["jsonld"]
    PRACTICAS = g["PRACTICAS"]; agendar = g["agendar_btn"]
    burst = g["burst_svg"]; pixels = g["pixels_strip"]; convergence = g["convergence_svg"]
    globe = g["globe_svg"]; wave = g["wave_svg"]
    ic_recup = g["icon_recuperacion"]; ic_def = g["icon_defensa"]; ic_recaudo = g["icon_recaudo"]
    stepper = g["proceso_stepper"]; marco = g["marco_reveal"]
    B = SITE["base_url"]

    # -------- helpers de componentes --------
    hero_media = g["hero_media"]
    def section(inner, cls="", tight=False, media=None, hero_v=1):
        c = "section" + (" section--tight" if tight else "")
        if cls:
            c += " " + cls
        # los heroes llevan un video de fondo en loop automáticamente (toma hero_v)
        if media is None:
            media = hero_media(hero_v) if "hero" in cls.split() else ""
        return f'<section class="{c}">{media}<div class="container">{inner}</div></section>'

    def crumbs(items, inline=False):
        # items: list of (label, href|None)
        # inline=True: migas integradas DENTRO del hero (sobre el video), sin su
        # propio contenedor ni el espacio para la barra fija.
        parts = []
        for i, (label, href) in enumerate(items):
            if href:
                parts.append(f'<a href="{href}">{esc(label)}</a>')
            else:
                parts.append(esc(label))
            if i < len(items) - 1:
                parts.append('<span>›</span>')
        cls = "crumbs crumbs--hero" if inline else "crumbs container"
        return f'<nav class="{cls}" aria-label="Migas de pan">{"".join(parts)}</nav>'

    def faq_block(items):
        # items: list of (question, answer_html)
        rows = "".join(
            f'<details><summary>{esc(q)}</summary><div class="faq-a">{a}</div></details>'
            for q, a in items)
        return f'<div class="faq">{rows}</div>'

    def faq_schema(items):
        return {
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": re_text(a)}}
                for q, a in items]
        }

    def re_text(htmls):
        import re
        return re.sub(r"<[^>]+>", "", htmls).strip()

    def contact_form(perfil, submit_label="Enviar", compact=False):
        wa = (f'<a class="btn btn--ghost" href="https://wa.me/{SITE["whatsapp"]}" data-whatsapp data-pos="form">Escribir por WhatsApp</a>'
              if SITE["whatsapp"] else
              f'<a class="btn btn--ghost" href="mailto:{SITE["email"]}" data-pos="form">Escribir por correo</a>')
        return f'''<form class="form-wrap" data-veraly-form data-perfil="{perfil}" novalidate>
  <p class="form-note">Pedimos tres datos: su nombre, una vía de contacto y una línea de contexto. <strong>No escriba los hechos de su caso aquí.</strong> Los detalles se conversan; no necesitan quedar por escrito antes de que exista relación profesional.</p>
  <div class="field">
    <label for="{perfil}-nombre">Nombre</label>
    <input type="text" id="{perfil}-nombre" name="nombre" required minlength="2" autocomplete="name">
    <p class="field-error">Indique su nombre (mínimo 2 caracteres).</p>
  </div>
  <div class="field">
    <label for="{perfil}-contacto">Vía de contacto <span class="hint">Correo o teléfono</span></label>
    <input type="text" id="{perfil}-contacto" name="contacto" required data-validate="contact" autocomplete="email">
    <p class="field-error">Indique un correo o teléfono válido.</p>
  </div>
  <div class="field">
    <label for="{perfil}-contexto">Una línea de contexto <span class="hint">Opcional · máx. 200 caracteres</span></label>
    <input type="text" id="{perfil}-contexto" name="contexto" maxlength="200" data-maxcount="200" aria-describedby="{perfil}-count">
    <p class="char-count" id="{perfil}-count">0 / 200</p>
  </div>
  <div class="check">
    <input type="checkbox" id="{perfil}-auth" name="autorizacion" required>
    <label for="{perfil}-auth">Autorizo el tratamiento de mis datos personales conforme a la <a href="/aviso-de-privacidad/">política de tratamiento de datos</a> (Ley 1581 de 2012).</label>
  </div>
  <input type="checkbox" name="botcheck" class="hp-field" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button type="submit" class="btn btn--primary">{submit_label}</button>
  <div class="form-status" role="status" aria-live="polite"></div>
</form>'''

    def trust_list():
        return '''<ul class="trust-list">
  <li>Respondemos en un plazo máximo de 24 horas hábiles.</li>
  <li>Toda consulta pasa por verificación previa de conflicto de interés antes de aceptarse.</li>
  <li>Sus datos se tratan conforme a la Ley 1581 de 2012. <a class="textlink" href="/aviso-de-privacidad/">Aviso de privacidad</a>.</li>
</ul>'''

    def conflict_block(text):
        return f'<div class="conflict"><p>{text}</p></div>'

    def lead_magnet_block(nombre, titulo, desc, nota=""):
        # M24: bloque reutilizable de captación de correo para entregar un recurso
        # (lead magnet). Usa el mismo mecanismo de envío que el formulario
        # (data-veraly-form) con un perfil propio y data-form-kind="lead", de modo
        # que main.js registra lead_magnet_submit. El recurso (PDF) y el destino de
        # los correos quedan pendientes de decisión (D10); el bloque queda visible
        # para conectarlo enseguida. La autorización es específica de esta
        # finalidad (envío del recurso) y la de información de la firma es opcional.
        nota_html = f'<p class="lm-note">{esc(nota)}</p>' if nota else ''
        return f'''<section class="section lead-magnet-sec">
  <div class="container">
    <div class="lead-magnet reveal-up">
      <div class="lm-copy">
        <p class="eyebrow">Guía informativa</p>
        <h2 class="lm-title">{titulo}</h2>
        <p class="lm-desc">{esc(desc)}</p>
        {nota_html}
      </div>
      <form class="form-wrap lm-form" data-veraly-form data-form-kind="lead" data-perfil="lead-{nombre}" data-lead="{nombre}" novalidate>
        <div class="field">
          <label for="lm-{nombre}-email">Correo</label>
          <input type="email" id="lm-{nombre}-email" name="email" required data-validate="email" autocomplete="email" placeholder="nombre@correo.com">
          <p class="field-error">Indique un correo válido.</p>
        </div>
        <div class="check">
          <input type="checkbox" id="lm-{nombre}-auth" name="autorizacion_recurso" required>
          <label for="lm-{nombre}-auth">Autorizo el tratamiento de mis datos para que me envíen este recurso, conforme a la <a href="/aviso-de-privacidad/">política de tratamiento de datos</a> (Ley 1581 de 2012).</label>
        </div>
        <div class="check">
          <input type="checkbox" id="lm-{nombre}-info" name="autorizacion_info">
          <label for="lm-{nombre}-info">Opcional: también deseo recibir información de la firma.</label>
        </div>
        <input type="checkbox" name="botcheck" class="hp-field" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button type="submit" class="btn btn--primary">Recibir el recurso</button>
        <div class="form-status" role="status" aria-live="polite"></div>
      </form>
    </div>
  </div>
</section>'''

    def person_schema(s):
        return {
            "@context": "https://schema.org", "@type": "Person",
            "name": s["nombre"], "jobTitle": "Socio · " + s["practica"],
            "worksFor": {"@type": "LegalService", "name": SITE["name"]},
            "url": B + "/equipo/socios/" + s["slug"] + "/",
            **({"image": f"{B}/assets/img/equipo/{s['slug']}.webp"}
               if _os.path.exists(_os.path.join(g["ROOT"], "assets/img/equipo", s["slug"] + ".webp")) else {}),
        }

    def breadcrumb_schema(items):
        # items: (name, url|None)
        return {
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n,
                 **({"item": B + u} if u else {})}
                for i, (n, u) in enumerate(items)]
        }

    def service_schema(name, description, url, service_type, area="Colombia"):
        # Cada landing de situación es un Service prestado por la LegalService.
        return {
            "@context": "https://schema.org", "@type": "Service",
            "name": name, "description": description,
            "serviceType": service_type, "url": B + url,
            "areaServed": {"@type": "Country", "name": area},
            "provider": {"@type": "LegalService", "name": SITE["name"], "url": B + "/"},
        }

    # =====================================================================
    # HOME
    # =====================================================================
    situ_data = [
        ("Perdí dinero en un esquema de captación", "Vías de recuperación y plazos.",
         "/afectados-por-captacion-masiva/", "afectado", "recuperacion", ic_recup()),
        ("Me investigan o me vincularon", "Defensa en los tres frentes.",
         "/defensa-en-captacion-masiva/", "investigado", "defensa", ic_def()),
        ("Mi empresa recauda de muchas personas", "Revisión de encuadre preventiva.",
         "/cumplimiento-en-recaudo-masivo/", "empresa", "recaudo", ic_recaudo()),
    ]
    situ_cards = ""
    for t, sub, url, tag, ikey, media in situ_data:
        situ_cards += f'''<a class="fcard" href="{url}" data-situacion="{tag}">
  <div class="fmedia"><canvas class="fic-canvas" data-icon="{ikey}" data-max="2600" data-dot="1.05" data-fit="0.92" aria-hidden="true"></canvas>{media}</div>
  <div class="fbody"><h3>{esc(t)}</h3><p>{esc(sub)}</p></div>
</a>'''

    # Tres vías como filas numeradas alternadas (render compartido con /firma)
    vias_rows = g["tres_vias_rows"]()

    prac_cards = ""
    for pr in PRACTICAS:
        slug = pr.get("slug", "")
        href = f'/equipo/{slug}/' if slug else '/equipo/'
        prac_cards += (f'<a class="bigcard bigcard--link" href="{href}"><span class="bc-label">Práctica</span>'
                       f'<h3>{esc(pr["rama"])}</h3><p>{esc(pr["aporte"])}</p>'
                       f'<span class="bc-go" aria-hidden="true"></span></a>')

    conf = [
        ("3", "Vías del caso", "Administrativa, penal y civil, coordinadas sobre el mismo expediente."),
        ("5", "Prácticas del derecho", "Cinco prácticas aportan cinco ramas al mismo caso; se construye en la intersección."),
        ("24 h", "Tiempo de respuesta", "Respondemos toda consulta en un máximo de 24 horas hábiles, tras verificar el conflicto."),
        ("0", "Promesas de resultado", "No prometemos desenlace judicial. Se promete trabajo riguroso y criterio, con los límites dichos de frente."),
    ]
    conf_cards = ""
    for big, label, d in conf:
        conf_cards += (f'<div class="bigcard"><span class="bc-big">{esc(big)}</span>'
                       f'<span class="bc-label">{esc(label)}</span><p>{esc(d)}</p></div>')

    norms = [
        ("Decreto 4334 / 2008", "Intervención"), ("Art. 316 CP", "Captación masiva"),
        ("Art. 316A CP", "No reintegro"), ("Decreto 1068 / 2015", "Umbrales"),
        ("Ley 1902 / 2018", "Libranzas"), ("Sentencia C‑145 / 2009", "Presunciones"),
        ("Supersociedades", "Competencia privativa"), ("Ley 1581 / 2012", "Datos personales"),
    ]
    tiles = "".join(
        f'<div class="tile"><span class="t-k">{esc(k)}</span><span class="t-d">{esc(d)}</span></div>'
        for k, d in norms)

    art_home = ""
    for a in ARTICLES[:3]:
        art_home += f'''<a href="/analisis/{a["slug"]}/">
  <span class="tag">{esc(a["tema"])}</span>
  <span><span class="t">{esc(a["h1"])}</span><span class="d">{esc(a["desc"])}</span></span>
</a>'''

    home_body = f'''
<section class="hero-scene">
  <div class="hero-sticky">
    {hero_media(4)}
    <div class="container hero-inner">
      <p class="hero-eyebrow">Veraly Grupo Jurídico · Bogotá, Colombia</p>
      <div class="hero-grid">
        <div class="hero-left">
          <h1>Defensa en<br>delitos financieros.</h1>
          <p class="hero-kicker">Captación masiva y habitual.</p>
        </div>
        <div class="hero-right">
          <p class="desc">La captación puede abordarse por tres vías: administrativa, civil y penal. La estrategia está en definir cuál activar, cuándo y contra quién, sobre el mismo expediente.</p>
          <div class="cta-row">
            {agendar("Solicitar una consulta")}
            <a class="btn btn--ghost" href="#situaciones">Ver mi situación</a>
          </div>
        </div>
      </div>
    </div>
    <p class="hero-converge" aria-hidden="true">Cinco prácticas. Un mismo expediente.</p>
  </div>
</section>

<section class="section" id="situaciones">
  <div class="container">
    <div class="tc">
      <p class="eyebrow">Encaminar por situación</p>
      <h2 style="max-width:20ch">Tres situaciones distintas, tres rutas distintas</h2>
      <p class="lead" style="margin-top:1rem;max-width:56ch">Un mismo esquema de captación produce problemas jurídicos opuestos según el lugar que se ocupe en él. La ruta empieza por reconocer el suyo.</p>
    </div>
    <div class="feature-cards">{situ_cards}</div>
    <div class="conflict-note">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6l7-3z"/><path d="M9.5 12l1.8 1.8L15 10"/></svg>
      <p>La firma <strong>no representa simultáneamente</strong> a afectados y a vinculados dentro de un mismo proceso de intervención. Cada consulta pasa por una verificación previa de conflicto antes de aceptarse.</p>
    </div>
  </div>
</section>

<section class="section section-light">
  <div class="container">
    <p class="eyebrow">Las tres vías</p>
    <h2 style="max-width:22ch">Tres responsabilidades que corren al mismo tiempo</h2>
    <div style="margin-top:1.4rem">{vias_rows}</div>
  </div>
</section>

<section class="section stack-sec">
  <div class="stack-bg" aria-hidden="true"></div>
  <div class="container stack">
    <div class="stack-head">
      <p class="eyebrow">El equipo</p>
      <h2>Cinco prácticas, un mismo caso</h2>
      <p class="lead" style="margin-top:1rem">La convergencia no es un eslogan; es la composición misma de la firma. Cinco prácticas aportan cinco ramas del derecho al mismo expediente.</p>
      <div class="cta-row" style="margin-top:1.8rem"><a class="btn btn--ghost" href="/equipo/">Por qué cinco prácticas</a></div>
    </div>
    <div class="stack-cards">{prac_cards}</div>
  </div>
</section>

{stepper()}

{marco()}

<section class="section clarity-sec">
  <div class="container">
    <div class="clarity-card clarity-card--split reveal-up">
      <div class="clarity-inner">
        <div class="clarity-main">
          <p class="eyebrow">Cómo empezamos</p>
          <h2 class="clarity-h">El primer paso es <span class="pr-accent">tener claridad.</span></h2>
          <p class="clarity-sub">Antes de decidir qué hacer hay que ver el caso completo: qué pasó, quién responde y qué vías siguen abiertas. Esa lectura, con las cinco prácticas sobre el mismo expediente, es lo primero que ponemos de su lado.</p>
          <div class="cta-row">{agendar("Solicitar una consulta")}<a class="btn btn--ghost" href="/firma/">Cómo trabaja la firma</a></div>
        </div>
        <nav class="clarity-aside" aria-label="Por dónde empezar">
          <p class="clarity-aside-k">Según su situación</p>
          <ul class="clarity-nav">
            <li><a href="/afectados-por-captacion-masiva/"><span>Perdí dinero en un esquema</span><i aria-hidden="true">→</i></a></li>
            <li><a href="/defensa-en-captacion-masiva/"><span>Me vinculan a una investigación</span><i aria-hidden="true">→</i></a></li>
            <li><a href="/cumplimiento-en-recaudo-masivo/"><span>Mi empresa recauda de muchos</span><i aria-hidden="true">→</i></a></li>
          </ul>
          <p class="clarity-aside-k">Explorar</p>
          <ul class="clarity-nav clarity-nav--sec">
            <li><a href="/equipo/"><span>Las cinco prácticas</span><i aria-hidden="true">→</i></a></li>
            <li><a href="/analisis/"><span>Análisis</span><i aria-hidden="true">→</i></a></li>
          </ul>
        </nav>
      </div>
    </div>
  </div>
</section>
'''

    home_schema = [
        {
            "@context": "https://schema.org", "@type": "LegalService",
            "name": SITE["name"],
            "legalName": SITE["legal_name"],
            "taxID": SITE["nit"],
            "description": "Firma boutique colombiana especializada en captación masiva y habitual: defensa administrativa, penal y civil, y representación de personas afectadas.",
            "url": B + "/",
            "areaServed": {"@type": "Country", "name": "Colombia"},
            "knowsAbout": ["Captación masiva y habitual", "Fraude financiero",
                           "Decreto 4334 de 2008", "Artículo 316 del Código Penal",
                           "Superintendencia de Sociedades"],
            "logo": B + "/assets/icons/icon-512.png",
            "image": B + "/assets/og/og-cover.jpg",
            "email": SITE["email"],
            "telephone": SITE["phone_display"],
            "address": {"@type": "PostalAddress", "addressCountry": "CO",
                        "streetAddress": SITE["address"]},
            **({"sameAs": [u for u in (SITE.get("instagram"), SITE.get("linkedin")) if u]}
               if any((SITE.get("instagram"), SITE.get("linkedin"))) else {}),
        },
        {
            "@context": "https://schema.org", "@type": "WebSite",
            "name": SITE["name"], "url": B + "/",
            "inLanguage": "es-CO",
            "publisher": {"@type": "LegalService", "name": SITE["name"], "url": B + "/"},
        },
    ]
    add("/", {
        "title": "Veraly Grupo Jurídico · Defensa en delitos financieros",
        "description": "Firma boutique colombiana de defensa en captación masiva y delitos financieros. Cinco prácticas sobre un mismo caso: administrativa, civil y penal.",
        "active": "", "schema": home_schema,
    }, home_body)

    # las demás páginas se agregan en módulos separados para mantener legible el archivo
    import build_pages_2, build_pages_3
    ctx = dict(g)
    ctx.update({"section": section, "crumbs": crumbs, "faq_block": faq_block,
                "faq_schema": faq_schema, "contact_form": contact_form,
                "trust_list": trust_list, "conflict_block": conflict_block,
                "lead_magnet_block": lead_magnet_block,
                "person_schema": person_schema, "breadcrumb_schema": breadcrumb_schema,
                "service_schema": service_schema, "faq_block": faq_block,
                "re_text": re_text, "B": B})
    build_pages_2.build(ctx)
    build_pages_3.build(ctx)
