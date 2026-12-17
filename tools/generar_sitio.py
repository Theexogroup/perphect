"""Genera las páginas de perphect.com con encabezado y pie comunes.
Ejecutar desde la raíz del repo:  python3 tools/generar_sitio.py
Versiona CSS/JS por hash para evitar caché vieja."""
import os, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
DOM = 'https://perphect.com'

def _v(f): return hashlib.md5(open(ROOT + f, 'rb').read()).hexdigest()[:8]

# ---- Datos de contacto (completar) ----
WA_NUM = '525588673288'   # solo dígitos, con lada de país
WA_DISPLAY = '+52 55 8867 3288'
WA_TXT = 'Hola%20vi%20el%20sitio%20web%20de%20PerPHect%2C%20me%20gustar%C3%ADa%20conocer%20m%C3%A1s%20informaci%C3%B3n.'
WA_LINK = f'https://wa.me/{WA_NUM}?text={WA_TXT}' if WA_NUM else ''
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'

CDMX = 'Juan de Acuña 318, Lomas de Chapultepec IV Sección,<br>Miguel Hidalgo, C.P. 11000, Ciudad de México, México'
EMAIL = 'hola@perphect.com'
DAL = '3441 Halifax St., Dallas,<br>Texas 75247, Estados Unidos'

IG = 'https://www.instagram.com/perphect.pro'
LI = 'https://www.linkedin.com/company/perphect'
FB = 'https://www.facebook.com/Perphect.pro'
FB_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21h3z"/></svg>'
IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
LI_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.83v1.54h.05c.53-1 1.84-2.06 3.79-2.06 4.05 0 4.8 2.67 4.8 6.13V21h-4v-4.98c0-1.19-.02-2.72-1.66-2.72-1.66 0-1.91 1.3-1.91 2.63V21h-4z"/></svg>'
SOCIAL = f'<div class="social"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram de PerPHect">{IG_SVG}</a><a href="{LI}" target="_blank" rel="noopener" aria-label="LinkedIn de PerPHect">{LI_SVG}</a><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook de PerPHect">{FB_SVG}</a></div>'

ML_URL = 'https://articulo.mercadolibre.com.mx/MLM-6188726734-el-dilema-de-la-duenitud-_JM'
ML_LOGO = '<img src="/assets/logos/mercado-libre.svg" alt="Mercado Libre" width="1000" height="875">'
def compra(extra=''):
    return f'<a class="btn-compra{extra}" href="{ML_URL}" target="_blank" rel="noopener" aria-label="Cómpralo en Mercado Libre"><span class="cl">Cómpralo en:</span>{ML_LOGO}</a>'




from urllib.parse import quote

ARR = '<span class="arr" aria-hidden="true">→</span>'
LIBRO = '/el-dilema-de-la-duenitud'
LIBRO_T = 'El Dilema de la Dueñitud'

# (ruta, nombre, nombre con énfasis, descripción corta del menú, para quién, icono, ancho, alto)
SERVICIOS = [
    ('/dueno-ceo-a-dueno-presidente', 'Dueño CEO a Dueño Presidente', 'Dueño CEO a <em>Dueño Presidente</em>',
     'Sal de la operación y dirige con visión.',
     'Para el dueño que sigue apagando fuegos y quiere dirigir su empresa con estrategia, gobierno corporativo y visión de largo plazo.',
     'icon-dueno-presidente', 388, 388),
    ('/estructura-corporativa', 'Estructura Corporativa', 'Estructura <em>Corporativa</em>',
     'Orden, transparencia y patrimonio protegido.',
     'Para empresas con varias entidades, socios o unidades de negocio que necesitan una estructura eficiente, transparente y cohesionada.',
     'icon-estructura', 530, 370),
    ('/one-on-one', 'One On One', 'One <em>On One</em>',
     'Un reto puntual, una solución concreta.',
     'Para el empresario que enfrenta un reto puntual y necesita resolverlo en el corto plazo, con método y respaldo.',
     'icon-one-on-one', 472, 337),
    ('/phamily-office', 'PHamily Office', 'PHamily <em>Office</em>',
     'Proteger, preservar y hacer crecer el patrimonio.',
     'Para familias empresarias que quieren gestionar su patrimonio de forma profesional y transmitirlo entre generaciones.',
     'icon-phamily', 506, 372),
]
FONTS = '<link rel="preload" href="/assets/fonts/luiss-sans-regular.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/luiss-serif-regular.woff2" as="font" type="font/woff2" crossorigin>'
TURNSTILE = '\n<link rel="preconnect" href="https://challenges.cloudflare.com">\n<script src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit" async defer></script>'


def url(fname):
    return DOM + '/' + ('' if fname == 'index.html' else fname.replace('.html', ''))


def wa_link(msg):
    return f'https://wa.me/{WA_NUM}?text=' + quote(msg)


def page(fname, title, desc, body, dark=False, extra_head='', noindex=False, og_img='og-perphect.png', og_w=1200, og_h=630, og_alt='PerPHect · Redefining Business Strategy', body_class=''):
    here = '/' if fname == 'index.html' else '/' + fname.replace('.html', '')
    def lk(h, t, cls=''):
        on = h == here
        c = ' '.join(x for x in [cls, 'active' if on else ''] if x)
        return f'<a href="{h}"{f" class=\"{c}\"" if c else ""}{" aria-current=\"page\"" if on else ""}>{t}</a>'
    sub_on = here == '/servicios' or any(s[0] == here for s in SERVICIOS)
    subs = ''.join(f'<a href="{s[0]}"{" class=\"active\" aria-current=\"page\"" if s[0] == here else ""}><b>{s[1]}</b><small>{s[3]}</small></a>' for s in SERVICIOS)
    menu = (lk('/', 'Inicio')
            + f'<div class="has-sub"><button type="button" class="sub-toggle{" active" if sub_on else ""}" aria-expanded="false" aria-controls="sub-servicios">Servicios<i aria-hidden="true"></i></button>'
            + f'<div class="submenu" id="sub-servicios">{subs}<a class="all" href="/servicios">Ver todos los servicios →</a></div></div>'
            + lk(LIBRO, LIBRO_T)
            + '<a href="/#contacto" class="btn btn-ink">Contacto</a>')
    classes = ' '.join(c for c in ['over-dark' if dark else '', body_class] if c)
    wa = f'<aside aria-label="WhatsApp"><a class="wa" href="{WA_LINK}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WA_SVG}</a></aside>'
    svc_li = ''.join(f'<li><a href="{s[0]}">{s[1]}</a></li>' for s in SERVICIOS)
    html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_MX">
