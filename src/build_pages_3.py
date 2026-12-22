# -*- coding: utf-8 -*-
"""Capa 2 (intención + editorial) y páginas legales."""

def build(g):
    add = g["add"]; esc = g["esc"]; SITE = g["SITE"]; ARTICLES = g["ARTICLES"]
    socio_by_slug = g["socio_by_slug"]; TEMAS = g["TEMAS"]
    section = g["section"]; crumbs = g["crumbs"]; faq_block = g["faq_block"]
    faq_schema = g["faq_schema"]; contact_form = g["contact_form"]; trust_list = g["trust_list"]
    lead_magnet_block = g["lead_magnet_block"]
    breadcrumb_schema = g["breadcrumb_schema"]; B = g["B"]; agendar = g["agendar_btn"]
    service_schema = g["service_schema"]; faq_block = g["faq_block"]

    def acc(items):
        # items: (fase_id, titulo, cuerpo_html)
        rows = "".join(
            f'<details data-fase="{fid}"><summary>{esc(t)}</summary><div class="acc-body">{body}</div></details>'
            for fid, t, body in items)
        return f'<div class="accordion">{rows}</div>'

    def cierre_banner(h_html, lead, cta_html, links_html="", eyebrow="El primer paso"):
        # Cierre de las páginas de situaciones: el contenido de "una primera
        # conversación" montado sobre la estética de la card de claridad
        # (verde oscuro + luz que sigue al cursor).
        return f'''<section class="section clarity-sec cierre-sec">
  <div class="container">
    <div class="clarity-card reveal-up">
      <div class="clarity-inner">
        <p class="eyebrow">{esc(eyebrow)}</p>
        <h2 class="clarity-h">{h_html}</h2>
        <p class="clarity-sub">{esc(lead)}</p>
        <div class="cta-row">{cta_html}</div>
        <div class="cierre-trust">{trust_list()}</div>
        {links_html}
      </div>
    </div>
  </div>
</section>'''

    def solicitud_section(perfil):
        # M23: el mismo formulario de contacto al final de cada página de
        # intención, con data-perfil propio para saber de dónde viene la consulta.
        return f'''<section class="section solicitud-sec" id="solicitar">
  <div class="container solicitud-wrap">
    <div class="solicitud-head">
      <p class="eyebrow">Escríbanos</p>
      <h2 class="pr-big">Cuéntenos su situación en <span class="pr-accent">una línea.</span></h2>
      <p class="lead">Déjenos su nombre y una vía de contacto. Respondemos dentro de 24 horas hábiles, tras verificar el conflicto de interés.</p>
    </div>
    {contact_form(perfil, "Enviar mensaje")}
  </div>
</section>'''

    # --- componentes reutilizables para las páginas de soluciones ---
    globe = g["globe_svg"]; wave = g["wave_svg"]; hero_media = g["hero_media"]

    def faq_sticky(items, title='Las preguntas que <span class="pr-accent">más nos hacen.</span>',
                   eyebrow="Preguntas frecuentes"):
        rows = "".join(
            f'<details class="qa"><summary><span class="qa-n">{i:02d}</span>'
            f'<span class="qa-q">{esc(q)}</span>'
            f'<span class="qa-ic" aria-hidden="true"></span></summary>'
            f'<div class="qa-a">{a}</div></details>'
            for i, (q, a) in enumerate(items, 1))
        return ('<section class="section faq-sticky-sec"><div class="container faq-sticky-grid">'
                '<div class="faq-sticky-l">'
                f'<p class="faq-pill">{esc(eyebrow)}</p>'
                f'<h2 class="faq-sticky-title">{title}</h2></div>'
                f'<div class="faq-sticky-r qa-list">{rows}</div></div></section>')

    def sol_two(eyebrow_label, title_html, body_html, band=False, parallax=True):
        cls = "section band" if band else "section"
        ppx = " pr-parallax" if parallax else ""
        return (f'<section class="{cls}"><div class="container pr-two">'
                f'<div class="pr-two-l"><p class="eyebrow-num">{esc(eyebrow_label)}</p>'
                f'<h2 class="pr-big{ppx}">{title_html}</h2></div>'
                f'<div class="pr-two-r">{body_html}</div></div></section>')

    def sol_timeline(rows):
        tl_video_media = g["tl_video_media"]
        r = "".join(
            f'<div class="pr-tl-row"><span class="pr-tl-label">{esc(lbl)}</span>'
            f'<div class="pr-tl-body"><p class="pr-tl-desc">{esc(d)}</p></div>'
            f'{tl_video_media()}</div>'
            for i, (lbl, d) in enumerate(rows))
        return f'<div class="pr-timeline">{r}</div>'

    def via_card(tag, title, desc, recup, scope):
        segs = "".join(f'<i class="{"on" if k < scope else ""}"></i>' for k in range(3))
        return (f'<div class="via-card reveal-up"><span class="via-tag">{esc(tag)}</span>'
                f'<h3>{esc(title)}</h3><p>{esc(desc)}</p>'
                f'<div class="via-recup"><span class="k">Qué recupera</span>'
                f'<span class="v">{esc(recup)}</span>'
                f'<div class="via-scope" aria-hidden="true">{segs}</div></div></div>')

    def plz_step(idx, num, unit, label, detail):
        return (f'<div class="plz-step"><span class="plz-ord">{idx:02d}</span>'
                f'<span class="plz-num"><span data-count="{num}">{num}</span>'
                f'<span class="u">{esc(unit)}</span></span>'
                f'<p class="plz-label">{esc(label)}</p><p class="plz-detail">{esc(detail)}</p></div>')

    def phase_tabs(items):
        # items: (etiqueta corta, título, cuerpo_html)
        tabs = "".join(
            f'<button type="button" class="ph-tab{" is-active" if i == 0 else ""}" data-ph="{i}">'
            f'<span class="ph-n">{i+1:02d}</span><span class="ph-l">{esc(lbl)}</span>'
            f'<span class="ph-go" aria-hidden="true"></span></button>'
            for i, (lbl, title, body) in enumerate(items))
        panels = "".join(
            f'<div class="ph-panel{" is-active" if i == 0 else ""}" data-ph="{i}">'
            f'<h3 class="ph-title">{esc(title)}</h3>{body}</div>'
            for i, (lbl, title, body) in enumerate(items))
        return f'<div class="phase-tabs"><div class="ph-nav">{tabs}</div><div class="ph-panels">{panels}</div></div>'

    def journey(items):
        # items: (etiqueta corta, título, cuerpo_html) -> recorrido vertical
        # con una sola fase abierta a la vez: al bajar, las de arriba se cierran.
        phases = "".join(
            f'<div class="jn-phase" data-i="{i}">'
            f'<div class="jn-node"><span class="jn-n">{i+1:02d}</span></div>'
            f'<div class="jn-body">'
            f'<button type="button" class="jn-toggle" aria-expanded="false">'
            f'<span class="jn-tag">{esc(tag)}</span>'
            f'<span class="jn-h">{esc(title)}</span>'
            f'<span class="jn-chev" aria-hidden="true"></span></button>'
            f'<div class="jn-actions"><div class="jn-actions-in">{body}</div></div></div></div>'
            for i, (tag, title, body) in enumerate(items))
        return (f'<div class="journey"><div class="jn-spine" aria-hidden="true">'
                f'<i class="jn-fill"></i></div>{phases}</div>')

    # =====================================================================
    # /afectados-por-captacion-masiva  (Perfil A)
    # =====================================================================
    afectados_faq = [
        ("¿Cuánto tiempo tengo para reclamar?",
         "<p>Dentro de la intervención administrativa, diez días comunes contados desde el aviso que el interventor publica en los dos días siguientes a la toma de posesión. Fuera de ese trámite, los términos dependen de la vía: la penal y la civil tienen sus propios plazos de prescripción.</p>"),
        ("¿Cómo denunciar una captación ilegal de dinero?",
         "<p>Por dos frentes, que pueden coexistir: ante la Superintendencia de Sociedades, para que evalúe la intervención administrativa por hechos objetivos o notorios, y ante la Fiscalía, por la vía penal del artículo 316. Conviene organizar antes lo que sustenta la entrega (transferencias, comunicaciones, registros del esquema) para que la denuncia tenga respaldo probatorio.</p>"),
        ("¿Puedo recuperar los intereses que me prometieron?",
         "<p>Por la vía administrativa, no: la devolución tiene techo en el capital entregado. Los rendimientos y perjuicios solo se persiguen por la vía civil o por la penal, en el incidente de reparación integral. Ojo con el plazo: en firme la sentencia condenatoria, el juez convoca a audiencia dentro de los ocho días siguientes a la solicitud, y esa solicitud caduca a los treinta días contados desde la ejecutoria.</p>"),
        ("¿Y si entregué el dinero en efectivo y no tengo comprobante?",
         "<p>Dificulta la reclamación pero no la cierra automáticamente. La trazabilidad se puede reconstruir con otros elementos: transferencias parciales, comunicaciones, registros del propio esquema o declaraciones de terceros. Es trabajo probatorio, y conviene empezarlo antes de que corra el término.</p>"),
        ("¿Qué diferencia hay entre estafa y captación masiva?",
         "<p>Son tipos penales distintos. La captación masiva, además, activa un procedimiento administrativo especial ante la Superintendencia de Sociedades con un mecanismo de devolución propio que la estafa no tiene. La calificación correcta cambia la estrategia completa.</p>"),
        ("¿Qué es un plan de desmonte y me conviene votarlo?",
         "<p>Es una propuesta de devolución voluntaria y ordenada conforme a un cronograma, prevista en el artículo 7 del Decreto 4334 de 2008. Según el Decreto 1074 de 2015 requiere aval de la Superintendencia y respaldo del 75 % de los afectados. Conviene o no según lo que ofrezca frente a lo que la prorrata alcanzaría, y según los plazos: hay planes que protegen la igualdad entre afectados y otros que la sacrifican.</p>"),
        ("¿Qué pasa si el dinero ya no existe?",
         "<p>Es la pregunta correcta y no siempre tiene respuesta inmediata. Cuando la masa no alcanza, la vía civil persigue el patrimonio personal de administradores y vinculados solventes, y las acciones de simulación y pauliana permiten reintegrar bienes distraídos antes de la intervención. Si hay algo que perseguir, se persigue; si no lo hay, se dice.</p>"),
        ("¿Cuánto cuesta consultar?",
         "<p>La primera conversación sirve para determinar si hay caso y qué vías están abiertas. Las condiciones del encargo se definen después y por escrito.</p>"),
    ]
    afectados_acc = journey([
        ("Antes de la intervención", "Antes de que se abra la intervención",
         "<ul><li>Denuncia administrativa y solicitud de intervención por hechos objetivos o notorios.</li>"
         "<li>Organización probatoria individual o del grupo: reconstrucción de entregas, trazabilidad y armado del expediente reclamable.</li>"
         "<li>Denuncia penal estructurada y acreditación como víctima.</li>"
         "<li>Solicitud de medidas cautelares penales sobre bienes, para evitar el vaciamiento patrimonial antes de la sentencia.</li>"
         "<li>Aseguramiento civil temprano frente a codeudores, avalistas y garantes no intervenidos, que no quedan cubiertos por la suspensión de ejecuciones.</li></ul>"),
        ("Durante la intervención", "Durante la intervención",
         "<ul><li>Reclamación de devolución dentro del término, con la formalidad que exige el trámite.</li>"
         "<li>Impugnación del reconocimiento cuando se rechaza o se acepta por menor valor.</li>"
         "<li>Exclusión de bienes propios aprehendidos por error en el inventario.</li>"
         "<li>Gestión de títulos valores y libranzas para acreditar tenencia legítima y prelación sobre los flujos.</li>"
         "<li>Evaluación y voto de planes de desmonte, previstos en el artículo 7 del Decreto 4334 de 2008, que según el Decreto 1074 de 2015 requieren el respaldo del 75 % de los afectados.</li>"
         "<li>Vigilancia activa de la intervención: prorrateos incompletos, recursos nuevos sin distribuir, gestión opaca del interventor.</li></ul>"),
        ("Después del fallo", "Después del fallo",
         "<ul><li>Representación de víctimas en el proceso penal, incluidas las salidas negociadas.</li>"
         "<li>Incidente de reparación integral: daño emergente, lucro cesante y perjuicio moral.</li>"
         "<li>Responsabilidad civil contra administradores, revisores fiscales, contadores y vinculados solventes.</li>"
         "<li>Reconstrucción de la prenda general por simulación, acción pauliana y revocatoria concursal.</li></ul>"),
    ])
    wa_a = (f'<a class="btn btn--ghost" href="https://wa.me/{SITE["whatsapp"]}" target="_blank" rel="noopener" data-whatsapp data-pos="afectados">WhatsApp</a>' if SITE["whatsapp"] else "")
    af_hero = (
        '<section class="sol-hero">' + hero_media(3) + '<div class="container sol-hero-grid">'
        '<div class="sol-hero-main">'
        '<p class="eyebrow">Para el afectado</p>'
        '<h1 class="sol-h1">Recuperar lo que entregó <span class="pr-accent">tiene vías, y un plazo que corre.</span></h1>'
        '<p class="sol-lede">Perder dinero en una pirámide o en un esquema de rendimientos no autorizado abre tres vías de recuperación, todas con plazos que empiezan a correr desde la toma de posesión.</p>'
        '<div class="cta-row">' + agendar("Solicitar una consulta") + wa_a + '</div>'
        '</div>'
        '<aside class="sol-hero-aside"><div class="sol-facts">'
        '<div class="sol-fact"><b>3</b><span>vías de recuperación: administrativa, penal y civil</span></div>'
        '<div class="sol-fact"><b>10<span class="u">días</span></b><span>para reclamar dentro de la intervención</span></div>'
        '<div class="sol-fact"><b>316<span class="u">CP</span></b><span>captación masiva y habitual, y no reintegro</span></div>'
        '</div></aside>'
        '</div></section>')
    af_stmt = (
        '<section class="section sol-stmt-sec"><div class="container sol-stmt-grid">'
        '<div><p class="eyebrow-num">El fenómeno</p>'
        '<h2 class="sol-stmt pr-parallax">Probablemente no fue una estafa. <span class="pr-accent">Fue captación masiva.</span></h2></div>'
        '<div class="sol-stmt-body">'
        '<p>La diferencia no es semántica. La estafa y la captación masiva son delitos distintos, con procesos distintos y con vías de recuperación distintas, y aun así se usan como sinónimos, incluso en la prensa.</p>'
        '<p>Hay <strong>captación masiva y habitual no autorizada</strong> cuando se reciben dineros del público sin autorización estatal, entregando a cambio bienes, servicios o rendimientos sin explicación financiera razonable: más de veinte personas o más de cincuenta obligaciones, siempre que lo recibido supere el 50 % del patrimonio líquido o provenga de ofertas a personas innominadas (art. 2.18.2.1 del Decreto 1068 de 2015).</p>'
        '<p>Que su caso encuadre en esta figura lo cambia todo: activa un procedimiento administrativo especial ante la Superintendencia de Sociedades que no existe en la estafa común, y con él un mecanismo de devolución al que usted puede acceder.</p>'
        '</div></div></section>')
    _via_data = [
        ("Vía administrativa", "La reclamación dentro de la intervención",
         "Cuando la Superintendencia ordena la toma de posesión para devolver, se abre un trámite de reclamación reglado: primero entre los reclamantes reconocidos, con tope en lo entregado, y el saldo a prorrata. Es la vía más rápida.",
         "El capital entregado"),
        ("Vía civil", "La responsabilidad de los solventes",
         "Cuando la masa no cubre el faltante, persigue el patrimonio de administradores, revisores, contadores y vinculados solventes; y reconstruye la prenda general.",
         "El patrimonio de los responsables"),
        ("Vía penal", "El incidente de reparación integral",
         "En firme la sentencia condenatoria, se reclaman daño emergente, lucro cesante y perjuicios morales; el juez convoca a audiencia dentro de los ocho días siguientes. Es la de mayor alcance y la de plazo más breve: la solicitud caduca a los treinta días desde la ejecutoria."),
    ]
    _via_recup = ["El capital entregado", "El patrimonio de los responsables", "Capital, rendimientos y perjuicios"]
    _via_slides = "".join(
        f'<div class="via-slide{" active" if i == 0 else ""}" data-i="{i}">'
        f'<p class="step-chip"><span class="step-n">{i+1:02d}</span><span class="step-l">{esc(v[0])}</span></p>'
        f'<h3 class="via-h">{esc(v[1])}</h3>'
        f'<p class="via-d">{esc(v[2])}</p>'
        f'</div>'
        for i, v in enumerate(_via_data))
    # Diagrama de alcance: cada barra queda rotulada con la vía y lo que
    # recupera, y se resalta la que corresponde a la diapositiva activa.
    _via_short = ["Administrativa", "Civil", "Penal"]
    _via_bar_v = ["El capital", "El patrimonio", "+ Rendimientos y perjuicios"]
    _via_bars = "".join(
        f'<div class="via-bar" data-i="{i}"><span class="via-bar-col"><i></i></span>'
        f'<span class="via-bar-l">{esc(_via_short[i])}</span>'
        f'<span class="via-bar-v">{esc(_via_bar_v[i])}</span></div>'
        for i in range(3))
    # Intro replicando el reveal por palabras: van saliendo las cards con el
    # nombre de cada vía a medida que se hace scroll (escena fijada, dark).
    def _wrev(s):
        return " ".join("<br>" if w == "||" else f'<span class="w">{esc(w)}</span>'
                        for w in s.split(" "))
    _vr_phrases = [
        "Recuperar no es un solo trámite. || Son tres caminos que corren a la vez.",
        "Cada vía persigue algo diferente || y avanza por su cuenta.",
        "No hay que elegir una. || Hay que ordenarlas.",
    ]
    _vr_phr = "".join(
        f'<p class="reveal-phrase{" active" if i == 0 else ""}" data-i="{i}">{_wrev(s)}</p>'
        for i, s in enumerate(_vr_phrases))
    _vr_cards_data = [
        ("Vía administrativa", "Devolución a prorrata", "La más rápida"),
        ("Vía civil", "Patrimonio de los responsables", "La más amplia en deudores"),
        ("Vía penal", "Reparación integral", "La de mayor alcance"),
    ]
    _vr_cards = "".join(
        f'<div class="rc rc--via"><span class="t-d">{esc(tag)}</span>'
        f'<span class="t-k">{esc(name)}</span>'
        f'<span class="rc-note">{esc(note)}</span></div>'
        for name, tag, note in _vr_cards_data)
    af_vias_reveal = (
        '<section class="reveal force-dark" id="vias-intro"><div class="reveal-track" data-litspan="0.5" data-cardstart="0.7"><div class="reveal-sticky">'
        '<p class="eyebrow reveal-eyebrow">Las tres vías</p>'
        f'<div class="reveal-phrases">{_vr_phr}</div>'
        f'<div class="reveal-cards" aria-hidden="true">{_vr_cards}</div>'
        '</div></div></section>')
    af_vias_grid = (
        '<section class="via-sticky-sec"><div class="via-track"><div class="via-sticky">'
        '<div class="container via-frame">'
        '<div class="via-head">'
        '<p class="eyebrow-num">El alcance de cada vía</p>'
        '</div>'
        '<div class="via-stage">'
        f'<div class="via-slides">{_via_slides}</div>'
        '<div class="via-scopewrap" aria-hidden="true">'
        f'<div class="via-bars">{_via_bars}</div>'
        '</div>'
        '</div></div></div></div>'
        '<div class="container"><p class="lead via-foot" style="max-width:66ch">La devolución administrativa tiene <strong>techo en el capital</strong>: los intereses y los perjuicios solo se recuperan por la vía civil o la penal. Las tres están disponibles y pueden complementarse: no hay que activarlas todas a la vez, sino ordenarlas.</p></div>'
        '</section>')
    af_plazos = (
        '<section class="plz-sec plz-pin"><div class="plz-pin-track">'
        '<div class="plz-pin-sticky"><div class="container">'
        '<p class="eyebrow-num">El calendario</p>'
        '<div class="plz-head"><h2 class="plz-title">Los términos corren, <span class="pr-accent">y son cortos.</span></h2></div>'
        '<p class="plz-sub">Se cuentan en días comunes, pero cada hito tiene su propio punto de partida: el aviso corre desde la toma de posesión y la reclamación del afectado, desde la publicación de ese aviso.</p>'
        '<div class="plz-track">'
        + plz_step(1, "2", "días", "El aviso", "El interventor publica el aviso dentro de los dos días siguientes a la toma de posesión.")
        + plz_step(2, "10", "días", "La reclamación", "Desde la publicación del aviso, el afectado dispone de diez días para presentar su reclamación, con presentación personal y original del comprobante.")
        + plz_step(3, "20", "días", "La decisión", "Vencido ese plazo, la providencia que acepta o rechaza se profiere dentro de los veinte días siguientes.")
        + plz_step(4, "3", "días", "El recurso", "Contra ella procede reposición dentro de los tres días siguientes a su notificación.")
        + '</div>'
        '<p class="plz-note">La causa más frecuente de rechazo no es la falta de derecho, sino <strong>la forma</strong>: comprobantes informales, copias sin original, entregas en efectivo sin rastro o la simple pérdida del término.</p>'
        '</div></div></div></section>')
    af_grupo = sol_two(
        "Casos colectivos",
        'Cuando el grupo <span class="pr-accent">ya existe.</span>',
        "<p>Trabajar el caso de forma colectiva tiene ventajas concretas: la prueba se vuelve más sólida, un plan de desmonte se sostiene con peso real y el seguimiento de la intervención no depende de una sola persona. Si forma parte de un grupo, la primera conversación conviene tenerla con quien lo represente.</p>"
        '<p style="margin-top:1.2rem"><a class="arrowlink" href="/contacto/">Escribir en nombre de un grupo</a></p>',
        band=True, parallax=False)
    af_faq = faq_sticky(afectados_faq, title='Preguntas del <span class="pr-accent">afectado.</span>')
    afectados_body = f'''
{af_hero}

{af_stmt}

{af_vias_reveal}

{af_vias_grid}

{af_plazos}

<section class="section jn-sec jn-pin">
  <div class="container jn-intro">
    <p class="eyebrow-num">El acompañamiento</p>
    <h2 class="pr-big">El trabajo, <span class="pr-accent">por momento del proceso.</span></h2>
  </div>
  <div class="jn-pin-track"><div class="jn-pin-sticky"><div class="container">
    {afectados_acc}
  </div></div></div>
</section>

{af_grupo}

{lead_magnet_block(
    "guia-afectados",
    "Qué reunir y qué pasos existen si entregó dinero a una captadora",
    "Una guía breve e informativa con lo que conviene reunir y las vías que existen. Déjenos su correo y se la enviamos cuando esté disponible.",
    "Guía en preparación; la revisa la firma antes de enviarse.")}

{af_faq}

{solicitud_section("afectado")}

{cierre_banner(
    'Una primera <span class="pr-accent">conversación.</span>',
    "No necesita traer documentos ni haber decidido nada. Sirve para saber si hay caso, qué vías siguen abiertas y qué plazos corren.",
    agendar("Solicitar una consulta") + wa_a,
    '<p class="cierre-links"><a class="arrowlink" href="/firma/">Cómo trabaja la firma</a>'
    '<a class="arrowlink" href="/equipo/">Ver al equipo</a></p>')}
'''
    add("/afectados-por-captacion-masiva/", {
        "title": "Afectados por captación masiva: vías y plazos",
        "description": "Vías administrativa, penal y civil para reclamar tras una captación no autorizada, con los términos que corren desde la toma de posesión.",
        "active": "afectado", "og_type": "article", "body_class": "theme-light flush-footer",
        "schema": [
            service_schema(
                "Recuperación para afectados por captación masiva",
                "Acompañamiento a afectados para reclamar por las vías administrativa, penal y civil tras una captación no autorizada.",
                "/afectados-por-captacion-masiva/", "Recuperación de recursos"),
            faq_schema(afectados_faq),
            breadcrumb_schema([("Inicio", "/"),
                ("Perdí dinero en un esquema", "/afectados-por-captacion-masiva/")]),
        ],
    }, afectados_body)

    # =====================================================================
    # /defensa-en-captacion-masiva  (Perfil B) — barra móvil fija
    # =====================================================================
    defensa_faq = [
        ("¿Me pueden vincular solo por haber sido revisor fiscal o contador?",
         "<p>El perímetro del artículo 5 alcanza esas posiciones, pero la vinculación exige demostrar la participación en la operación: la única presunción del decreto es la del numeral 15 del artículo 9, que recae sobre la propiedad y el origen de los recursos aprehendidos y que, conforme a la Sentencia C-145 de 2009, es una presunción legal y por tanto desvirtuable.</p>"),
        ("¿Qué diferencia hay entre el artículo 316 y el 316A?",
         "<p>El 316 tipifica la captación masiva y habitual, con prisión de 120 a 240 meses tras la Ley 1357 de 2009. El 316A es un tipo autónomo que sanciona el no reintegro, con pena de 96 a 180 meses. Son imputaciones distintas y admiten defensas distintas.</p>"),
        ("¿Se puede recurrir la decisión de toma de posesión?",
         "<p>El procedimiento del Decreto 4334 es de única instancia y sus decisiones tienen efectos de cosa juzgada frente a todos. Eso no significa que no haya control: existen recursos dentro del trámite, control judicial de las sanciones y, frente a vías de hecho, la acción de tutela.</p>"),
        ("¿La devolución voluntaria reduce la exposición penal?",
         "<p>La reparación y el reintegro tienen efecto en la justicia penal negociada. Cuánto, depende del momento procesal y de la estructura del acuerdo. Es una decisión que no debería tomarse mirando solo el frente penal.</p>"),
        ("¿Pueden alcanzar bienes de mi cónyuge o de mis sociedades?",
         "<p>Es habitual que se intenten, por la vía de la simulación y de la acción pauliana. La defensa se construye acreditando origen lícito y separación real de patrimonios, y es un trabajo probatorio que conviene empezar antes de que la demanda llegue.</p>"),
    ]
    def_phase_items = [
        ("Fase previa", "Fase administrativa previa, antes de la declaratoria",
         "<p>Requerimientos, visitas y actuaciones de las Superintendencias que anteceden a la declaratoria de captación. Aquí se sustenta técnicamente el modelo de negocio y se acredita la explicación financiera razonable. Es la fase en la que todavía se puede evitar la declaratoria y la suspensión.</p>"
         "<ul><li>Defensa en la actuación administrativa previa y sustentación técnica del modelo.</li>"
         "<li>Recursos contra la orden de suspensión y las multas, y control judicial de la sanción.</li>"
         "<li>Plan de desmonte voluntario preintervención, cuando la toma de posesión es inminente.</li></ul>"),
        ("Intervención", "Fase de intervención, tras la toma de posesión",
         "<p>La toma de posesión trae nombramiento de agente interventor, remoción de administradores, congelación de activos, exigibilidad inmediata de créditos, suspensión de ejecutivos en curso y prohibición de iniciar nuevos.</p>"
         "<ul><li>Solicitud de exclusión y desintervención.</li>"
         "<li>Contradicción de las presunciones sobre recursos y sobre participación.</li>"
         "<li>Auditoría de trazabilidad y origen lícito de activos, con separación de patrimonios legítimos.</li>"
         "<li>Objeción al inventario valorado y controversia de avalúos.</li>"
         "<li>Suspensión de ejecuciones y cobros coactivos paralelos.</li>"
         "<li>Defensa frente a revocatorias e ineficacias promovidas por el interventor.</li>"
         "<li>Representación en audiencias y recursos de reposición, aclaración y adición.</li>"
         "<li>Acciones constitucionales frente a vías de hecho, en un trámite de única instancia.</li></ul>"),
        ("Fase penal", "Fase penal",
         "<ul><li>Defensa en indagación e investigación: interrogatorios, allanamientos, capturas y actos urgentes.</li>"
         "<li>Audiencias preliminares: imputación, medida de aseguramiento y cautelares reales sobre bienes.</li>"
         "<li>Defensa técnica en juicio oral frente a acusaciones por captación, no reintegro, estafa o lavado.</li>"
         "<li>Ejecución penal: subrogados, prisión domiciliaria, libertad condicional y redenciones.</li></ul>"),
        ("Fase civil", "Fase civil y patrimonial",
         "<ul><li>Defensa frente a demandas de afectados por el faltante.</li>"
         "<li>Responsabilidad de administradores, simulaciones y acciones paulianas contra el patrimonio del cónyuge, la familia o sociedades relacionadas.</li>"
         "<li>Conciliación y acuerdos de pago con afectados.</li></ul>"),
    ]
    wa_b = (f'<a class="btn btn--ghost" href="https://wa.me/{SITE["whatsapp"]}" target="_blank" rel="noopener" data-whatsapp data-pos="defensa">WhatsApp</a>' if SITE["whatsapp"] else "")
    def_hero = (
        '<section class="sol-hero">' + hero_media(4) + '<div class="container sol-hero-grid">'
        '<div class="sol-hero-main">'
        '<p class="eyebrow">Para el investigado o vinculado</p>'
        '<h1 class="sol-h1">La defensa se libra en <span class="pr-accent">tres frentes a la vez.</span></h1>'
        '<p class="sol-lede">Actuación administrativa ante la Superintendencia de Sociedades, defensa penal por los artículos 316 y 316A, y defensa patrimonial civil. El momento procesal define lo que todavía es posible.</p>'
        '<div class="cta-row">' + agendar("Solicitar una consulta") + wa_b + '</div>'
        '</div>'
        '<aside class="sol-hero-aside"><div class="sol-facts">'
        '<div class="sol-fact"><b>3</b><span>frentes en paralelo: administrativo, penal y civil</span></div>'
        '<div class="sol-fact"><b>316<span class="u">·316A</span></b><span>captación masiva y no reintegro</span></div>'
        '<div class="sol-fact"><b>Art.<span class="u">5</span></b><span>el perímetro que alcanza a los vinculados</span></div>'
        '</div></aside>'
        '</div></section>')
    # Iconos en el lenguaje gráfico de la marca: construidos con nodos (puntos)
    # y líneas finas que convergen, como el isotipo. viewBox 32, trazo 1.5,
    # remates redondos; los nodos rellenos recogen el punto central del logo.
    def _pic(inner):
        return ('<svg class="perim-ic-svg" viewBox="0 0 32 32" fill="none" '
                'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
                'stroke-linejoin="round" aria-hidden="true">' + inner + '</svg>')
    def _node(cx, cy, r=2):
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="currentColor" stroke="none"/>'
    _perim = [
        # El captador: epicentro — nodo central con líneas que irradian (origen).
        ("El captador", "El origen del esquema", True,
         _pic(_node(16, 16, 2.6) +
              '<path d="M16 6v4M16 22v4M6 16h4M22 16h4M9 9l2.8 2.8M20.2 20.2l2.8 2.8'
              'M23 9l-2.8 2.8M11.8 20.2l-2.8 2.8"/>')),
        # Administradores: nodo superior que gobierna dos nodos (jerarquía).
        ("Administradores", "Representantes legales y miembros de junta", False,
         _pic(_node(16, 7) + _node(9, 24) + _node(23, 24) +
              '<path d="M16 9v4M9 22v-3h14v3M16 13v6"/>')),
        # Socios: dos nodos unidos por una línea (participación compartida).
        ("Socios", "Por su participación en la operación", False,
         _pic(_node(10, 11, 2.4) + _node(22, 21, 2.4) +
              '<path d="M11.7 12.7l8.6 7.6"/><path d="M10 15.5v2M22 14.5v2"/>')),
        # Revisores fiscales: nodo examinado por una lente (revisión).
        ("Revisores fiscales", "Por el ejercicio del cargo durante la captación", False,
         _pic('<circle cx="14" cy="14" r="7"/>' + _node(14, 14, 2) +
              '<path d="M19 19l5.5 5.5"/>')),
        # Contadores: columna de nodos sobre una línea (el registro, las cuentas).
        ("Contadores", "Por el ejercicio del cargo durante la captación", False,
         _pic(_node(10, 10, 1.7) + _node(10, 16, 1.7) + _node(10, 22, 1.7) +
              '<path d="M14 10h8M14 16h8M14 22h5"/>')),
        # Proveedores de buena fe: nodo FUERA de un perímetro (quedan excluidos).
        ("Proveedores de buena fe", "Que contrataron con la intervenida", False,
         _pic('<circle cx="13" cy="16" r="8.5" stroke-dasharray="2.6 3"/>' + _node(27, 16, 2.2))),
    ]
    _perim_cards = "".join(
        '<div class="perim-card reveal-up' + (' is-core' if core else '') + '">'
        '<span class="perim-ic" aria-hidden="true">' + ic + '</span>'
        '<span class="perim-role">' + esc(r) + '</span>'
        '<span class="perim-note">' + esc(n) + '</span></div>'
        for r, n, core, ic in _perim)
    def_perim = (
        '<section class="section"><div class="container">'
        '<p class="eyebrow-num">El perímetro</p>'
        '<h2 class="pr-big">La vinculación no se limita <span class="pr-accent">al captador.</span></h2>'
        '<p class="lead" style="max-width:66ch;margin-top:1.1rem;color:var(--dim)">El artículo 5 del Decreto Ley 4334 de 2008 alcanza a representantes legales, miembros de juntas directivas, socios, factores, revisores fiscales, contadores y demás personas vinculadas directa o indirectamente a la operación, y excluye expresamente a quienes solo entregaron sus recursos. La Sentencia C-145 de 2009 condicionó la expresión «o indirectamente» para que no cobije a terceros de buena fe, como empleados y proveedores que actuaron en sus actividades lícitas ordinarias.</p>'
        '<div class="perim-grid" tabindex="0" role="region" aria-label="Quiénes pueden quedar vinculados">' + _perim_cards + '</div>'
        '<p class="perim-foot">Si usted está en ese perímetro, su defensa no empieza discutiendo los hechos del esquema: <strong>empieza discutiendo si debe estar ahí.</strong></p>'
        '</div></section>')
    _presu = [
        ("Sobre los recursos", "Presunción legal · art. 9, núm. 15",
         "La propiedad y el origen de los recursos aprehendidos corresponden a la actividad ilícita.",
         "Trazabilidad y origen lícito de los activos. Es la única presunción del decreto (una presunción legal, según precisó la Sentencia C-145 de 2009) y, por tanto, desvirtuable con prueba positiva."),
        ("Sobre la participación", "Lo que la Superintendencia suele presumir",
         "Participación en el esquema por el solo ejercicio del cargo durante el periodo de captación.",
         "La Corte Suprema ha exigido que esa vinculación se motive con un examen de la conducta concreta, y ahí está la defensa."),
    ]
    _presu_cards = "".join(
        '<div class="presu-card reveal-up"><span class="presu-tag">' + esc(tag) + '</span>'
        '<span class="presu-k">' + esc(plabel) + '</span><p class="presu-claim">' + esc(claim) + '</p>'
        '<div class="presu-rebut-wrap"><span class="presu-k presu-k--ok">Se desvirtúa con</span>'
        '<p class="presu-rebut">' + esc(reb) + '</p></div></div>'
        for tag, plabel, claim, reb in _presu)
    def_presu = (
        '<section class="section band"><div class="container">'
        '<p class="eyebrow-num">La carga de la prueba</p>'
        '<h2 class="pr-big">Lo que hay que <span class="pr-accent">desvirtuar.</span></h2>'
        '<div class="presu-grid">' + _presu_cards + '</div>'
        '</div></section>')
    def_phases = (
        '<section class="section jn-sec jn-pin">'
        '<div class="container jn-intro">'
        '<p class="eyebrow-num">Dónde está su caso</p>'
        '<h2 class="pr-big">La defensa cambia <span class="pr-accent">según el momento.</span></h2>'
        '<p class="lead" style="max-width:58ch;margin-top:1rem;color:var(--dim)">Abra la fase en la que se encuentra. No necesita leer las demás.</p>'
        '</div>'
        '<div class="jn-pin-track"><div class="jn-pin-sticky"><div class="container">'
        + journey(def_phase_items) +
        '</div></div></div>'
        '</section>')
    def_stmt = (
        '<section class="section sol-stmt-sec"><div class="container sol-stmt-grid">'
        '<div><p class="eyebrow-num">El estándar</p>'
        '<h2 class="sol-stmt pr-parallax">La buena fe del tercero <span class="pr-accent">se prueba con documentos.</span></h2></div>'
        '<div class="sol-stmt-body">'
        '<p>El artículo 7, literal c, del Decreto 4334 permite devolver bienes de personas no vinculadas a la actividad. Y la Sentencia C-145 de 2009 condicionó el artículo 5 para que la intervención no alcance a los terceros de <strong>buena fe</strong> distintos de quienes entregaron recursos, como empleados y proveedores que actuaron en el ámbito de sus actividades lícitas ordinarias.</p>'
        '<p>Acreditar esa buena fe es un trabajo documental: contratos, controles, comunicaciones y decisiones registradas. Se construye hacia atrás y es, con frecuencia, la diferencia entre quedar dentro o fuera del perímetro.</p>'
        '</div></div></section>')
    def_salidas = sol_two(
        "Cuando la salida es negociada",
        'Dos salidas que <span class="pr-accent">no se trabajan por separado.</span>',
        "<p><strong>Plan de desmonte en intervención.</strong> Propuesta de devolución voluntaria conforme a un cronograma (prevista en el artículo 7 del Decreto 4334 de 2008) que, según el Decreto 1074 de 2015, exige aval de la Superintendencia y respaldo del 75 % de los afectados. Su cumplimiento conduce a la desintervención; su incumplimiento reactiva las medidas.</p>"
        "<p style='margin-top:1.1rem'><strong>Justicia penal negociada.</strong> Preacuerdos, allanamiento y principio de oportunidad. La reparación y el reintegro tienen efecto directo sobre la exposición punitiva. Coordinar la conciliación civil, la devolución administrativa y la negociación penal , y no por separado con equipos que no coordinan, es donde se juega el resultado.</p>",
        band=True, parallax=True)
    def_faq = faq_sticky(defensa_faq, title='Preguntas de la <span class="pr-accent">defensa.</span>')
    defensa_body = f'''
{def_hero}

{def_perim}

{def_presu}

{def_phases}

{def_stmt}

{def_salidas}

{def_faq}

{solicitud_section("investigado")}

{cierre_banner(
    'Hablar <span class="pr-accent">hoy.</span>',
    "Una primera conversación para ubicar el momento procesal y lo que todavía es posible. No necesita traer documentos.",
    agendar("Solicitar una consulta") + wa_b,
    '<p class="cierre-links"><a class="arrowlink" href="/equipo/">Ver al equipo</a></p>')}
'''
    add("/defensa-en-captacion-masiva/", {
        "title": "Defensa en captación masiva · Arts. 316 y 316A",
        "description": "Abogados en captación masiva: defensa administrativa ante la Superintendencia de Sociedades, penal por los arts. 316 y 316A, y civil patrimonial.",
        "active": "investigado", "og_type": "article", "mobile_bar": True,
        "body_class": "theme-light flush-footer",
        "schema": [
            service_schema(
                "Defensa en captación masiva y habitual",
                "Defensa de investigados y vinculados en los tres frentes: administrativo ante la Superintendencia de Sociedades, penal por los arts. 316 y 316A, y civil patrimonial.",
                "/defensa-en-captacion-masiva/", "Defensa penal y administrativa"),
            faq_schema(defensa_faq),
            breadcrumb_schema([("Inicio", "/"),
                ("Me investigan o me vincularon", "/defensa-en-captacion-masiva/")]),
        ],
    }, defensa_body)

    # =====================================================================
    # /cumplimiento-en-recaudo-masivo  (Perfil C)
    # =====================================================================
    cumplimiento_faq = [
        ("¿Mi modelo de crowdfunding puede considerarse captación?",
         "<p>Depende de dos cosas: si supera los umbrales del artículo 2.18.2.1 del Decreto 1068 de 2015 y si el rendimiento que ofrece tiene explicación financiera razonable acreditable. Las dos se pueden revisar antes de que alguien más las revise.</p>"),
        ("¿Qué pasa si recibimos un requerimiento?",
         "<p>El requerimiento pertenece a la fase administrativa previa, anterior a cualquier declaratoria. Es el momento en que se sustenta técnicamente el modelo, y la calidad de esa sustentación condiciona todo lo que venga después.</p>"),
        ("¿La auditoría periódica es un servicio recurrente?",
         "<p>Sí. Los modelos derivan cuando crecen: cambian los volúmenes, los productos y las contrapartes. La revisión periódica existe para detectar esa deriva antes de que sea material.</p>"),
    ]
    cump_hero = (
        '<section class="sol-hero">' + hero_media(5) + '<div class="container sol-hero-grid">'
        '<div class="sol-hero-main">'
        '<p class="eyebrow">Para la empresa preventiva</p>'
        '<h1 class="sol-h1">La línea de la captación <span class="pr-accent">se puede medir.</span></h1>'
        '<p class="sol-lede">Fintech, crowdfunding, libranzas, factoring, multinivel y clubes de inversión operan cerca de los umbrales que configuran captación. Revisamos el encuadre, fijamos los límites y documentamos la posición antes de que una superintendencia pregunte.</p>'
        '<div class="cta-row">' + agendar("Solicitar una revisión de encuadre") +
        f'<a class="btn btn--ghost" href="https://wa.me/{SITE["whatsapp"]}" target="_blank" rel="noopener" data-whatsapp data-pos="cumplimiento">WhatsApp</a></div>'
        '</div>'
        '<aside class="sol-hero-aside"><div class="sol-facts">'
        '<div class="sol-fact"><b>+20</b><span>personas con las que hay pasivo con el público</span></div>'
        '<div class="sol-fact"><b>+50</b><span>obligaciones con el público</span></div>'
        '<div class="sol-fact"><b>Art.<span class="u">6</span></b><span>rendimiento sin explicación financiera razonable</span></div>'
        '</div></aside>'
        '</div></section>')
    _umbrales = [
        ("20", "personas o más", "Pasivo con el público con más de veinte personas (o más de cincuenta obligaciones).", "num"),
        ("50", "% del patrimonio", "Y, además, que lo recibido supere el 50 % del patrimonio líquido, o provenga de ofertas a personas innominadas.", "num"),
        ("Art. 6", "criterio material", "Aparte, el rendimiento entregado sin explicación financiera razonable, aunque las cifras estén por debajo.", "mat"),
    ]
    _um_cards = "".join(
        '<div class="umbral-metric reveal-up' + (' um-material' if kind == 'mat' else '') + '">' +
        ('<span class="um-n"><span data-count="' + val + '">0</span><span class="um-plus">+</span></span>'
         if kind == 'num' else '<span class="um-n um-sym">' + esc(val) + '</span>') +
        '<span class="um-l">' + esc(lbl) + '</span>'
        '<p class="um-d">' + esc(d) + '</p></div>'
        for val, lbl, d, kind in _umbrales)
    cump_umbral = (
        '<section class="section"><div class="container">'
        '<p class="eyebrow-num">El umbral</p>'
        '<h2 class="pr-big">Dónde está <span class="pr-accent">la línea.</span></h2>'
        '<p class="lead" style="max-width:70ch;margin-top:1.1rem;color:var(--dim)">El artículo 2.18.2.1 del Decreto 1068 de 2015 fija la medida: más de veinte personas o más de cincuenta obligaciones con el público, siempre que lo recibido supere el 50 % del patrimonio líquido o provenga de ofertas a personas innominadas. Aparte, el artículo 6 del Decreto 4334 de 2008 permite intervenir cuando el rendimiento ofrecido no tiene explicación financiera razonable, aunque las cifras estén por debajo.</p>'
        '<div class="umbral-grid">' + _um_cards + '</div>'
        '<p class="perim-foot">Un modelo puede estar <strong>por debajo de los números</strong> y quedar señalado igual si no sustenta de dónde sale el rendimiento que ofrece.</p>'
        '</div></section>')
    _enc_rows = [
        ("Diagnóstico de encuadre", "Dictamen de riesgo sobre el modelo actual, con los puntos en que se aproxima a los supuestos del artículo 6 y una hoja de ruta."),
        ("Blindaje preventivo", "Límites operativos, arquitectura contractual y protocolos documentados, con foco en sustentar la explicación financiera del rendimiento."),
        ("Auditoría periódica", "Revisión recurrente que detecta la deriva del modelo cuando el negocio crece y las condiciones cambian. Incluye alertas tempranas."),
    ]
    cump_enc = (
        '<section class="section band"><div class="container">'
        '<p class="eyebrow-num">La revisión de encuadre</p>'
        '<h2 class="pr-big">Una posición defendible <span class="pr-accent">sobre su modelo.</span></h2>'
        '<p class="lead" style="max-width:62ch;margin-top:1rem;color:var(--dim)">No entregamos un concepto general sobre la norma, sino una posición escrita para resistir el cuestionamiento de un tercero.</p>'
        + sol_timeline(_enc_rows) +
        '</div></section>')
    cump_stmt = (
        '<section class="section sol-stmt-sec"><div class="container sol-stmt-grid">'
        '<div><p class="eyebrow-num">La ventaja</p>'
        '<h2 class="sol-stmt pr-parallax">Conocemos el fenómeno <span class="pr-accent">por donde se rompe.</span></h2></div>'
        '<div class="sol-stmt-body">'
        '<p>Veraly defiende procesos de captación en sus tres frentes. Conoce qué hallazgos activan un requerimiento, qué documentos pide la Superintendencia y qué sostiene la explicación financiera razonable cuando se cuestiona.</p>'
        '<p>Un modelo se puede estructurar sin esa información. Se estructura mejor con ella.</p>'
        '</div></div></section>')
    cump_faq = faq_sticky(cumplimiento_faq, title='Preguntas de <span class="pr-accent">encuadre.</span>')
    cumplimiento_body = f'''
{cump_hero}

{cump_umbral}

{cump_enc}

{cump_stmt}

{cump_faq}

{solicitud_section("empresa")}

{cierre_banner(
    'Revisar el modelo <span class="pr-accent">a tiempo.</span>',
    "Una conversación para ubicar el modelo frente a los umbrales y definir si conviene una revisión formal.",
    agendar("Solicitar una revisión") + f'<a class="btn btn--ghost" href="https://wa.me/{SITE["whatsapp"]}" target="_blank" rel="noopener" data-whatsapp data-pos="cumplimiento">WhatsApp</a>')}
'''
    add("/cumplimiento-en-recaudo-masivo/", {
        "title": "Cumplimiento en recaudo masivo · Captación",
        "description": "Revisión de encuadre para fintech, crowdfunding, libranzas y multinivel frente a los umbrales de captación.",
        "active": "empresa", "og_type": "article", "body_class": "theme-light flush-footer",
        "schema": [
            service_schema(
                "Revisión de encuadre en recaudo masivo",
                "Revisión preventiva para fintech, crowdfunding, libranzas, factoring y multinivel frente a los umbrales de captación del Decreto 1068 de 2015.",
                "/cumplimiento-en-recaudo-masivo/", "Cumplimiento normativo"),
            faq_schema(cumplimiento_faq),
            breadcrumb_schema([("Inicio", "/"),
                ("Mi empresa recauda de muchos", "/cumplimiento-en-recaudo-masivo/")]),
        ],
    }, cumplimiento_body)

    # =====================================================================
    # Blog / Análisis  (referente Orionix: fondo claro, serif editorial,
    # tarjeta destacada dividida, filtros y grid de tarjetas)
    # =====================================================================
    LOGO_SVG = g["LOGO_SVG"]
    _GRAPHICS = [g["globe_svg"], g["wave_svg"], g["burst_svg"], g["convergence_svg"]]

    def art_media(i):
        # Fotograma real tomado de los videos del sitio (ciudad / arquitectura).
        n = (i % 5) + 1
        return (f'<img class="blog-frame" src="/assets/img/blog/frame-{n}.webp" '
                f'alt="" width="1280" height="720" loading="lazy" decoding="async">')

    def read_min(html):
        import re as _re
        n = len(_re.sub(r"<[^>]+>", " ", html).split())
        return max(2, round(n / 170))

    def bcard(a, ridx):
        return (
            f'<a class="bcard reveal-up" href="/analisis/{a["slug"]}/" data-tema="{esc(a["tema"])}">'
            f'<div class="bcard-head">'
            f'<span class="bcard-date">{esc(a["date_disp"])}</span>'
            f'<h3 class="bcard-title">{esc(a["title"])}</h3>'
            f'<p class="bcard-desc">{esc(a["desc"])}</p>'
            f'</div>'
            f'<span class="tag bcard-tag">{esc(a["tema"])}</span>'
            f'<div class="bcard-media">{art_media(ARTICLES.index(a))}</div>'
            f'</a>')

    # ---- Cuerpos de los artículos (necesarios para calcular el tiempo de lectura)
    ARTICLE_BODIES = {
        "diferencia-entre-estafa-y-captacion-masiva": """
    <h2>Por qué no son el mismo delito</h2>
    <p>La estafa (artículo 246 del Código Penal) exige un artificio o engaño que induce a error a una víctima determinada y le produce un perjuicio. La captación masiva y habitual (artículo 316) sanciona una conducta distinta: recibir dineros del público, de forma masiva y habitual, sin autorización estatal. No requiere probar el engaño individual: lo que se reprocha es la captación no autorizada en sí misma.</p>
    <h2>Qué cambia en la práctica</h2>
    <p>La calificación como captación activa el procedimiento administrativo especial del Decreto 4334 de 2008 ante la Superintendencia de Sociedades, con toma de posesión y un mecanismo de devolución que la estafa común no tiene. Para el afectado, eso abre una vía de recuperación adicional. Para el investigado, cambia por completo el mapa de frentes: a lo penal se suma lo administrativo y lo civil.</p>
    <h2>Por qué se confunden</h2>
    <p>La cobertura pública trata ambos fenómenos como sinónimos, y muchas firmas litigan la captación como si fuera una estafa agravada. No lo es, y trabajarla así deja fuera la vía administrativa, que suele ser la más rápida para el afectado y la más determinante para el vinculado.</p>
""",
        "captacion-con-libranzas-y-factoring": """
    <h2>Contratos legales, uso que puede no serlo</h2>
    <p>La libranza y el factoring son figuras contractuales lícitas. El problema no está en el contrato, sino en el esquema que se construye sobre él: cuando se usan para recibir dineros del público de forma masiva y habitual prometiendo un rendimiento, pueden configurar captación masiva y habitual no autorizada.</p>
    <h2>Los dos criterios que hay que revisar</h2>
    <p>El primero es objetivo: los umbrales del artículo 2.18.2.1 del Decreto 1068 de 2015 (más de veinte personas o más de cincuenta obligaciones con el público, siempre que lo recibido supere el 50 % del patrimonio líquido o provenga de ofertas a personas innominadas). El segundo es material: el artículo 6 del Decreto 4334 de 2008 exige que exista una explicación financiera razonable del rendimiento ofrecido. Un modelo puede estar por debajo de los umbrales numéricos y aun así quedar señalado si no puede sustentar de dónde sale ese rendimiento.</p>
    <h2>Los dos caminos de la libranza</h2>
    <p>Un esquema de libranzas puede dar lugar a la intervención por dos caminos. El general, cuando hay entrega masiva de dineros a cambio de rendimientos sin explicación financiera razonable (artículo 6 del Decreto Ley 4334 de 2008). Y el propio de la libranza, introducido por la Ley 1902 de 2018, cuando se venden derechos patrimoniales de contenido crediticio derivados de operaciones de libranza sin el cumplimiento de los requisitos legales, sin que se exija umbral alguno.</p>
    <h2>Por qué es terreno defendible</h2>
    <p>Cuando el esquema se apoya en contratos legales y en activos reales, la frontera entre el modelo lícito y la captación se vuelve fina, y se juega en la documentación. Es exactamente el tipo de análisis que exige leer el fenómeno desde varias ramas del derecho a la vez.</p>
""",
        "que-hace-la-superintendencia-de-sociedades": """
    <h2>La toma de posesión, bajo el Decreto 4334 de 2008</h2>
    <p>Ante indicios de captación no autorizada, la Superintendencia de Sociedades puede ordenar la toma de posesión de los bienes, haberes y negocios de la persona o entidad. La medida trae nombramiento de agente interventor, remoción de administradores, congelación de activos y suspensión de las ejecuciones en curso.</p>
    <h2>Una vía paralela a la penal</h2>
    <p>El procedimiento del Decreto 4334 de 2008 corre de forma autónoma respecto del proceso penal. Sus decisiones tienen carácter jurisdiccional, efectos de cosa juzgada frente a todos y son de única instancia. Para el afectado, esta vía suele ser la más rápida para intentar recuperar el capital.</p>
    <h2>La devolución de recursos</h2>
    <p>Dentro de la intervención se abre un trámite de reclamación con un reparto reglado: los recursos disponibles se dividen entre los reclamantes reconocidos, con tope en lo efectivamente entregado por cada uno y descuento de las devoluciones ya recibidas, y el saldo se distribuye a prorrata. Es la vía más rápida, y la que tiene techo: la devolución administrativa alcanza el capital, mientras que los intereses y los perjuicios solo se recuperan por la vía civil o la penal.</p>
""",
        "la-buena-fe-del-tercero-proveedor": """
    <h2>De dónde viene el estándar</h2>
    <p>El artículo 5 del Decreto Ley 4334 de 2008 extiende la intervención a un perímetro amplio de vinculados. La Sentencia C-145 de 2009 lo condicionó: la expresión «o indirectamente» no puede cobijar a los terceros de buena fe distintos de quienes entregaron recursos, como empleados y proveedores que actuaron en el ámbito de sus actividades lícitas ordinarias.</p>
    <h2>Qué exige, exactamente</h2>
    <p>No basta afirmar la buena fe: hay que acreditarla. Se demuestra con la diligencia propia de quien actúa en su actividad ordinaria y puede documentarla: haber contratado, cobrado y registrado como lo haría cualquier proveedor legítimo, y poder probarlo.</p>
    <h2>Cómo se acredita</h2>
    <p>Es un trabajo documental que se construye hacia atrás: contratos, controles internos, comunicaciones y decisiones registradas en su momento. Acreditar esa buena fe es, con frecuencia, la diferencia entre quedar dentro o fuera del perímetro de la intervención, y conviene empezarlo antes de que la vinculación se formalice.</p>
""",
    }
    READ_MIN = {a["slug"]: read_min(ARTICLE_BODIES[a["slug"]]) for a in ARTICLES}

    # ---- Índice /analisis/ -------------------------------------------------
    feat = ARTICLES[0]
    featured = (
        f'<a class="blog-feature reveal-up" href="/analisis/{feat["slug"]}/">'
        f'<div class="bf-body">'
        f'<span class="bcard-date">{esc(feat["date_disp"])}</span>'
        f'<h2 class="bf-title">{esc(feat["title"])}</h2>'
        f'<p class="bf-desc">{esc(feat["desc"])}</p>'
        f'<span class="tag">{esc(feat["tema"])}</span>'
        f'<div class="bf-foot"><span class="bf-by">Equipo editorial · Veraly</span>'
        f'<span class="bf-read">{READ_MIN[feat["slug"]]} min de lectura</span></div>'
        f'</div>'
        f'<div class="bf-media">{art_media(0)}</div>'
        f'</a>')

    temas_present = [t for t in TEMAS if any(a["tema"] == t for a in ARTICLES)]
    filtros = ('<button type="button" class="bfilter is-active" data-tema="">Todos</button>'
               + "".join(f'<button type="button" class="bfilter" data-tema="{esc(t)}">{esc(t)}</button>'
                         for t in temas_present))
    grid_cards = "".join(bcard(a, i) for i, a in enumerate(ARTICLES[1:]))

    analisis_body = f'''
<section class="section section--tight blog-hero">
  <div class="container">
    <p class="eyebrow">Análisis</p>
    <h1 class="blog-h1">Análisis, criterio<br>y perspectiva jurídica</h1>
    <p class="blog-sub">Sobre las figuras del fraude financiero: cómo se estructuran los esquemas, qué presunciones activan y qué vías abren. Escribimos sobre la figura, nunca sobre casos identificables.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="container">
    {featured}
    <div class="blog-filters" role="group" aria-label="Filtrar por tema">{filtros}</div>
    <div class="blog-grid" data-blog-grid>{grid_cards}</div>
  </div>
</section>
'''
    add("/analisis/", {
        "title": "Análisis · Veraly Grupo Jurídico",
        "description": "Publicaciones sobre las figuras jurídicas del fraude financiero: estructura de los esquemas, presunciones y vías procesales.",
        "active": "analisis", "body_class": "theme-light",
        "schema": [breadcrumb_schema([("Inicio", "/"), ("Análisis", "/analisis/")])],
    }, analisis_body)

    # ---- Artículos /analisis/{slug} ---------------------------------------
    cta_labels = {
        "afectados": ("/afectados-por-captacion-masiva/", "Ver la ruta del afectado"),
        "defensa": ("/defensa-en-captacion-masiva/", "Ver la ruta de la defensa"),
        "cumplimiento": ("/cumplimiento-en-recaudo-masivo/", "Ver la ruta preventiva"),
    }
    import urllib.parse as _url
    for a in ARTICLES:
        cta_url, cta_txt = cta_labels[a["cta_target"]]
        body_html = ARTICLE_BODIES[a["slug"]]
        art_url = B + "/analisis/" + a["slug"] + "/"
        share_ln = "https://www.linkedin.com/sharing/share-offsite/?url=" + _url.quote(art_url, safe="")
        share_x = ("https://twitter.com/intent/tweet?text="
                   + _url.quote(a["title"] + " | Veraly Grupo Jurídico", safe="")
                   + "&url=" + _url.quote(art_url, safe=""))
        related = [x for x in ARTICLES if x["slug"] != a["slug"]][:3]
        rel_cards = "".join(bcard(x, i) for i, x in enumerate(related))
        ai = ARTICLES.index(a)
        NORMAS = [
            ("Decreto 4334 de 2008", "Procedimiento de intervención por captación no autorizada."),
            ("Decreto 1068 de 2015, art. 2.18.2.1", "Umbrales objetivos de captación."),
            ("Artículos 316 y 316A · Código Penal", "Captación masiva y habitual, y no reintegro."),
            ("Sentencia C-145 de 2009", "Presunciones y buena fe del tercero."),
        ]
        norm_rows = "".join(
            f'<div class="norm-row"><span class="norm-k">{esc(k)}</span>'
            f'<p class="norm-d">{esc(d)}</p></div>' for k, d in NORMAS)
        art_body = f'''
{crumbs([("Inicio", "/"), ("Análisis", "/analisis/"), (a["title"], None)])}
<article class="blog-article">
  <header class="container article-head">
    <p class="article-kicker"><span class="dot" aria-hidden="true"></span>{esc(a["tema"])}</p>
    <div class="article-head-row">
      <h1 class="article-h1">{esc(a["h1"])}</h1>
      <p class="article-lede">{esc(a["desc"])}</p>
    </div>
    <div class="article-byline">
      <span class="brand-mark" aria-hidden="true">{LOGO_SVG}</span>
      <span class="ab-name">Equipo editorial · Veraly Grupo Jurídico</span>
      <span class="ab-sep" aria-hidden="true">·</span>
      <time datetime="{a["date_iso"]}">{esc(a["date_disp"])}</time>
      <span class="ab-sep" aria-hidden="true">·</span>
      <span>{READ_MIN[a["slug"]]} min de lectura</span>
    </div>
  </header>
  <div class="article-hero-media"><div class="ahm-inner">{art_media(ai)}</div></div>
  <div class="container prose prose-article article-col">
    <p class="article-intro">{esc(a["answer"])}</p>
    {body_html}
  </div>
  <section class="section norm-two-sec">
    <div class="container pr-two">
      <div class="pr-two-l">
        <p class="eyebrow-num">Fundamento normativo</p>
        <h2 class="pr-big pr-parallax">El marco que <span class="pr-accent">sostiene el análisis.</span></h2>
      </div>
      <div class="pr-two-r norm-flow">{norm_rows}</div>
    </div>
  </section>
  <div class="container article-col">
    <div class="article-end">
      <div class="article-byline-card">
        <span class="brand-mark" aria-hidden="true">{LOGO_SVG}</span>
        <div>
          <p class="abc-role">Preparado y revisado por la firma</p>
          <p class="abc-text">Las <a class="textlink" href="/equipo/">cinco prácticas del derecho</a> (constitucional, penal, corporativa, tributaria y laboral), especializadas en captación masiva y habitual. Contenido informativo con fundamento normativo verificable. Más respuestas en las <a class="textlink" href="/preguntas-frecuentes/">preguntas frecuentes</a>.</p>
        </div>
      </div>
      <div class="share-row">
        <span class="share-lead">¿Le resultó útil? Compártalo.</span>
        <div class="share-links">
          <a class="share-btn" href="{share_ln}" target="_blank" rel="noopener" aria-label="Compartir en LinkedIn">in</a>
          <a class="share-btn" href="{share_x}" target="_blank" rel="noopener" aria-label="Compartir en X">X</a>
          <button type="button" class="share-btn" data-share-copy="{esc(art_url)}" aria-label="Copiar enlace">↗</button>
        </div>
      </div>
    </div>
  </div>
  <section class="blog-related">
    <div class="container">
      <div class="related-head">
        <p class="bfilter-pill"><span class="dot" aria-hidden="true"></span>Análisis recientes</p>
        <a class="btn btn--ghost" href="/analisis/">Ver todos</a>
      </div>
      <h2 class="related-h2">También puede interesarle</h2>
      <div class="blog-grid">{rel_cards}</div>
    </div>
  </section>
</article>
'''
        article_schema = {
            "@context": "https://schema.org", "@type": "Article",
            "headline": a["h1"],
            "description": a["desc"],
            "datePublished": a["date_iso"], "dateModified": a["date_iso"],
            "author": {"@type": "Organization", "name": "Equipo editorial · " + SITE["name"],
                       "url": B + "/equipo/",
                       "knowsAbout": ["Captación masiva y habitual", "Decreto 4334 de 2008",
                                      "Artículos 316 y 316A del Código Penal",
                                      "Superintendencia de Sociedades", "Fraude financiero"]},
            "publisher": {"@type": "LegalService", "name": SITE["name"], "url": B + "/"},
            "about": {"@type": "Thing", "name": "Captación masiva y habitual"},
            "isPartOf": {"@type": "WebSite", "name": SITE["name"], "url": B + "/"},
            "mainEntityOfPage": B + "/analisis/" + a["slug"] + "/",
            "inLanguage": "es-CO",
        }
        add("/analisis/" + a["slug"] + "/", {
            "title": a.get("seo_title") or f'{a["title"]} · Veraly',
            "description": a["desc"],
            "active": "analisis", "og_type": "article", "body_class": "theme-light",
            "schema": [article_schema, breadcrumb_schema([
                ("Inicio", "/"), ("Análisis", "/analisis/"),
                (a["title"], "/analisis/" + a["slug"] + "/")])],
        }, art_body)

    # =====================================================================
    # /preguntas-frecuentes  (FAQ central — autoridad + featured snippets)
    # =====================================================================
    faq_central = [
        ("¿Qué es la captación masiva y habitual?",
         '<p>Es recibir dineros del público sin autorización estatal —lo que suele llamarse captación ilegal de dinero—, entregando a cambio bienes, servicios o rendimientos sin explicación financiera razonable (art. 6 del Decreto 4334 de 2008). Hay captación cuando el pasivo con el público supera los umbrales del artículo 2.18.2.1 del Decreto 1068 de 2015: más de veinte personas o más de cincuenta obligaciones, siempre que lo recibido supere el 50 % del patrimonio líquido o provenga de ofertas a personas innominadas.</p>'),
        ("¿En qué se diferencia la captación de una estafa?",
         '<p>Son delitos distintos. La estafa (art. 246) exige un engaño que induce a error a una víctima determinada; la captación (art. 316) sanciona recibir dineros del público sin autorización, sin necesidad de probar el engaño individual. La captación, además, activa un trámite administrativo propio ante la Superintendencia de Sociedades. <a class="textlink" href="/analisis/diferencia-entre-estafa-y-captacion-masiva/">Ver el análisis completo</a>.</p>'),
        ("¿Qué es la toma de posesión y qué efectos tiene?",
         '<p>Es la medida con la que la Superintendencia de Sociedades interviene los bienes de la captadora bajo el Decreto 4334 de 2008. Tiene carácter jurisdiccional, efectos de cosa juzgada frente a todos y es de única instancia. <a class="textlink" href="/analisis/que-hace-la-superintendencia-de-sociedades/">Cómo funciona la intervención</a>.</p>'),
        ("Perdí dinero en un esquema, ¿por dónde empiezo?",
         '<p>Existen tres vías (administrativa, penal y civil) y cada una tiene términos propios que corren desde la toma de posesión. Identificar cuál aplica y en qué plazo es la primera decisión. No prometemos recuperación: el desenlace depende de la masa de la intervención y de cada caso. <a class="textlink" href="/afectados-por-captacion-masiva/">Ver las vías y los plazos</a>.</p>'),
        ("¿Qué es el no reintegro del artículo 316A?",
         '<p>Es un tipo penal autónomo que sanciona no devolver los recursos captados. Puede concurrir con el artículo 316 del Código Penal colombiano y con otros delitos como estafa agravada, lavado de activos o concierto para delinquir.</p>'),
        ("Tengo una empresa que recauda de muchas personas, ¿cuándo se configura captación?",
         '<p>Se revisa un criterio objetivo, los umbrales del artículo 2.18.2.1 del Decreto 1068 de 2015, y uno material: que exista explicación financiera razonable del rendimiento (art. 6 del Decreto 4334 de 2008). Un modelo puede estar bajo los umbrales y aun así quedar señalado si no sustenta de dónde sale el rendimiento. <a class="textlink" href="/cumplimiento-en-recaudo-masivo/">Revisión de encuadre</a>.</p>'),
        ("¿Qué es la «explicación financiera razonable»?",
         '<p>Es la justificación económica verificable del rendimiento ofrecido: de dónde sale y por qué es sostenible. Su ausencia es uno de los indicios centrales de captación, incluso cuando el esquema se apoya en contratos legales como libranzas o factoring. <a class="textlink" href="/analisis/captacion-con-libranzas-y-factoring/">Cuándo un contrato legal configura captación</a>.</p>'),
        ("Me vincularon a un proceso por captación, ¿qué significa?",
         '<p>La vinculación alcanza a administradores, socios, revisores fiscales, contadores y proveedores por el ejercicio del cargo durante el periodo de captación. Es desvirtuable: la defensa se construye sobre la exclusión y la prueba del origen lícito. <a class="textlink" href="/defensa-en-captacion-masiva/">Ver la ruta de la defensa</a>.</p>'),
        ("¿Qué es la buena fe del tercero proveedor?",
         '<p>Es el estándar que, según la Sentencia C-145 de 2009, puede dejar fuera de la intervención a empleados y proveedores, distintos de quienes entregaron recursos, que actuaron en el ámbito de sus actividades lícitas ordinarias. Acreditar esa buena fe es un trabajo documental: contratos, controles, comunicaciones y decisiones registradas. <a class="textlink" href="/analisis/la-buena-fe-del-tercero-proveedor/">Cómo se acredita</a>.</p>'),
        ("¿La firma garantiza recuperar el dinero o un resultado?",
         '<p>No. No prometemos recuperación ni desenlace judicial. Lo que se promete es trabajo serio y criterio sobre las tres vías, con los límites dichos de frente.</p>'),
        ("¿Qué datos piden para una primera consulta?",
         '<p>Solo su nombre, una vía de contacto y una línea de contexto. No pedimos los hechos del caso por escrito: se conversan. Los datos se tratan conforme a la Ley 1581 de 2012. <a class="textlink" href="/contacto/">Solicitar una consulta</a>.</p>'),
        ("¿Atienden al afectado y al investigado en el mismo caso?",
         '<p>No. La defensa del investigado y la recuperación del afectado nunca se prestan dentro del mismo proceso de intervención. Cada consulta pasa por verificación previa de conflicto de interés antes de aceptarse.</p>'),
        ("¿Cuál es la diferencia entre la Superintendencia de Sociedades y la Superintendencia Financiera en estos casos?",
         '<p>La Superintendencia Financiera supervisa a las entidades autorizadas para captar y persigue el ejercicio ilegal de la actividad financiera. La captación no autorizada, en cambio, se interviene por la Superintendencia de Sociedades bajo el Decreto 4334 de 2008, que es la que ordena la toma de posesión y adelanta la devolución de recursos.</p>'),
        ("En la devolución, ¿se recupera el capital o también los rendimientos prometidos?",
         '<p>La devolución opera sobre el capital efectivamente entregado, con un reparto reglado: primero se divide entre los reclamantes reconocidos, con tope en lo entregado por cada uno y descuento de lo ya devuelto, y el saldo se distribuye a prorrata. Los rendimientos prometidos no se reconocen por esa vía. No prometemos recuperación: el desenlace depende de la masa de la intervención. <a class="textlink" href="/analisis/que-hace-la-superintendencia-de-sociedades/">Cómo funciona la devolución</a>.</p>'),
        ("¿Cuánto tiempo hay para presentar la reclamación de devolución?",
         '<p>Los términos son cortos y se cuentan en días comunes desde el aviso del agente interventor. Por eso, ante una toma de posesión, conviene actuar pronto para no perder la oportunidad de reclamar. <a class="textlink" href="/afectados-por-captacion-masiva/">Ver las vías y los plazos</a>.</p>'),
        ("¿Una pirámide o un esquema Ponzi es lo mismo que la captación masiva?",
         '<p>En el lenguaje corriente se usan como sinónimos, pero «pirámide» y «Ponzi» describen el modelo económico. La figura jurídica que activa la intervención administrativa y el tipo penal es la captación masiva y habitual (artículos 316 y 316A del Código Penal y Decreto 4334 de 2008).</p>'),
        ("¿El mercadeo multinivel o en red configura captación?",
         '<p>No por sí mismo. Puede configurarla cuando, más allá de la venta real de bienes o servicios, el modelo recibe dineros del público de forma masiva y habitual prometiendo rendimientos sin explicación financiera razonable y supera los umbrales del artículo 2.18.2.1 del Decreto 1068 de 2015. <a class="textlink" href="/cumplimiento-en-recaudo-masivo/">Revisión de encuadre</a>.</p>'),
        ("¿La captación con criptoactivos o a través de una fintech también está cubierta?",
         '<p>El medio tecnológico no cambia la sustancia. Si hay recaudo masivo y habitual del público, sin autorización y sin explicación financiera razonable del rendimiento, puede configurar captación aunque se instrumente con criptoactivos o una plataforma digital. <a class="textlink" href="/analisis/captacion-con-libranzas-y-factoring/">Cuándo un contrato legal configura captación</a>.</p>'),
        ("¿Qué es el agente interventor y qué funciones tiene?",
         '<p>Es la persona designada en la toma de posesión para administrar los bienes intervenidos: remover administradores, congelar y ubicar activos, suspender ejecuciones y adelantar el trámite de devolución de recursos a los afectados. <a class="textlink" href="/analisis/que-hace-la-superintendencia-de-sociedades/">Cómo opera la intervención</a>.</p>'),
        ("Durante la toma de posesión, ¿qué ocurre con los bienes, contratos y procesos en curso?",
         '<p>Los bienes quedan bajo administración del interventor y se congelan; las ejecuciones y procesos sobre ellos se suspenden, y los actos de disposición anteriores pueden revisarse. Leer esa exposición con criterio societario y corporativo define cuánto patrimonio responde y qué puede devolverse.</p>'),
        ("¿La acción penal por captación prescribe?",
         '<p>Sí, conforme a las reglas generales del Código Penal, cuyos términos dependen de la pena de cada tipo. Por la gravedad de los artículos 316 y 316A y de los delitos que suelen concurrir, esos términos son extensos; el momento procesal, más que la prescripción, suele ser lo determinante.</p>'),
        ("¿Qué otros delitos suelen concurrir con la captación masiva?",
         '<p>Junto al no reintegro del artículo 316A, es frecuente que concurran estafa agravada, lavado de activos y concierto para delinquir. La calificación conjunta define el número de frentes y la estrategia de defensa. <a class="textlink" href="/defensa-en-captacion-masiva/">Ver la ruta de la defensa</a>.</p>'),
    ]
    faq_central_body = f'''
{section("""
  <p class="eyebrow">Preguntas frecuentes</p>
  <span class="prac-rule" aria-hidden="true"></span>
  <h1 class="prac-h1">Preguntas frecuentes sobre captación masiva.</h1>
  <p class="prac-sub">Las dudas más frecuentes sobre el fraude financiero por captación: qué es, cómo se investiga, qué vías abre y qué se puede hacer. Respuestas sobre la figura jurídica, nunca sobre casos identificables.</p>
""", cls="hero", hero_v=5)}

{faq_sticky(faq_central)}

<section class="section" style="padding-top:0">
  <div class="container">
    <div class="cta-row">{agendar("Solicitar una consulta")}<a class="btn btn--ghost" href="/analisis/">Leer los análisis</a></div>
  </div>
</section>
'''
    add("/preguntas-frecuentes/", {
        "title": "Preguntas frecuentes sobre captación masiva · Veraly",
        "description": "Respuestas claras sobre captación masiva y habitual: diferencia con la estafa, toma de posesión, vías de recuperación, vinculación y umbrales.",
        "active": "", "body_class": "theme-light",
        "schema": [faq_schema(faq_central), breadcrumb_schema([
            ("Inicio", "/"), ("Preguntas frecuentes", "/preguntas-frecuentes/")])],
    }, faq_central_body)

    # =====================================================================
    # /politica-de-cookies
    # =====================================================================
    cookies_body = f'''
{section("""
  <p class="eyebrow">Legal</p>
  <h1>Política de cookies</h1>
""", cls="hero", tight=True, hero_v=1)}
<section class="section band">
  <div class="container prose">
    <h2>Qué son las cookies</h2>
    <p>Las cookies son pequeños archivos que un sitio guarda en su navegador para recordar preferencias y entender cómo se usa el sitio. Este sitio funciona sin necesidad de aceptarlas.</p>
    <h2>Qué cookies usamos</h2>
    <p>Usamos dos categorías. Las <strong>esenciales</strong> permiten recordar su preferencia sobre las cookies y no requieren consentimiento. Las <strong>analíticas</strong> (opcionales) nos ayudan a entender de forma agregada cómo se navega el sitio; solo se activan si usted las acepta en el aviso inicial.</p>
    <h2>Cómo gestionar su preferencia</h2>
    <p>Puede aceptar o continuar sin las cookies analíticas desde el aviso que aparece al entrar. También puede borrar o bloquear las cookies desde la configuración de su navegador en cualquier momento.</p>
    <h2>Datos personales</h2>
    <p>El tratamiento de datos personales se rige por nuestro <a class="textlink" href="/aviso-de-privacidad/">aviso de privacidad</a>, conforme a la Ley 1581 de 2012.</p>
  </div>
</section>
'''
    add("/politica-de-cookies/", {
        "title": "Política de cookies · Veraly Grupo Jurídico",
        "description": "Cómo usa Veraly Grupo Jurídico las cookies esenciales y analíticas, y cómo gestionar su preferencia.",
        "active": "", "body_class": "theme-light",
        "schema": [breadcrumb_schema([("Inicio", "/"), ("Política de cookies", "/politica-de-cookies/")])],
    }, cookies_body)

    # =====================================================================
    # Páginas legales
    # =====================================================================
    privacidad_body = f'''
{section("""
  <p class="eyebrow">Legal</p>
  <h1>Aviso de privacidad y política de tratamiento de datos</h1>
""", cls="hero", tight=True, hero_v=2)}
<section class="section band">
  <div class="container prose">
    <h2>Responsable del tratamiento</h2>
    <p>{esc(SITE["legal_name"])}, NIT {esc(SITE["nit"])}, que ejerce bajo la marca «{esc(SITE["name"])}», con domicilio en {esc(SITE["address"])}, correo {esc(SITE["email"])} y teléfono {esc(SITE["phone_display"])}, es responsable del tratamiento de los datos personales recogidos a través de este sitio.</p>
    <h2>Finalidades</h2>
    <p>Los datos que usted proporciona a través del formulario de contacto (nombre, una vía de contacto y una línea de contexto opcional) se tratan con la única finalidad de atender su solicitud de contacto y realizar la verificación previa de conflicto de interés. No se solicitan los hechos del caso ni datos sensibles a través del sitio.</p>
    <h2>Derechos del titular</h2>
    <p>Conforme a la Ley 1581 de 2012 y al Decreto 1074 de 2015, usted puede conocer, actualizar, rectificar y suprimir sus datos, así como revocar la autorización otorgada. Para ejercer estos derechos puede escribir a {esc(SITE["email"])}.</p>
    <h2>Término de conservación</h2>
    <p>Los datos se conservan durante el tiempo necesario para atender la solicitud y cumplir las obligaciones legales aplicables. [Definir término definitivo.]</p>
    <h2>Autorización</h2>
    <p>El envío del formulario, con la casilla de autorización marcada, constituye la autorización informada para el tratamiento de datos conforme a esta política.</p>
  </div>
</section>
'''
    add("/aviso-de-privacidad/", {
        "title": "Aviso de privacidad · Veraly Grupo Jurídico",
        "description": "Política de tratamiento de datos personales de Veraly Grupo Jurídico conforme a la Ley 1581 de 2012.",
        "active": "", "body_class": "theme-light",
        "schema": [breadcrumb_schema([("Inicio", "/"), ("Aviso de privacidad", "/aviso-de-privacidad/")])],
    }, privacidad_body)

    legal_body = f'''
{section("""
  <p class="eyebrow">Legal</p>
  <h1>Aviso legal</h1>
""", cls="hero", tight=True, hero_v=3)}
<section class="section band">
  <div class="container prose">
    <h2>Identificación de la firma</h2>
    <p>Este sitio es titularidad de {esc(SITE["legal_name"])}, NIT {esc(SITE["nit"])}, sociedad que ejerce bajo la marca «{esc(SITE["name"])}», con domicilio en {esc(SITE["address"])}, correo {esc(SITE["email"])} y teléfono {esc(SITE["phone_display"])}.</p>
    <p>Los contenidos, textos y elementos de identidad son propiedad de la firma o se utilizan con autorización.</p>
    <h2>Alcance de la información</h2>
    <p>La información publicada en este sitio tiene carácter general e informativo sobre figuras jurídicas del fraude financiero y la práctica de la firma. No se refiere a casos identificables ni a personas determinadas.</p>
    <h2>No constituye asesoría</h2>
    <p>El contenido de este sitio <strong>no constituye asesoría jurídica ni genera relación profesional</strong>. Ninguna relación abogado-cliente se establece por la consulta del sitio ni por el envío del formulario de contacto; esa relación, cuando corresponde, se formaliza por escrito y tras la verificación previa de conflicto de interés.</p>
  </div>
</section>
'''
    add("/aviso-legal/", {
        "title": "Aviso legal · Veraly Grupo Jurídico",
        "description": "Titularidad del sitio, alcance de la información publicada y nota de que el contenido es informativo y no constituye asesoría jurídica.",
        "active": "", "body_class": "theme-light",
        "schema": [breadcrumb_schema([("Inicio", "/"), ("Aviso legal", "/aviso-legal/")])],
    }, legal_body)