<meta property="og:site_name" content="PerPHect">
<meta property="og:url" content="{url(fname)}">
<meta property="og:image" content="{DOM}/assets/img/{og_img}">
<meta property="og:image:width" content="{og_w}">
<meta property="og:image:height" content="{og_h}">
<meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#151515">
<link rel="canonical" href="{url(fname)}">{'<meta name="robots" content="noindex,follow">' if noindex else ''}
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/icono.png">
{FONTS}
<link rel="stylesheet" href="/assets/css/styles.css?v={_v('assets/css/styles.css')}">{extra_head}
</head>
<body{f' class="{classes}"' if classes else ''}>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header>
  <div class="wrap nav">
    <a class="brand" href="/" aria-label="PerPHect, inicio"><img class="logo-dark" src="/assets/logos/perphect-color.svg" alt="PerPHect · Redefining Business Strategy" width="210" height="72"><img class="logo-light" src="/assets/logos/perphect-blanco.svg" alt="" width="210" height="72"></a>
    <button class="burger" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu"><span></span></button>
    <nav class="menu" id="menu" aria-label="Principal">{menu}</nav>
  </div>
</header>
<main id="contenido">
{body.replace('¿', '<span class="sig">¿</span>')}
</main>
<footer>
  <div class="wrap">
    <div class="f-top">
      <div class="f-brand"><img src="/assets/logos/perphect-blanco.svg" alt="PerPHect · Redefining Business Strategy" width="220" height="75" loading="lazy"><p>Empresarios consultando a empresarios. Estrategia, gobierno corporativo y visión de largo plazo para dueños de empresa.</p>{SOCIAL}</div>
      <div><p class="fh">Servicios</p><ul>{svc_li}</ul></div>
      <div><p class="fh">PerPHect</p><ul><li><a href="/">Inicio</a></li><li><a href="/servicios">Servicios</a></li><li><a href="{LIBRO}">{LIBRO_T}</a></li><li><a href="/#contacto">Contacto</a></li><li><a href="{WA_LINK}" target="_blank" rel="noopener">WhatsApp {WA_DISPLAY}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
      <div><p class="fh">Oficinas</p><div class="addr"><div><b>Ciudad de México</b><p>{CDMX}</p></div><div><b>Dallas</b><p>{DAL}</p></div></div></div>
    </div>
    <div class="f-mid">
      <p class="cities">Ciudad de México · Dallas</p>
      <div class="member"><span>Miembro de</span><a href="https://www.theexogroup.com" target="_blank" rel="noopener" aria-label="EXO Group, 10 años"><img src="/assets/logos/exo-group-10-anos-blanco.svg" alt="EXO Group · 10 años" width="236" height="172" loading="lazy"></a></div>
    </div>
    <div class="f-bottom"><p>© <span id="yr">2026</span> PerPHect® | Redefining Business Strategy. Todos los derechos reservados.</p><nav aria-label="Legal"><a href="/aviso-de-privacidad">Aviso de privacidad</a><button type="button" data-cookie-settings>Configurar cookies</button></nav></div>
  </div>
</footer>
{wa}
<script src="/assets/js/main.js?v={_v('assets/js/main.js')}"></script>
<script src="/assets/js/cookies.js?v={_v('assets/js/cookies.js')}" defer></script>
</body>
</html>
'''
    open(ROOT + fname, 'w').write(html)


def foto(name, alt, w, h, eager=False):
    return f'<picture><source srcset="/assets/img/{name}.webp" type="image/webp"><img src="/assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}"{"" if eager else " loading=\"lazy\""} decoding="async"></picture>'


def ticks(items):
    return '<ul class="ticks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def acc(items, open_first=True):
    """items: (título, html del cuerpo)"""
    out = ''
    for i, (t, b) in enumerate(items, 1):
        out += f'<details{" open" if (i == 1 and open_first) else ""}><summary><span class="n">{i:02d}</span><h3>{t}</h3><span class="pm" aria-hidden="true"></span></summary><div class="body">{b}</div></details>'
    return f'<div class="acc rv">{out}</div>'


def outcomes(items):
    return '<div class="outcomes">' + ''.join(f'<div class="rv"><span class="n">{i:02d}</span><p>{t}</p></div>' for i, t in enumerate(items, 1)) + '</div>'


def svc_hero(idx, lead, photo=None):
    s = SERVICIOS[idx]
    if photo:
        bg = f'background-image:url(/assets/img/{photo}.jpg);background-image:image-set(url(/assets/img/{photo}.webp) type("image/webp"),url(/assets/img/{photo}.jpg) type("image/jpeg"))'
        icon = ''
    else:
        bg = 'background-image:url(/assets/img/marmol-negro.jpg)'
        icon = f'<div class="hero-icon" aria-hidden="true"><img src="/assets/img/servicios/{s[5]}.png" alt="" width="{s[6]}" height="{s[7]}"></div>'
    return f'''<section class="page-hero{' photo-hero' if photo else ''}">
  <div class="hero-bg" style='{bg}' aria-hidden="true"></div>
  <div class="wrap grid">
    <div>
      <p class="crumbs"><a href="/">Inicio</a><span>/</span><a href="/servicios">Servicios</a></p>
      <p class="eyebrow">Servicio {idx + 1:02d}</p>
      <h1>{s[2]}</h1>
      <p class="lead">{lead}</p>
    </div>
    {icon}
  </div>
</section>'''


def otros(idx):
    links = ''.join(f'<a href="{s[0]}"><small>Servicio {i + 1:02d}</small><b>{s[1]}</b></a>' for i, s in enumerate(SERVICIOS) if i != idx)
    return f'''<section class="sec-tight">
  <div class="wrap">
    <p class="eyebrow rv">Otros servicios</p>
    <div class="others rv">{links}</div>
  </div>
</section>'''


def cta_final(title, msg, bg='roca-2.jpg', extra=''):
    return f'''<section class="cta-final">
  <div class="hero-bg" style="background-image:url(/assets/img/{bg})" aria-hidden="true"></div>
  <div class="wrap grid">
    <div><p class="eyebrow rv">Siguiente paso</p><h2 class="rv">{title}</h2>{extra}</div>
    <div class="ctas rv"><a href="/#contacto" class="btn btn-gold">Agenda una conversación {ARR}</a><a href="{wa_link(msg)}" class="btn btn-line btn-wa" target="_blank" rel="noopener">{WA_SVG}WhatsApp</a></div>
  </div>
</section>'''


# ================= INICIO =================
FORM = f'''<form id="leadForm" class="form" novalidate>
        <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="field"><label for="nombre">Nombre <abbr title="Obligatorio">*</abbr></label><input id="nombre" name="nombre" type="text" autocomplete="name" maxlength="120" required><div class="msg">Escribe tu nombre.</div></div>
        <div class="field"><label for="email">Email <abbr title="Obligatorio">*</abbr></label><input id="email" name="email" type="email" autocomplete="email" maxlength="160" required><div class="msg">Escribe un email válido.</div></div>
        <div class="field"><label for="whatsapp">WhatsApp <abbr title="Obligatorio">*</abbr></label><input id="whatsapp" name="whatsapp" type="tel" autocomplete="tel" inputmode="tel" maxlength="25" placeholder="+52 55 1234 5678" required><div class="msg">Escribe tu número con lada (10 a 15 dígitos).</div></div>
        <div class="field"><label for="comentarios">¿En qué etapa está tu empresa?</label><textarea id="comentarios" name="comentarios" rows="2" maxlength="1500" placeholder="Opcional"></textarea></div>
        <div class="consents"><label class="consent" for="aceptaPrivacidad"><input id="aceptaPrivacidad" type="checkbox" required><span>He leído el <a href="/aviso-de-privacidad" target="_blank" rel="noopener">aviso de privacidad</a> y autorizo a PerPHect a usar mis datos para contactarme y atender esta solicitud. <abbr title="Obligatorio">*</abbr></span></label>
        <label class="consent" for="aceptaMarketing"><input id="aceptaMarketing" type="checkbox"><span>Autorizo recibir publicidad, novedades e invitaciones de PerPHect por correo electrónico y WhatsApp.</span></label></div>
        <div class="ts-box" id="perphect-turnstile"></div>
        <noscript><p class="fine">Para enviar este formulario activa JavaScript o escríbenos por <a href="{WA_LINK}">WhatsApp</a>.</p></noscript>
        <button type="submit" class="btn btn-ink">Enviar</button>
        <p class="feedback" id="formFeedback" role="status" aria-live="polite"></p>
        <p class="fine">Respondemos por correo o WhatsApp. No incluyas contraseñas, datos bancarios ni documentos confidenciales.</p>
      </form>'''

svc_rows = ''.join(f'''<a class="svc-row rv" href="{s[0]}"><span class="n">{i + 1:02d}</span><h3>{s[1]}</h3><p>{s[4]}</p><span class="go" aria-hidden="true">→</span></a>''' for i, s in enumerate(SERVICIOS))

page('index.html', 'PerPHect | Consejería estratégica para dueños de empresa',
     'Acompañamos a dueños de empresa a dejar la operación y dirigir con estrategia, gobierno corporativo y visión de largo plazo. Empresarios consultando a empresarios.',
     dark=True, extra_head='\n<link rel="preload" as="image" href="/assets/img/inicio-sala.webp" type="image/webp">' + TURNSTILE, body=f'''
<section class="hero hero-photo">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap">
    <p class="eyebrow">Consejería estratégica para dueños de empresa</p>
    <h1>La asesoría no es una persona. <em>Es un sistema.</em></h1>
    <p class="lead">Acompañamos a dueños de empresa a dejar la operación y dirigir con estrategia, gobierno corporativo y visión de largo plazo.</p>
    <div class="ctas"><a href="/servicios" class="btn btn-gold">Conoce los servicios {ARR}</a><a href="#contacto" class="btn btn-line">Agenda una conversación</a></div>
    <div class="hero-meta"><span>Ciudad de México · Dallas</span><span class="scroll-cue"><i aria-hidden="true"></i>Descubre PerPHect</span></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <p class="eyebrow rv">El Consejero PerPHect</p>
    <h2 class="statement rv">Somos <em>empresarios consultando a empresarios.</em> Hablamos desde la práctica, no desde la teoría.</h2>
    <div class="cols2" style="margin-top:64px">
      <p class="muted rv">Consultores con recetas predefinidas, coaches enfocados solo en la persona, consejeros que cumplen un rol más formal que real. Ninguno resuelve a fondo la transición de pasar de dueño a estratega, y de estratega a institucionalizador.</p>
      <p class="muted rv d1">Nuestra legitimidad viene de haber tomado decisiones bajo presión, asumido riesgos reales y sostenido el crecimiento en contextos cambiantes. Por eso transformamos la intención en estructura, y la estructura en resultados, con disciplina y velocidad.</p>
    </div>
    <div class="cols3 cols4">
      <div class="rv"><h3>Disciplina en la gobernanza</h3><p>Cada decisión se presenta, discute y aprueba bajo protocolos claros. Nada aislado, nada impulsivo.</p></div>
      <div class="rv d1"><h3>Estructura con propósito</h3><p>Convertimos la intuición del dueño en procesos, para que la organización trascienda a las personas.</p></div>
      <div class="rv d2"><h3>Independencia</h3><p>Autonomía, sin complacencias ni conflictos de interés, con una visión integral de largo plazo.</p></div>
      <div class="rv d3"><h3>Impacto medible</h3><p>Nos medimos por el valor creado, no por el tiempo invertido.</p></div>
    </div>
  </div>
</section>

<section class="sec ivory" id="servicios">
  <div class="wrap">
    <div class="split" style="align-items:end">
      <div><p class="eyebrow rv">Servicios</p><h2 class="rv">Cuatro formas de <em>acompañarte.</em></h2></div>
      <p class="lead rv">Desde un reto puntual hasta la institucionalización completa de tu empresa y tu patrimonio familiar.</p>
    </div>
    <div class="svc-list">{svc_rows}</div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    <div class="split" style="align-items:end">
      <div><p class="eyebrow rv">Innovación PerPHect</p><h2 class="rv">No depende de la voz de un consejero. <em>Depende de una comisión.</em></h2></div>
      <p class="lead rv">La Comisión de Análisis PerPHect es una estructura colegiada que analiza cada proyecto como un caso de estudio, para llegar a decisiones de alto impacto.</p>
    </div>
    <div class="photo photo-band rv">{foto('inicio-consejo', 'Sesión de trabajo colegiada alrededor de una mesa de consejo', 1344, 756)}</div>
    <div class="steps">
      <div class="rv"><span class="n">01</span><h3>Problema</h3><p>Identificamos con claridad el reto.</p></div>
      <div class="rv d1"><span class="n">02</span><h3>Oportunidad</h3><p>Reconocemos las áreas de crecimiento o mejora.</p></div>
      <div class="rv d2"><span class="n">03</span><h3>Acción</h3><p>Definimos la estrategia precisa.</p></div>
      <div class="rv d3"><span class="n">04</span><h3>Resultado</h3><p>Aseguramos la ejecución y medimos los logros.</p></div>
    </div>
    <p class="rv" style="margin-top:64px;max-width:720px">La comisión genera el consenso estratégico y una persona designada lo comunica y lo lleva a ejecución. Así obtienes resultados consistentes, sin importar quién comunique o ejecute.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">Estructura de acompañamiento</p><h2 class="rv">Un equipo que <em>escala</em> sin perder calidad.</h2></div>
    <div>
      <p class="lead rv">Una estructura clara que evita la dependencia de una sola persona, medida con un indicador propio de desempeño.</p>
      <div class="formula rv"><span class="eyebrow" style="margin:0">PerPHect Impact</span><p>Casos de éxito <i>×</i> Tamaño de la empresa <i>÷</i> Impacto generado en el cliente</p></div>
      <div class="levels">
        <div class="rv"><span class="n">01</span><div><h3>Consejero Senior</h3><p>La máxima figura de la firma. Consolida la visión estratégica global.</p></div></div>
        <div class="rv"><span class="n">02</span><div><h3>Consejero Junior</h3><p>Empresarios con experiencia comprobada que acompañan las decisiones críticas y lideran los proyectos clave.</p></div></div>
        <div class="rv"><span class="n">03</span><div><h3>Consultores y Analistas</h3><p>La base técnica: análisis, reportes e investigación que fortalecen la labor de los consejeros.</p></div></div>
      </div>
    </div>
  </div>
</section>

<section class="sec quote-photo">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap">
    <p class="quote-big rv">Desarrollo empresarial para el desarrollo económico, <em>para el desarrollo social.</em></p>
    <p class="quote-src rv">Nuestra filosofía</p>
  </div>
</section>

<section class="sec book-feature">
  <div class="wrap split">
    <div class="photo rv">{foto('libro-sillon', 'El libro El Dilema de la Dueñitud sobre un sillón', 769, 1024)}</div>
    <div>
      <p class="eyebrow rv">El libro</p>
      <h2 class="rv">El Dilema de la <em>Dueñitud.</em></h2>
      <p class="lead rv" style="margin-top:28px">¿Sientes que, como dueño, estás demasiado inmerso en la ejecución de tu empresa? Jaime Menéndez explica cómo graduarse de Dueño-CEO a Dueño-Presidente.</p>
      <div class="ctas rv" style="align-items:center">{compra()}<a class="link" href="{LIBRO}">Conoce el libro {ARR}</a></div>
    </div>
  </div>
</section>

<section class="sec ivory contact" id="contacto">
  <div class="wrap grid">
    <div>
      <p class="eyebrow rv">Contacto</p>
      <h2 class="rv">Hablemos de la <em>siguiente etapa</em> de tu empresa.</h2>
      <p class="lead rv" style="margin-top:28px">Cuéntanos brevemente dónde estás hoy. Te contactaremos para agendar una conversación.</p>
      <div class="offices rv">
        <div><span>WhatsApp</span><a href="{WA_LINK}" target="_blank" rel="noopener">{WA_DISPLAY}</a></div>
        <div><span>Correo</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
        <div><span>Ciudad de México</span><p>{CDMX}</p></div>
        <div><span>Dallas</span><p>{DAL}</p></div>
      </div>
    </div>
    <div class="rv">{FORM}</div>
  </div>
</section>''')


# ================= SERVICIOS (panorama) =================
cards = ''.join(f'''<a class="svc-card rv{" d1" if i % 2 else ""}" href="{s[0]}">
      <div class="top"><span class="n">{i + 1:02d}</span><img src="/assets/img/servicios/{s[5]}.png" alt="" width="{s[6]}" height="{s[7]}" loading="lazy"></div>
      <h2>{s[1]}</h2>
      <p>{s[3]}</p>
      <p class="for"><b>Ideal para:</b> {s[4][4:]}</p>
      <span class="link"><span>Ver servicio</span> {ARR}</span>
    </a>''' for i, s in enumerate(SERVICIOS))

page('servicios.html', 'Servicios | PerPHect',
     'Dueño CEO a Dueño Presidente, Estructura Corporativa, One On One y PHamily Office: cuatro formas de acompañar a dueños de empresa.',
     dark=True, body=f'''
<section class="page-hero">
  <div class="hero-bg" style="background-image:url(/assets/img/marmol-negro.jpg)" aria-hidden="true"></div>
  <div class="wrap">
    <p class="crumbs"><a href="/">Inicio</a><span>/</span>Servicios</p>
    <p class="eyebrow">Servicios</p>
    <h1>Cuatro formas de <em>acompañarte.</em></h1>
    <p class="lead">Elige el punto de partida: un reto puntual, la evolución de tu rol como dueño, la estructura de tus empresas o el patrimonio de tu familia.</p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="svc-cards" style="margin-top:0">{cards}</div>
  </div>
</section>

<section class="sec ivory">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">Por qué PerPHect</p><h2 class="rv">Preservar, crecer y <em>trascender.</em></h2></div>
    <div>
      <p class="lead rv">Acompañamos a dueños de empresa a preservar, crecer y trascender su patrimonio, ya sea en forma de empresa, liquidez u otros activos, mediante una estructura corporativa sólida, gobernanza efectiva y visión estratégica de largo plazo.</p>
      <div class="cols2" style="margin-top:56px">
        <div class="rv"><h3 style="margin-bottom:12px">Hablamos tu idioma</h3><p class="muted">Somos empresarios consultando a empresarios. Hemos vivido tus retos desde el mismo ángulo, por eso priorizamos lo que importa y diseñamos soluciones que funcionan en el mundo real.</p></div>
        <div class="rv d1"><h3 style="margin-bottom:12px">Agresividad positiva</h3><p class="muted">Vemos la oportunidad y no la dejamos pasar, siempre con justicia y diligencia. Nuestro compromiso es evitarte el costo de oportunidad.</p></div>
        <div class="rv"><h3 style="margin-bottom:12px">Gobernanza que funciona</h3><p class="muted">Gobierno corporativo robusto y funcional, que asegura decisiones estratégicas claras y ejecutables.</p></div>
        <div class="rv d1"><h3 style="margin-bottom:12px">Consejeros a la vanguardia</h3><p class="muted">Experiencia comprobada, independencia y objetividad para aportar valor e innovación.</p></div>
      </div>
    </div>
  </div>
</section>

{cta_final('¿No sabes por dónde <em>empezar?</em>', 'Hola, vi el sitio web de PerPHect y quiero saber qué servicio es para mí.', extra='<p class="lead rv" style="margin-top:24px">Cuéntanos tu situación y te recomendamos el punto de partida.</p>')}''')


# ---- 1. Dueño CEO a Dueño Presidente ----
page('dueno-ceo-a-dueno-presidente.html', 'Dueño CEO a Dueño Presidente | PerPHect',
     'Transformamos al Dueño-CEO, atrapado en la operación, en un Dueño-Presidente enfocado en la visión, el crecimiento y el legado, con la metodología GESFARO.',
     dark=True, body=svc_hero(0, 'La transformación de una empresa empieza con la evolución de su dueño. Te acompañamos a salir de la operación para enfocarte en la visión, el crecimiento y el legado.', photo='servicio-dueno-presidente') + f'''

<section class="sec">
  <div class="wrap">
    <p class="eyebrow rv">La transición</p>
    <h2 class="rv" style="max-width:900px">De <em>hacer</em>, a hacer que las cosas <em>sucedan.</em></h2>
    <div class="versus rv" style="margin-top:56px">
      <div class="from"><span class="tag">Hoy</span><h3>Dueño-CEO</h3><p>Dirige la operación diaria, apaga fuegos y vive inmerso en la ejecución. Las decisiones se toman desde la urgencia.</p></div>
      <div class="to"><span class="tag">Mañana</span><h3>Dueño-Presidente</h3><p>Define el rumbo, protege el patrimonio, abre mercados y construye una empresa preparada para trascender generaciones. Decide desde una posición de liderazgo.</p></div>
    </div>
  </div>
</section>

<section class="sec ivory">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">HapPHen</p><h2 class="rv">Estrategias <em>poco convencionales.</em></h2></div>
    <div>
      <p class="lead rv">Rompemos esquemas tradicionales para lograr resultados de forma vanguardista. No imponemos un molde rígido: diseñamos estrategias vivas, adaptadas al momento de tu empresa, a tu sector y a las oportunidades que detectamos.</p>
      <p class="muted rv" style="margin-top:28px">Trabajamos de la mano con el dueño y el equipo directivo para construir un plan que responda a la situación actual y anticipe escenarios futuros.</p>
      <p class="pull rv">Tras el diagnóstico, estructuramos los órganos de gobierno: ahí las ideas se transforman en estructura, y la estructura en resultados.</p>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">Metodología</p><h2 class="rv">GESFARO: <em>Gestionar, Facilitar y Robustecer.</em></h2><p class="rv" style="margin-top:28px">La columna vertebral del proceso. Los consejeros, sin ser responsables de la ejecución, aseguran que la estrategia se diseñe, se supervise y se ejecute alineada a la visión de largo plazo.</p></div>
    {acc([
        ('Asamblea de accionistas', ticks(['El órgano máximo de decisión: define directrices que rebasan las facultades del Consejo.', 'Aprueba reformas estatutarias, aumentos de capital, fusiones o adquisiciones.', 'Recibe los informes del Consejo y valida los grandes proyectos.'])),
        ('Consejo de Administración', ticks(['Representa a los accionistas, supervisa la gestión y toma las decisiones estratégicas.', 'Define misión, visión y objetivos de largo plazo.', 'Coordina a los comités y asegura que sus propuestas pasen por Presentación, Discusión y Aprobación (PDA).'])),
        ('Comités', ticks(['Diseñan la EPP (Estrategia, Política y Proceso) de cada departamento.', 'Analizan y estructuran las propuestas que se presentan al Consejo.', 'Trabajan con roles claros y seguimiento puntual de los acuerdos.'])),
        ('Direcciones de la empresa', ticks(['Responsables de la ejecución operativa.', 'Convierten la estrategia en acciones con objetivos medibles y tiempos definidos.', 'Reportan avances y resultados al Consejo.'])),
    ])}
  </div>
</section>

<section class="sec">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">El impacto</p><h2 class="rv">Lo que cambia cuando pasas de CEO a <em>Presidente.</em></h2></div>
    <div>
      {outcomes(['Sales de la operación y te concentras en la estrategia y el crecimiento de largo plazo.', 'La gobernanza se fortalece con roles y procesos claramente definidos.', 'Las decisiones estratégicas se respaldan con información precisa y análisis especializado.', 'La gestión se alinea con la visión y los objetivos de los órganos de gobierno.', 'La organización se prepara para una sucesión ordenada del liderazgo y del patrimonio.'])}
      <div class="card rv" style="margin-top:56px"><p class="eyebrow" style="margin-bottom:18px">Family Office</p><h3>Cuando la empresa es también patrimonio familiar</h3><p class="muted">En empresas familiares o con alto nivel patrimonial, la estructura de gobierno puede integrarse en un Family Office: planificación sucesoria, inversiones, optimización fiscal y coordinación de activos empresariales y personales.</p><p style="margin-top:24px"><a class="link" href="/phamily-office">Conoce PHamily Office {ARR}</a></p></div>
    </div>
  </div>
</section>

<section class="sec quote-photo">
  <div class="hero-bg" style='background-image:url(/assets/img/fondo-dueno-presidente.jpg);background-image:image-set(url(/assets/img/fondo-dueno-presidente.webp) type("image/webp"),url(/assets/img/fondo-dueno-presidente.jpg) type("image/jpeg"))' aria-hidden="true"></div>
  <div class="wrap"><p class="quote-big rv">Un liderazgo que no depende de una sola persona, sino de <em>un sistema sólido.</em></p></div>
</section>

{otros(0)}
{cta_final('¿Listo para dejar de <em>apagar fuegos?</em>', 'Hola, vi el sitio web de PerPHect y me interesa el servicio Dueño CEO a Dueño Presidente.')}''')


# ---- 2. Estructura Corporativa ----
def objetivo(diag, impl):
    return f'<span class="sub-h">Diagnóstico</span>{ticks(diag)}<span class="sub-h">Implementación</span>{ticks(impl)}'


page('estructura-corporativa.html', 'Estructura Corporativa | PerPHect',
     'Check up corporativo de cada entidad y sus vinculaciones para definir la estructura óptima: eficiencia, transparencia, cohesión y patrimonio protegido.',
     dark=True, body=svc_hero(1, 'Hacemos un check up corporativo de cada entidad y sus vinculaciones. A partir de ese análisis definimos la estructura óptima para garantizar eficiencia, transparencia y cohesión.', photo='servicio-estructura') + f'''

<section class="sec">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">Objetivos clave</p><h2 class="rv">Cuatro frentes, <em>un solo diseño.</em></h2><p class="muted rv" style="margin-top:24px">En cada frente primero diagnosticamos y después implementamos.</p></div>
    {acc([
        ('Patrimonial y de gobierno corporativo', objetivo(['Si la sociedad es de nueva creación o tiene trayectoria.', 'En qué etapa de desarrollo se encuentra.', 'La participación y responsabilidades de cada socio.'], ['Manual de buenas prácticas y protocolos de toma de decisiones.', 'Planes de sucesión del liderazgo y mecanismos claros de entrada o salida de socios.'])),
        ('Optimización integral de la organización', objetivo(['Las actividades económicas de la empresa.', 'La interacción entre unidades de negocio en operaciones, administración y comercial.', 'Los flujos financieros, para saber qué estructura corporativa se requiere.'], ['EPP: Estrategias, Políticas y Procesos de cada actividad económica.', 'La participación de la holding en las actividades económicas.'])),
        ('Gobernanza y toma de decisiones', objetivo(['Las entidades fiscales con las que opera cada actividad económica.', 'El patrimonio, para separarlo de las actividades económicas.'], ['Órganos de gobierno: asamblea, consejo y comités.', 'Estructura de holdings y empresas para blindar el patrimonio entre generaciones.', 'Protocolos para aprobar decisiones estratégicas y operativas.', 'Acuerdos entre accionistas que prevengan desacuerdos.', 'Políticas de comunicación interna y rendición de cuentas.', 'Calendario corporativo de seguimiento y evaluación.'])),
        ('Fiscal', objetivo(['Las políticas fiscales de las empresas.'], ['Cuántas entidades fiscales se necesitan para proteger el patrimonio y optimizar la carga fiscal.', 'Políticas y procesos para el manejo fiscal entre empresas, incluidos procesos de desinversión.'])),
    ])}
  </div>
</section>

<section class="sec dark quote-photo result-photo">
  <div class="hero-bg" style='background-image:url(/assets/img/fondo-estructura.jpg);background-image:image-set(url(/assets/img/fondo-estructura.webp) type("image/webp"),url(/assets/img/fondo-estructura.jpg) type("image/jpeg"))' aria-hidden="true"></div>
  <div class="wrap">
    <p class="eyebrow rv">Resultado final</p>
    <p class="statement rv">Un <em>Manual Estratégico de Gobernanza Corporativa</em> para tu empresa.</p>
    <div class="cols2" style="margin-top:56px">
      <p class="rv">Regula la distribución de recursos, las facultades, la toma de decisiones y la estrategia fiscal.</p>
      <p class="rv d1">Garantiza estabilidad, transparencia y crecimiento sostenible, tanto en sociedades familiares como entre socios sin parentesco.</p>
    </div>
  </div>
</section>

{otros(1)}
{cta_final('Pon en orden la <em>estructura</em> de tus empresas.', 'Hola, vi el sitio web de PerPHect y me interesa el servicio Estructura Corporativa.')}''')


# ---- 3. One On One ----
page('one-on-one.html', 'One On One | PerPHect',
     'Un servicio para empresarios que enfrentan un reto puntual y requieren una solución concreta en el corto plazo, con la metodología PerPHect.',
     dark=True, body=svc_hero(2, 'Para el empresario que enfrenta un reto puntual y necesita una solución concreta en el corto plazo, sin comprometerse todavía a un proceso de institucionalización completo.', photo='servicio-one-on-one') + f'''

<section class="sec">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">El servicio</p><h2 class="rv">Resolver hoy. <em>Preparar el mañana.</em></h2></div>
    <div>
      <p class="lead rv">One On One da una respuesta clara y estructurada a lo que el empresario pidió. No es una transformación integral: es resolver el problema inmediato con visión, experiencia y estrategia.</p>
      <p class="muted rv" style="margin-top:28px">Muchas buenas ideas se quedan en papel por falta de estructura. Con el respaldo de la Comisión de Análisis, convertimos la necesidad puntual en una acción definida, y la idea en ejecución.</p>
      <p class="muted rv" style="margin-top:20px">Trabajas junto a un consejero que realmente suma valor, de esos «más uno» que influyen en la toma de decisiones y en la confianza del empresario.</p>
      <p class="pull rv">El costo de oportunidad es un enemigo silencioso: drena valor cuando no se actúa a tiempo.</p>
    </div>
  </div>
</section>

<section class="sec ivory">
  <div class="wrap">
    <p class="eyebrow rv">Beneficios</p>
    <h2 class="rv">Lo que obtienes con <em>One On One.</em></h2>
    <div class="cols3" style="margin-top:64px">
      <div class="rv"><h3>Flexibilidad</h3><p>El acompañamiento se diseña a la medida de tu situación concreta.</p></div>
      <div class="rv d1"><h3>Método y respaldo</h3><p>Acceso a la metodología PerPHect y a la Comisión de Análisis.</p></div>
      <div class="rv d2"><h3>Problemas reales</h3><p>Atendemos exactamente el tema que originó la necesidad.</p></div>
      <div class="rv"><h3>Sin costo de oportunidad</h3><p>La oportunidad no se pierde por falta de acción.</p></div>
      <div class="rv d1"><h3>Un primer paso</h3><p>Conoces el valor de la estructura antes de comprometerte a un proceso mayor.</p></div>
    </div>
  </div>
</section>

<section class="sec quote-photo">
  <div class="hero-bg" style='background-image:url(/assets/img/fondo-one-on-one.jpg);background-image:image-set(url(/assets/img/fondo-one-on-one.webp) type("image/webp"),url(/assets/img/fondo-one-on-one.jpg) type("image/jpeg"))' aria-hidden="true"></div>
  <div class="wrap"><p class="quote-big rv">Un acompañamiento estratégico que responde al presente y <em>abre camino al mañana.</em></p></div>
</section>

{otros(2)}
{cta_final('Cuéntanos el <em>reto</em> que no puede esperar.', 'Hola, vi el sitio web de PerPHect y me interesa el servicio One On One.')}''')


# ---- 4. PHamily Office ----
page('phamily-office.html', 'PHamily Office | PerPHect',
     'Un Family Office gestiona de forma integral el patrimonio de un grupo familiar. En PerPHect proponemos continuar, incrementar y rediseñar la creación de riqueza.',
     dark=True, body=svc_hero(3, 'Una figura dedicada a gestionar de forma integral el patrimonio de un grupo familiar: inversiones financieras, inmobiliarias y empresariales, sucesión y planificación global.', photo='servicio-phamily') + f'''

<section class="sec">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">Family Office</p><h2 class="rv">Orden, estructura y <em>administración.</em></h2></div>
    <div>
      <p class="lead rv">En el devenir de una familia empresaria se generan excedentes de liquidez y activos que, con el tiempo, adquieren un tamaño considerable. Un Family Office permite gestionarlos de manera profesional.</p>
      <div class="card rv" style="margin-top:48px"><p class="eyebrow" style="margin-bottom:18px">¿Cuál es el patrimonio mínimo?</p><p class="muted">Lo fundamental no es la cantidad inicial, sino la filosofía de orden, estructura y administración para proteger, gestionar e incrementar el patrimonio familiar. No se trata solo de acumular activos, sino de instaurar desde el inicio un sistema que asegure continuidad y crecimiento.</p></div>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap">
    <div class="split" style="align-items:end">
      <div><p class="eyebrow rv">Capitales centrales</p><h2 class="rv">Tres capitales, <em>un patrimonio.</em></h2></div>
      <p class="lead rv">Cada integrante del Family Office aporta valor en alguno de los tres capitales centrales. Su combinación fortalece la preservación y la evolución del patrimonio.</p>
    </div>
    <div class="triad">
      <div class="rv"><img src="/assets/img/servicios/icon-capital-intelectual.png" alt="" width="249" height="249" loading="lazy"><h3>Capital intelectual</h3></div>
      <div class="rv d1"><img src="/assets/img/servicios/icon-capital-relacional.png" alt="" width="249" height="249" loading="lazy"><h3>Capital relacional</h3></div>
      <div class="rv d2"><img src="/assets/img/servicios/icon-capital-economico.png" alt="" width="249" height="249" loading="lazy"><h3>Capital económico</h3></div>
    </div>
  </div>
</section>

<section class="sec quote-photo">
  <div class="hero-bg" style='background-image:url(/assets/img/fondo-phamily.jpg);background-image:image-set(url(/assets/img/fondo-phamily.webp) type("image/webp"),url(/assets/img/fondo-phamily.jpg) type("image/jpeg"))' aria-hidden="true"></div>
  <div class="wrap"><p class="quote-big rv">Proteger, preservar y <em>hacer crecer</em> el patrimonio familiar.</p><p class="quote-src rv">Filosofía central</p></div>
</section>

<section class="sec">
  <div class="wrap side">
    <div class="sticky"><p class="eyebrow rv">Enfoque PerPHect</p><h2 class="rv">Más allá de <em>preservar.</em></h2></div>
    <div>
      <p class="lead rv">Ampliamos la visión tradicional del Family Office: no solo preservar el patrimonio, sino impulsar a la familia hacia nuevas oportunidades de inversión y expansión.</p>
      <div class="flow rv" aria-label="Continuar, incrementar y rediseñar la creación de riqueza"><span>Continuar</span><i aria-hidden="true"></i><span>Incrementar</span><i aria-hidden="true"></i><span>Rediseñar la creación de riqueza</span></div>
      <div class="card rv" style="margin-top:56px"><p class="eyebrow" style="margin-bottom:18px">PAP</p><h3>Planeación Activa Patrimonial</h3><p class="muted">Estructura, profesionalización y visión estratégica para crear y expandir la riqueza entre generaciones. Un modelo que acompaña la filosofía central del Family Office.</p></div>
    </div>
  </div>
</section>

{otros(3)}
{cta_final('Diseñemos el futuro de tu <em>patrimonio familiar.</em>', 'Hola, vi el sitio web de PerPHect y me interesa el servicio PHamily Office.')}''')


# ================= EL DILEMA DE LA DUEÑITUD =================
page('el-dilema-de-la-duenitud.html', 'El Dilema de la Dueñitud | Jaime Menéndez',
     '«Dueñitud» aborda el principal reto de los fundadores de PYMES: la incapacidad para delegar y soltar el control. De Dueño CEO a Dueño Presidente.',
     dark=True, og_img='og-libro.jpg', og_alt='El Dilema de la Dueñitud', body=f'''
<section class="book-hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap">
    <div class="txt">
      <p class="eyebrow">Un libro de Jaime Menéndez</p>
      <h1>El Dilema de la <em>Dueñitud</em></h1>
      <p class="sub">Dueño CEO a Dueño Presidente</p>
      <div class="ctas">{compra()}<a class="link" href="#libro" style="color:#fff">Conoce el libro ↓</a></div>
    </div>
  </div>
</section>

<section class="sec" id="libro">
  <div class="wrap split">
    <div class="photo tall rv">{foto('libro-sillon', 'El libro El Dilema de la Dueñitud sobre un sillón', 769, 1024)}</div>
    <div>
      <p class="book-q rv">¿Eres empresario y te ha pasado que estás en una reunión de la cual debes salir para resolver problemas operativos?</p>
      <p class="book-q rv">¿Sientes que, como dueño, estás demasiado inmerso en la ejecución de tu empresa?</p>
    </div>
  </div>
</section>

<section class="sec ivory">
  <div class="wrap split">
    <div>
      <p class="eyebrow rv">El libro</p>
      <h2 class="rv">El mayor reto del fundador: <em>soltar el control.</em></h2>
      <p class="lead rv" style="margin-top:28px">«Dueñitud» es un libro esencial que aborda el principal reto de los fundadores de PYMES: la incapacidad para delegar y soltar el control.</p>
      <p class="muted rv" style="margin-top:20px">Este apego a la operación lleva al estancamiento y, en muchos casos, al fracaso de las empresas. Paradójicamente, el propio Dueño-CEO se convierte en la mayor amenaza para su negocio.</p>
    </div>
    <div class="photo rv" style="aspect-ratio:768/837">{foto('libro-portada', 'Portada del libro El Dilema de la Dueñitud', 768, 837)}</div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap split">
    <div class="photo tall rv">{foto('libro-pila', 'Ejemplares del libro El Dilema de la Dueñitud', 769, 1024)}</div>
    <div>
      <p class="eyebrow rv">La transición</p>
      <h2 class="rv">De Dueño-CEO a <em>Dueño-Presidente.</em></h2>
      <p class="rv" style="margin-top:28px">El libro invita a los empresarios a graduarse de Dueño-CEO a Dueño-Presidente: un rol donde el dueño deja de ser el «apagafuegos» y el principal ejecutor para enfocarse en la estrategia y la visión de largo plazo.</p>
      <p class="rv">Para lograrlo, Jaime Menéndez propone implementar un Consejo de Administración que facilite, gestione y fortalezca las decisiones estratégicas mediante la metodología GESFARO.</p>
      <p class="rv" style="margin-top:32px"><a class="link" href="/dueno-ceo-a-dueno-presidente">Conoce el servicio Dueño CEO a Dueño Presidente {ARR}</a></p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap split">
    <div>
      <p class="eyebrow rv">La historia de Nicolás</p>
      <h2 class="rv">Más que un manual, <em>un nuevo paradigma.</em></h2>
      <p class="muted rv" style="margin-top:28px">A través de historias de empresarios como Nicolás, el libro ilustra cómo esta transformación libera al dueño de la trampa de tener que asegurar, él solo, la supervivencia y el éxito de la empresa a largo plazo.</p>
      <p class="pull rv">Una invitación a abrazar un liderazgo que garantiza no solo la supervivencia de la empresa, sino su prosperidad y crecimiento.</p>
    </div>
    <div class="photo tall rv">{foto('libro-mesa', 'El libro El Dilema de la Dueñitud sobre una mesa', 769, 1024)}</div>
  </div>
</section>

<section class="cta-final">
  <div class="hero-bg" style="background-image:url(/assets/img/roca-2.jpg)" aria-hidden="true"></div>
  <div class="wrap grid">
    <div><p class="eyebrow rv">Disponible ahora</p><h2 class="rv">El Dilema de la <em>Dueñitud.</em></h2></div>
    <div class="ctas rv">{compra()}</div>
  </div>
</section>''')


# ================= 404 =================
page('404.html', 'Página no encontrada | PerPHect', 'La página que buscas no existe.', f'''
<section class="hero err404">
  <div class="hero-bg" style="background-image:url(/assets/img/roca.jpg)" aria-hidden="true"></div>
  <div class="wrap">
    <p class="eyebrow">Error 404</p>
    <h1>Esta página <em>no existe.</em></h1>
    <p class="lead">Cambió de lugar o ya no está disponible.</p>
    <div class="ctas"><a href="/" class="btn btn-gold">Volver al inicio {ARR}</a><a href="/servicios" class="btn btn-line">Ver servicios</a></div>
  </div>
</section>''', dark=True, noindex=True)


# ================= AVISO =================
page('aviso-de-privacidad.html', 'Aviso de privacidad | PerPHect', 'Aviso de privacidad y política de cookies de PerPHect.', f'''
<section class="simple-head">
  <div class="wrap"><p class="eyebrow">Legal</p><h1>Aviso de <em>privacidad</em></h1><p class="lead" style="margin-top:24px">Tratamiento de datos personales y uso de cookies en perphect.com.</p></div>
</section>
<section class="sec-tight">
  <div class="wrap legal">
    <p><b>Responsable:</b> PerPHect® | Redefining Business Strategy<br><b>Sitio web:</b> <a href="https://perphect.com/">https://perphect.com/</a><br><b>Correo de contacto:</b> <a href="mailto:{EMAIL}">{EMAIL}</a><br><b>Domicilio en México:</b> {CDMX.replace('<br>', ' ')}.<br><b>Domicilio en Estados Unidos:</b> {DAL.replace('<br>', ' ')}.</p>
    <p class="notice">El aviso de privacidad integral se publicará en esta página. Mientras tanto, los datos que nos compartes a través del formulario se usan únicamente para contactarte y atender tu solicitud.</p>
    <h2 id="comunicaciones">Comunicaciones comerciales</h2>
    <p>PerPHect® envía comunicaciones como parte de sus actividades de información empresarial y comunicación comercial, solo a quienes lo autorizan.</p>
    <p>Si deseas dejar de recibir nuestras comunicaciones promocionales, puedes cancelar tu suscripción mediante el enlace correspondiente en cada mensaje o solicitarlo a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    <h2 id="cookies">Cookies y tecnologías similares</h2>
    <p>Usamos tecnologías necesarias para la seguridad del sitio y del formulario. Solo con tu autorización activaremos herramientas de analítica y publicidad.</p>
    <table><thead><tr><th>Tipo</th><th>Finalidad</th><th>¿Requiere autorización?</th></tr></thead><tbody>
      <tr><td>Necesarias</td><td>Seguridad del sitio, protección del formulario contra bots (Cloudflare Turnstile) y guardado de tus preferencias.</td><td>No</td></tr>
      <tr><td>Analítica y publicidad</td><td>Estadísticas de navegación y medición de campañas (por ejemplo, Google Analytics o Meta Pixel cuando estén habilitados).</td><td>Sí</td></tr>
    </tbody></table>
    <p style="margin-top:40px"><button type="button" class="btn btn-ink" data-cookie-settings>Configurar cookies</button></p>
  </div>
</section>''')


# ================= GRACIAS =================
page('gracias.html', 'Gracias | PerPHect', 'Recibimos tu solicitud.', f'''
<section class="hero">
  <div class="hero-bg" style="background-image:url(/assets/img/roca-2.jpg)" aria-hidden="true"></div>
  <div class="wrap">
    <p class="eyebrow">Solicitud recibida</p>
    <h1>Gracias. <em>Hablamos pronto.</em></h1>
    <p class="lead">Nos pondremos en contacto contigo por correo electrónico o WhatsApp.</p>
    <div class="ctas"><a href="/" class="btn btn-gold">Volver al inicio {ARR}</a><a href="{LIBRO}" class="btn btn-line">Conoce el libro</a></div>
  </div>
</section>''', dark=True, noindex=True)

# Redirecciones y sitemap
if os.path.exists(ROOT + 'libro.html'):
    os.remove(ROOT + 'libro.html')
open(ROOT + '_redirects', 'w').write(f'/libro {LIBRO} 301\n/libro.html {LIBRO} 301\n/aviso-privacidad /aviso-de-privacidad 301\n/aviso-privacidad.html /aviso-de-privacidad 301\n/docs/* / 302\n/tools/* / 302\n/CLAUDE.md / 302\n')
if os.path.exists(ROOT + 'aviso-privacidad.html'):
    os.remove(ROOT + 'aviso-privacidad.html')
pages = ['index.html', 'servicios.html'] + [s[0].lstrip('/') + '.html' for s in SERVICIOS] + ['el-dilema-de-la-duenitud.html', 'aviso-de-privacidad.html']
open(ROOT + 'sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{url(p)}</loc></url>\n' for p in pages) + '</urlset>\n')
print('ok')
