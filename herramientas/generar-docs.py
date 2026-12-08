#!/usr/bin/env python3
"""Genera el manual de PinDesk (pindesk/docs/) desde Markdown, con Python estándar.

Uso (desde la raíz del sitio):
    python3 -I herramientas/generar-docs.py

Qué hace:
  1. Lee pindesk/config.js (el único sitio de datos). Si existe herramientas/_manual/apps-conectadas.json,
     reescribe la lista de apps de config.js desde ese archivo.
  2. Dibuja herramientas/_manual/diagramas/apps-conectadas.svg desde config (no se desactualiza).
  3. Por cada plataforma de config: lee herramientas/_manual/<plataforma>/ (indice.md + una .md por página);
     si aún no existe, usa los ejemplos de herramientas/_manual-ejemplo/<plataforma>/.
  4. Escribe pindesk/docs/<plataforma>/<pagina>.html, pindesk/docs/index.html, el índice de búsqueda
     pindesk/docs/busqueda.js, sitemap.xml y robots.txt.
Avisa por stderr de enlaces, imágenes, vídeos y diagramas que no encuentra.
"""
import hashlib
import math
import html
import json
import os
import re
import shutil
import sys
import unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERR = os.path.join(RAIZ, 'herramientas')
MANUAL = os.path.join(HERR, '_manual')
EJEMPLO = os.path.join(HERR, '_manual-ejemplo')
DIAGRAMAS = os.path.join(MANUAL, 'diagramas')
CONFIG = os.path.join(RAIZ, 'pindesk', 'config.js')
SALIDA = os.path.join(RAIZ, 'pindesk', 'docs')
SITIO = 'https://mairumax.me'

AVISOS = []


def aviso(msg):
    AVISOS.append(msg)
    print('AVISO: ' + msg, file=sys.stderr)


def leer(ruta):
    with open(ruta, encoding='utf-8') as f:
        return f.read()


def escribir(ruta, texto):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    if os.path.exists(ruta) and leer(ruta) == texto:
        return
    with open(ruta, 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)


def esc(s):
    return html.escape(str(s), quote=True)


def slug(texto):
    t = unicodedata.normalize('NFKD', texto)
    t = ''.join(c for c in t if not unicodedata.combining(c)).lower()
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t or 'seccion'


def texto_busqueda(h):
    h = re.sub(r'<svg.*?</svg>', ' ', h, flags=re.S)
    h = re.sub(r'<a class="ancla"[^>]*>#</a>', '', h)
    h = re.sub(r'<figure class="(hueco|diagrama).*?</figure>', ' ', h, flags=re.S)
    return texto_plano(h)


def texto_plano(h):
    t = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


# ---------------------------------------------------------------- config.js
MARCA_INI, MARCA_FIN = '/*DATOS:INICIO*/', '/*DATOS:FIN*/'


def leer_config():
    js = leer(CONFIG)
    a, b = js.index(MARCA_INI) + len(MARCA_INI), js.index(MARCA_FIN)
    return js, json.loads(js[a:b])


def guardar_config(js, datos):
    a, b = js.index(MARCA_INI) + len(MARCA_INI), js.index(MARCA_FIN)
    nuevo = js[:a] + json.dumps(datos, ensure_ascii=False, indent=2) + js[b:]
    escribir(CONFIG, nuevo)


ICONO_POR_PALABRA = [
    ('escan', 'escaner'), ('editor', 'editor'), ('calcul', 'calculadora'), ('letra', 'letras'),
    ('lectura', 'lectura'), ('plugin', 'plugin'), ('flow', 'buscador'), ('anki', 'tarjetas'),
    ('agent', 'agente'), ('file', 'archivos'), ('archivo', 'archivos'), ('cita', 'citas'),
]


def primero(d, *claves, defecto=None):
    for c in claves:
        if c in d and d[c] not in (None, ''):
            return d[c]
    return defecto


def importar_apps(datos):
    """Si el agente del manual dejó apps-conectadas.json, manda sobre la lista de config.js."""
    ruta = os.path.join(MANUAL, 'apps-conectadas.json')
    if not os.path.exists(ruta):
        return False
    try:
        bruto = json.loads(leer(ruta))
    except ValueError as e:
        aviso('apps-conectadas.json no es JSON válido (%s); se mantiene config.js' % e)
        return False
    lista = bruto.get('apps', bruto) if isinstance(bruto, dict) else bruto
    if not isinstance(lista, list) or not lista:
        aviso('apps-conectadas.json no trae una lista de apps; se mantiene config.js')
        return False
    previas = {a['id']: a for a in datos.get('apps', [])}
    apps = []
    for i, a in enumerate(lista):
        nombre = primero(a, 'nombre', 'name', defecto='App %d' % (i + 1))
        ident = primero(a, 'id', defecto=slug(nombre))
        prev = previas.get(ident, {})
        estado = str(primero(a, 'estado', defecto='')).lower()
        privado = bool(primero(a, 'privado', defecto=False))
        repo = primero(a, 'repo_url', 'repo', 'url', 'repositorio')
        if isinstance(a.get('repo_publico'), str):
            repo = repo or a['repo_publico']
        elif 'repo_publico' in a and repo and a['repo_publico'] is not True:
            privado = True  # repo conocido, pero privado o sin confirmar que sea público: sin enlace
        if repo and not str(repo).startswith('http'):
            repo = 'https://github.com/1xmanMAX/' + str(repo).strip('/')
        icono = primero(a, 'icono', defecto=prev.get('icono'))
        if not icono:
            low = (ident + ' ' + nombre).lower()
            icono = next((v for k, v in ICONO_POR_PALABRA if k in low), 'generico')
        apps.append({
            'id': ident,
            'nombre': nombre,
            'icono': icono,
            'repo': None if privado else (repo or None),
            'privado': privado,
            'en_integracion': bool(primero(a, 'en_integracion', defecto=False)) or 'integraci' in estado,
            'orbita': int(primero(a, 'orbita', defecto=prev.get('orbita', 1 if i % 2 == 0 else 2))),
            'que_hace': primero(a, 'que_hace', 'descripcion_corta', 'descripcion', 'description', defecto=prev.get('que_hace', '')),
            'integracion': primero(a, 'integracion', 'como_se_integra', 'conexion', defecto=prev.get('integracion', '')),
        })
    if apps != datos.get('apps'):
        datos['apps'] = apps
        return True
    return False


# ---------------------------------------------------------------- diagrama de apps (desde config)
def diagrama_apps(apps):
    w, h = 880, 520
    cx, cy = w / 2, h / 2 + 6
    partes = []
    n = max(len(apps), 1)
    for i, a in enumerate(apps):
        ang = -3.14159 / 2 + 2 * 3.14159 * i / n
        rx, ry = 330, 196
        x, y = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
        raya = ' stroke-dasharray="6 6"' if a.get('en_integracion') else ''
        partes.append('<line class="d-acc" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke-width="2"%s/>' % (cx, cy, x, y, raya))
    for i, a in enumerate(apps):
        ang = -3.14159 / 2 + 2 * 3.14159 * i / n
        rx, ry = 330, 196
        x, y = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
        integra = a.get('en_integracion')
        nombre = a['nombre']
        ancho = max(118, 8.2 * len(nombre) + 30)
        clase = 'd-box' if not integra else 'd-box d-dash'
        sub = 'En integración' if integra else ('Repositorio privado' if a.get('privado') else ('Repositorio próximamente' if not a.get('repo') else 'Conectada'))
        partes.append('<g><rect class="%s" x="%.1f" y="%.1f" width="%.1f" height="48" rx="12"%s/>'
                      '<text class="d-t" x="%.1f" y="%.1f" text-anchor="middle" font-size="15" font-weight="600">%s</text>'
                      '<text class="d-t2" x="%.1f" y="%.1f" text-anchor="middle" font-size="11.5">%s</text></g>' % (
                          clase, x - ancho / 2, y - 24, ancho, ' stroke-dasharray="6 5"' if integra else '',
                          x, y - 3, esc(nombre), x, y + 14, esc(sub)))
    centro = ('<circle cx="%.1f" cy="%.1f" r="74" fill="url(#dapps-g)" opacity=".18"/>'
              '<circle cx="%.1f" cy="%.1f" r="54" fill="url(#dapps-g)"/>'
              '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="21" font-weight="700" fill="#fff">PinDesk</text>' % (cx, cy, cx, cy, cx, cy + 7))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-labelledby="dapps-t" class="dg" font-family="Barlow, system-ui, sans-serif">\n'
            '<title id="dapps-t">PinDesk en el centro, unida a las apps conectadas; las que están en integración, con línea discontinua</title>\n'
            '<!-- Generado por herramientas/generar-docs.py desde pindesk/config.js: no editar a mano. -->\n'
            '%s\n<defs><linearGradient id="dapps-g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#19D3F5"/><stop offset=".5" stop-color="#2F5BFF"/><stop offset="1" stop-color="#8A2BFF"/></linearGradient></defs>\n'
            '<rect class="d-bg" width="%d" height="%d" rx="20"/>\n%s\n%s\n</svg>\n') % (w, h, ESTILO_SVG, w, h, '\n'.join(partes), centro)


# Estilo de los diagramas para verlos sueltos (claro y oscuro). Al insertarlos en el manual se quita y
# manda docs.css, que sigue también el botón de tema.
ESTILO_SVG = ('<style>.dg{--bg:#F6F8FD;--box:#FFFFFF;--line:#C9D2E6;--t:#0F1733;--t2:#55607A;--acc:#2F5BFF;--ok:#14804F;--no:#B4451F;--soft:#E8EEFF}'
              '@media (prefers-color-scheme:dark){.dg{--bg:#0B1126;--box:#121B3A;--line:#2B3868;--t:#E9EDFF;--t2:#A3ADCB;--acc:#8EA6FF;--ok:#5EDB9E;--no:#FF9C7A;--soft:#18224A}}'
              '.dg .d-bg{fill:var(--bg)}.dg .d-box{fill:var(--box);stroke:var(--line);stroke-width:1.5}.dg .d-soft{fill:var(--soft)}'
              '.dg .d-t{fill:var(--t)}.dg .d-t2{fill:var(--t2)}.dg .d-acc{stroke:var(--acc);fill:none}.dg .d-accf{fill:var(--acc)}'
              '.dg .d-line{stroke:var(--line);fill:none}.dg .d-ok{fill:var(--ok)}.dg .d-no{fill:var(--no)}.dg .d-oks{stroke:var(--ok);fill:none}.dg .d-nos{stroke:var(--no);fill:none}</style>')


# ---------------------------------------------------------------- Markdown propio
TECLAS = {'ctrl', 'control', 'alt', 'altgr', 'mayús', 'mayus', 'shift', 'tab', 'esc', 'enter', 'intro', 'espacio', 'space',
          'supr', 'del', 'retroceso', 'inicio', 'fin', 'repág', 'avpág', 'win', 'cmd', 'opción', 'opcion', 'option', 'fn',
          'cmd', '↑', '↓', '←', '→', 'impr', 'imppant', 'printscreen', 'insert', 'bloqmayús'}
RE_TECLA = re.compile(r'^(F\d{1,2}|[A-Z0-9]|[⌘⌥⌃⇧]+[A-Z0-9]?|[⌘⌥⌃⇧]+F\d{1,2}|[+\-=/.,;]|Re ?Pág|Av ?Pág)$')
RE_MARCA = re.compile(r'\((captura|vídeo|video):\s*([^()]*(?:\([^()]*\)[^()]*)*)\)', re.I)
RE_CALLOUT = re.compile(r'^\[!(TIP|NOTE|WARNING|IMPORTANT|CAUTION|INFO)\]\s*', re.I)
RE_NEGRITA_CALLOUT = re.compile(r'^\*\*(Consejo|Nota|Importante|Atención|Atencion|Cuidado|Aviso|Truco|Ojo)(:?)\*\*:?\s*', re.I)
TIPOS = {'tip': 'consejo', 'consejo': 'consejo', 'truco': 'consejo', 'note': 'nota', 'nota': 'nota', 'info': 'nota',
         'warning': 'aviso', 'caution': 'aviso', 'aviso': 'aviso', 'atención': 'aviso', 'atencion': 'aviso', 'cuidado': 'aviso',
         'ojo': 'aviso', 'important': 'importante', 'importante': 'importante', 'situacion': 'situacion'}
TITULOS = {'consejo': 'Consejo', 'nota': 'Nota', 'aviso': 'Atención', 'importante': 'Importante', 'situacion': 'Situación real'}
ICONOS_AVISO = {
    'consejo': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    'nota': '<circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v5h1"/>',
    'aviso': '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
    'importante': '<path d="M12 2 2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5M2 12l10 5 10-5"/>',
    'situacion': '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.8-3.6 3.6-5.5 7-5.5s6.2 1.9 7 5.5"/>',
}


def es_teclas(codigo):
    fichas = [t for t in re.split(r'\s*\+\s*|\s+', codigo.strip()) if t]
    if not fichas or len(fichas) > 5:
        return None
    for t in fichas:
        if t.lower() not in TECLAS and not RE_TECLA.match(t):
            return None
    return fichas


class Pagina:
    """Contexto de conversión de una página: dónde está, qué enlaces existen y qué se va juntando."""

    def __init__(self, plat, nombre, dir_fuente, dir_salida, paginas_existentes, todas):
        self.plat, self.nombre = plat, nombre
        self.dir_fuente, self.dir_salida = dir_fuente, dir_salida
        self.existentes = paginas_existentes  # nombres .md de la plataforma
        self.todas = todas  # {plat: set(nombres .md)}
        self.ids = set()
        self.toc = []
        self.tutorial = nombre == 'tutorial-rapido.md'
        self.diagramas = []
        self.escenas = []

    def id_unico(self, texto):
        base = slug(texto)
        s, i = base, 2
        while s in self.ids:
            s = '%s-%d' % (base, i)
            i += 1
        self.ids.add(s)
        return s


MEDIOS = os.path.join(RAIZ, 'pindesk', 'medios')
_MANIFIESTO = None


def manifiesto():
    """pindesk/medios/medios.json: {ruta relativa a medios/: [ancho, alto]} (lo escribe el procesado de las capturas)."""
    global _MANIFIESTO
    if _MANIFIESTO is None:
        ruta = os.path.join(MEDIOS, 'medios.json')
        _MANIFIESTO = json.loads(leer(ruta)) if os.path.isfile(ruta) else {}
    return _MANIFIESTO


def medio_tema(ctx, relativa):
    """La ruta (desde la página) de un medio de pindesk/medios/ y sus medidas, o None si no existe."""
    if not os.path.isfile(os.path.join(MEDIOS, relativa)):
        return None
    return '../../medios/' + relativa, manifiesto().get(relativa)


def foto_tema(ctx, spec, alt):
    """`foto:<escena>/<NNN>`: la captura con marco de teléfono, de día y de noche (se ve la del tema elegido)."""
    escena, _, num = spec.partition('/')
    plat = ctx.plat or 'android'
    partes = []
    for tema in ('dia', 'noche'):
        m = medio_tema(ctx, '%s/%s/%s-%s-%s.webp' % (plat, escena, escena, num, tema))
        if m:
            src, medidas = m
            wh = ' width="%d" height="%d"' % tuple(medidas) if medidas else ''
            partes.append('<img class="tema-%s" src="%s" alt="%s"%s loading="lazy" decoding="async">' % (tema, esc(src), esc(alt), wh))
    if not partes:
        aviso('%s/%s: captura que no existe: %s' % (ctx.plat, ctx.nombre, spec))
        return marcador('captura', alt or spec)
    if len(partes) == 1:
        partes[0] = re.sub(r' class="tema-\w+"', '', partes[0])
    return '<span class="foto-tel">%s</span>' % ''.join(partes)


def escena_video(ctx, nombre, cuerpo):
    """Bloque ```escena <nombre>```: el vídeo corto de la escena dentro de un teléfono (marco en CSS), con póster.
    Líneas del cuerpo: `alt: …` (lo que se ve, para lectores de pantalla) y `pie: …` (el pie, opcional)."""
    datos = {}
    for l in cuerpo:
        k, _, v = l.partition(':')
        if v:
            datos[k.strip().lower()] = v.strip()
    plat = ctx.plat or 'android'
    base = '%s/%s/%s' % (plat, nombre, nombre)
    dia = {ext: medio_tema(ctx, '%s-dia.%s' % (base, ext)) for ext in ('webm', 'mp4')}
    noche = {ext: medio_tema(ctx, '%s-noche.%s' % (base, ext)) for ext in ('webm', 'mp4')}
    poster = medio_tema(ctx, '%s-dia-poster.webp' % base)
    poster_n = medio_tema(ctx, '%s-noche-poster.webp' % base)
    if not dia['mp4'] or not poster:
        aviso('%s/%s: escena sin vídeo: %s' % (ctx.plat, ctx.nombre, nombre))
        return marcador('vídeo', datos.get('alt', nombre))
    medidas = poster[1] or [432, 936]
    alt = datos.get('alt', '')
    fuentes = ''
    for ext, tipo in (('webm', 'video/webm'), ('mp4', 'video/mp4')):
        if dia[ext]:
            fuentes += '<source src="%s" type="%s"%s>' % (esc(dia[ext][0]), tipo, ' data-noche="%s"' % esc(noche[ext][0]) if noche[ext] else '')
    pie = datos.get('pie')
    ctx.escenas.append(nombre)
    return ('<figure class="escena"><div class="telefono"><video autoplay muted loop playsinline preload="metadata" width="%d" height="%d" '
            'poster="%s"%s aria-label="%s">%s</video></div>%s</figure>') % (
        medidas[0], medidas[1], esc(poster[0]), ' data-poster-noche="%s"' % esc(poster_n[0]) if poster_n else '', esc(alt), fuentes,
        '<figcaption>%s</figcaption>' % en_linea(ctx, pie) if pie else '')


def en_accion(plat, prefijo_medios, prefijo_paginas, nivel=2):
    """«Mírala en acción»: los vídeos destacados de herramientas/_manual/<plat>/en-accion.json
    ([{"escena", "titulo", "texto", "pagina"}]), cada uno con su página. '' si no hay."""
    ruta = os.path.join(MANUAL, plat, 'en-accion.json')
    if not os.path.isfile(ruta):
        return ''
    items = []
    for e in json.loads(leer(ruta)):
        base = '%s/%s/%s' % (plat, e['escena'], e['escena'])
        if not os.path.isfile(os.path.join(MEDIOS, base + '-dia.mp4')):
            aviso('%s/en-accion.json: escena sin vídeo: %s' % (plat, e['escena']))
            continue
        med = manifiesto().get(base + '-dia-poster.webp') or [432, 936]
        fuentes = ''
        for ext, tipo in (('webm', 'video/webm'), ('mp4', 'video/mp4')):
            if os.path.isfile(os.path.join(MEDIOS, '%s-dia.%s' % (base, ext))):
                noche = '%s-noche.%s' % (base, ext)
                fuentes += '<source src="%s%s-dia.%s" type="%s"%s>' % (prefijo_medios, base, ext, tipo,
                                                                       ' data-noche="%s%s"' % (prefijo_medios, noche) if os.path.isfile(os.path.join(MEDIOS, noche)) else '')
        pn = base + '-noche-poster.webp'
        items.append('<li><a href="%s%s"><span class="telefono"><video autoplay muted loop playsinline preload="metadata" width="%d" height="%d" poster="%s%s-dia-poster.webp"%s aria-hidden="true" tabindex="-1">%s</video></span>'
                     '<strong>%s</strong><span>%s</span></a></li>' % (
                         prefijo_paginas, esc(e['pagina'].replace('.md', '.html')), med[0], med[1], prefijo_medios, base,
                         ' data-poster-noche="%s%s"' % (prefijo_medios, pn) if os.path.isfile(os.path.join(MEDIOS, pn)) else '',
                         fuentes, esc(e['titulo']), esc(e['texto'])))
    if not items:
        return ''
    return ('<section class="en-accion" aria-labelledby="en-accion-t"><h%d id="en-accion-t">Mírala en acción</h%d>'
            '<p>Situaciones reales, grabadas en la app de Android con datos de ejemplo.</p><ul>%s</ul></section>') % (nivel, nivel, ''.join(items))


def copiar_medio(ctx, ruta):
    """Copia una imagen o vídeo junto al HTML (media/) y devuelve la ruta relativa, o None si falta."""
    if re.match(r'^(https?:)?//', ruta) or ruta.startswith('data:'):
        return ruta
    origen = os.path.normpath(os.path.join(ctx.dir_fuente, ruta))
    if not os.path.isfile(origen):
        alt = os.path.normpath(os.path.join(MANUAL, ruta))
        origen = alt if os.path.isfile(alt) else None
    if not origen:
        return None
    h = hashlib.sha1(origen.encode('utf-8')).hexdigest()[:6]
    nombre = '%s-%s' % (h, os.path.basename(origen))
    destino = os.path.join(ctx.dir_salida, 'media', nombre)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    if not os.path.exists(destino) or os.path.getmtime(destino) < os.path.getmtime(origen):
        shutil.copy2(origen, destino)
    return 'media/' + nombre


def enlace(ctx, href):
    if re.match(r'^(https?:|mailto:|tel:|#)', href):
        return href
    if href.startswith('/'):
        # Ruta del sitio (/pindesk/, /pindesk-privacidad.html…): relativa a la raíz, comprobando que existe.
        ruta, _, ancla = href[1:].partition('#')
        destino = os.path.join(RAIZ, ruta, 'index.html') if (not ruta or ruta.endswith('/')) else os.path.join(RAIZ, ruta)
        if not os.path.isfile(destino):
            aviso('%s/%s: enlace roto a %s' % (ctx.plat, ctx.nombre, href))
        return '../../../' + ruta + ('#' + ancla if ancla else '')
    ruta, _, ancla = href.partition('#')
    if ruta.endswith('.md'):
        partes = os.path.normpath(os.path.join(ctx.plat, ruta)).replace('\\', '/').split('/')
        if partes == ['estado-plataformas.md']:
            return ('../' if ctx.plat else '') + 'index.html#' + (ancla or 'estado-de-las-plataformas')
        if len(partes) == 2 and partes[0] in ctx.todas:
            plat, md = partes
            if md not in ctx.todas[plat]:
                aviso('%s/%s: enlace roto a %s' % (ctx.plat, ctx.nombre, href))
            destino = md[:-3] + '.html'
            destino = 'index.html' if md == 'indice.md' else destino
            rel = destino if plat == ctx.plat else ('%s/%s' if not ctx.plat else '../%s/%s') % (plat, destino)
            return rel + ('#' + ancla if ancla else '')
        aviso('%s/%s: enlace a %s fuera del manual' % (ctx.plat, ctx.nombre, href))
        return href
    sitio = os.path.normpath(os.path.join(ctx.dir_fuente, ruta))
    if sitio.startswith(RAIZ + os.sep) and not sitio.startswith(HERR + os.sep) and re.search(r'\.html?$|/$', ruta + ('/' if ruta.endswith('/') else '')):
        # Una página del sitio (p. ej. ../../pindesk-android.html): enlace relativo desde el HTML generado.
        if not os.path.exists(sitio):
            aviso('%s/%s: enlace roto a %s' % (ctx.plat, ctx.nombre, href))
        rel = os.path.relpath(sitio, ctx.dir_salida).replace('\\', '/')
        return rel + ('#' + ancla if ancla else '')
    medio = copiar_medio(ctx, ruta)
    if medio is None:
        aviso('%s/%s: enlace roto a %s' % (ctx.plat, ctx.nombre, href))
        return href
    return medio + ('#' + ancla if ancla else '')


def marcador(tipo, texto):
    video = tipo.lower().startswith('v')
    ico = ('<path d="M4 6h11a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1z"/><path d="m16 10 5-3v10l-5-3"/>' if video else
           '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-8 8"/>')
    return ('<figure class="hueco %s"><div class="hueco-caja"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg><span>%s</span></div>'
            '<figcaption>%s</figcaption></figure>') % ('video' if video else 'captura', ico, 'Vídeo pendiente' if video else 'Captura pendiente', esc(texto.strip()))


def en_linea(ctx, t):
    guardados = []

    def guardar(h):
        guardados.append(h)
        return '\x00%d\x00' % (len(guardados) - 1)

    def codigo(m):
        c = m.group(2)
        fichas = es_teclas(c)
        if fichas:
            return guardar('<span class="teclas">' + '<span class="mas">+</span>'.join('<kbd>%s</kbd>' % esc(f) for f in fichas) + '</span>')
        return guardar('<code>%s</code>' % esc(c))

    t = re.sub(r'(`+)(.+?)\1', codigo, t)
    t = esc(t).replace('&#x27;', "'")

    def imagen(m):
        alt, src = html.unescape(m.group(1)), html.unescape(m.group(2)).strip()
        if src.startswith('foto:'):
            return guardar(foto_tema(ctx, src[5:], alt))
        medio = copiar_medio(ctx, src)
        if medio is None:
            aviso('%s/%s: imagen rota %s' % (ctx.plat, ctx.nombre, src))
            return guardar(marcador('captura', alt or src))
        return guardar('<img src="%s" alt="%s" loading="lazy">' % (esc(medio), esc(alt)))

    t = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)', imagen, t)

    def vinculo(m):
        texto, href = m.group(1), html.unescape(m.group(2))
        destino = enlace(ctx, href)
        externo = re.match(r'^https?:', destino) and 'mairumax.me' not in destino
        return guardar('<a href="%s"%s>' % (esc(destino), ' target="_blank" rel="noopener"' if externo else '')) + texto + guardar('</a>')

    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', vinculo, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'__(.+?)__', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', t)
    t = re.sub(r'(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])', r'<em>\1</em>', t)
    t = re.sub(r'~~(.+?)~~', r'<del>\1</del>', t)
    t = re.sub(r'(?:  |\\)\n', '<br>\n', t)
    t = re.sub(r'\x00(\d+)\x00', lambda m: guardados[int(m.group(1))], t)
    t = re.sub(r'\x00(\d+)\x00', lambda m: guardados[int(m.group(1))], t)
    return t


RE_LISTA = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')
RE_TITULO = re.compile(r'^(#{1,6})\s+(.*?)\s*#*\s*$')
RE_VALLA = re.compile(r'^\s*(```+|~~~+)\s*([\w-]*)\s*(.*)$')


def es_inicio_bloque(linea):
    return bool(RE_TITULO.match(linea) or RE_VALLA.match(linea) or linea.lstrip().startswith('>') or
                re.match(r'^\s*:::', linea) or re.match(r'^\s*([-*_])(\s*\1){2,}\s*$', linea) or RE_LISTA.match(linea) or
                linea.lstrip().startswith('|'))


def diagrama(ctx, nombre):
    nombre = nombre.strip().removesuffix('.svg')
    ruta = os.path.join(DIAGRAMAS, nombre + '.svg')
    if not os.path.isfile(ruta):
        aviso('%s/%s: diagrama que no existe: %s' % (ctx.plat, ctx.nombre, nombre))
        return marcador('captura', 'Diagrama «%s»' % nombre)
    svg = leer(ruta)
    svg = re.sub(r'<\?xml[^>]*\?>', '', svg)
    svg = re.sub(r'<style>.*?</style>', '', svg, flags=re.S)
    svg = re.sub(r'<!--.*?-->', '', svg, flags=re.S).strip()
    m = re.search(r'<title[^>]*>(.*?)</title>', svg, re.S)
    pie = m.group(1).strip() if m else ''
    ctx.diagramas.append(nombre)
    return '<figure class="diagrama" data-diagrama="%s">%s%s</figure>' % (esc(nombre), svg, '<figcaption>%s</figcaption>' % pie if pie else '')


def video(ctx, ruta):
    ruta = ruta.strip()
    medio = copiar_medio(ctx, ruta) if ruta else None
    if not medio:
        if ruta:
            aviso('%s/%s: vídeo que no existe todavía: %s' % (ctx.plat, ctx.nombre, ruta))
        return marcador('vídeo', os.path.basename(ruta) if ruta else 'Vídeo del paso')
    return '<figure class="video"><video controls preload="none" src="%s"></video></figure>' % esc(medio)


def parrafo(ctx, texto):
    marcas = [marcador(m.group(1), m.group(2)) for m in RE_MARCA.finditer(texto)]
    resto = RE_MARCA.sub('', texto).strip()
    resto = re.sub(r'\s+([.,;:])', r'\1', resto)
    salida = ''
    if resto and re.fullmatch(r'(\s*!\[[^\]]*\]\(foto:[^)\s]+\))+\s*', resto) and resto.count('](foto:') > 1:
        # Un párrafo de solo capturas: van en fila (antes y después, día y noche…).
        salida = '<div class="fotos-fila">%s</div>' % en_linea(ctx, resto)
    elif resto and not re.fullmatch(r'[.,;:\s]*', resto):
        salida = '<p>%s</p>' % en_linea(ctx, resto)
    return salida + ''.join(marcas)


def bloques(ctx, lineas):
    out = []
    i, n = 0, len(lineas)
    while i < n:
        l = lineas[i]
        if not l.strip():
            i += 1
            continue
        m = RE_VALLA.match(l)
        if m:
            valla, lang, arg = m.group(1), m.group(2).lower(), m.group(3).strip()
            j = i + 1
            cuerpo = []
            while j < n and not lineas[j].strip().startswith(valla[:3]):
                cuerpo.append(lineas[j])
                j += 1
            i = j + 1
            if lang == 'diagrama':
                out.append(diagrama(ctx, arg or ' '.join(x.strip() for x in cuerpo if x.strip())))
            elif lang == 'escena':
                out.append(escena_video(ctx, arg, cuerpo))
            elif lang in ('video', 'vídeo'):
                out.append(video(ctx, arg or ' '.join(x.strip() for x in cuerpo if x.strip())))
            else:
                out.append('<pre><code%s>%s</code></pre>' % (' class="lang-%s"' % esc(lang) if lang else '', esc('\n'.join(cuerpo))))
            continue
        m = re.match(r'^\s*:::\s*(\w+)?\s*(.*)$', l)
        if m and m.group(1):
            j, cuerpo = i + 1, []
            while j < n and not re.match(r'^\s*:::\s*$', lineas[j]):
                cuerpo.append(lineas[j])
                j += 1
            i = j + 1
            if m.group(1).lower() == 'plegado':
                # Lo técnico, plegado: se abre si se quiere leer («Cómo funciona por dentro»).
                titulo = m.group(2).strip() or 'Más detalles'
                out.append('<details class="plegado"><summary>%s</summary><div class="plegado-in">%s</div></details>' % (esc(titulo), bloques(ctx, cuerpo)))
                continue
            tipo = TIPOS.get(m.group(1).lower(), 'nota')
            out.append(caja(tipo, m.group(2).strip() or TITULOS[tipo], bloques(ctx, cuerpo)))
            continue
        m = RE_TITULO.match(l)
        if m:
            nivel, texto = len(m.group(1)), m.group(2)
            i += 1
            ident = ctx.id_unico(texto_plano(en_linea(ctx, texto)))
            contenido = en_linea(ctx, texto)
            if nivel in (2, 3):
                ctx.toc.append((nivel, ident, texto_plano(contenido)))
            out.append('<h%d id="%s">%s<a class="ancla" href="#%s" aria-label="Enlace a esta sección">#</a></h%d>' % (nivel, ident, contenido, ident, nivel))
            continue
        if re.match(r'^\s*([-*_])(\s*\1){2,}\s*$', l):
            out.append('<hr>')
            i += 1
            continue
        if l.lstrip().startswith('|') and i + 1 < n and re.match(r'^\s*\|?\s*:?-{2,}', lineas[i + 1]):
            filas = []
            while i < n and lineas[i].lstrip().startswith('|'):
                filas.append(lineas[i])
                i += 1
            out.append(tabla(ctx, filas))
            continue
        if l.lstrip().startswith('>'):
            cita = []
            while i < n and lineas[i].strip() and (lineas[i].lstrip().startswith('>') or not es_inicio_bloque(lineas[i])):
                cita.append(re.sub(r'^\s*>\s?', '', lineas[i]))
                i += 1
            out.append(bloque_cita(ctx, cita))
            continue
        if RE_LISTA.match(l):
            j, items = lista(ctx, lineas, i)
            out.append(items)
            i = j
            continue
        par = [l.strip()]
        i += 1
        while i < n and lineas[i].strip() and not es_inicio_bloque(lineas[i]):
            par.append(lineas[i].rstrip() if lineas[i].endswith('  ') else lineas[i].strip())
            i += 1
        out.append(parrafo(ctx, '\n'.join(par)))
    return '\n'.join(x for x in out if x)


def caja(tipo, titulo, cuerpo):
    ico = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % ICONOS_AVISO[tipo]
    return '<aside class="caja %s" role="note"><p class="caja-t">%s%s</p>%s</aside>' % (tipo, ico, esc(titulo), cuerpo)


def bloque_cita(ctx, lineas):
    if not lineas:
        return ''
    primera = lineas[0].strip()
    m = RE_CALLOUT.match(primera)
    if m:
        tipo = TIPOS[m.group(1).lower()]
        resto = primera[m.end():].strip()
        cuerpo = ([resto] if resto else []) + lineas[1:]
        return caja(tipo, TITULOS[tipo], bloques(ctx, cuerpo))
    m = RE_NEGRITA_CALLOUT.match(primera)
    if m:
        palabra = m.group(1)
        tipo = TIPOS.get(palabra.lower(), 'nota')
        cuerpo = [primera[m.end():]] + lineas[1:]
        return caja(tipo, palabra[0].upper() + palabra[1:], bloques(ctx, cuerpo))
    return '<blockquote>%s</blockquote>' % bloques(ctx, lineas)


def tabla(ctx, filas):
    def celdas(f):
        f = f.strip()
        if f.startswith('|'):
            f = f[1:]
        if f.endswith('|') and not f.endswith('\\|'):
            f = f[:-1]
        return [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', f)]
    cab = celdas(filas[0])
    alin = []
    for c in celdas(filas[1]):
        alin.append('center' if c.startswith(':') and c.endswith(':') else 'right' if c.endswith(':') else '')
    h = ['<div class="tabla"><table><thead><tr>']
    for k, c in enumerate(cab):
        a = alin[k] if k < len(alin) else ''
        h.append('<th%s>%s</th>' % (' style="text-align:%s"' % a if a else '', en_linea(ctx, c)))
    h.append('</tr></thead><tbody>')
    for f in filas[2:]:
        h.append('<tr>')
        for k, c in enumerate(celdas(f)):
            a = alin[k] if k < len(alin) else ''
            h.append('<td%s>%s</td>' % (' style="text-align:%s"' % a if a else '', parrafo_simple(ctx, c)))
        h.append('</tr>')
    h.append('</tbody></table></div>')
    return ''.join(h)


def parrafo_simple(ctx, texto):
    marcas = [marcador(m.group(1), m.group(2)) for m in RE_MARCA.finditer(texto)]
    return en_linea(ctx, RE_MARCA.sub('', texto).strip()) + ''.join(marcas)


def lista(ctx, lineas, i):
    m = RE_LISTA.match(lineas[i])
    sangria = len(m.group(1))
    ordenada = m.group(2)[0].isdigit()
    inicio = int(re.match(r'\d+', m.group(2)).group()) if ordenada else 1
    items = []
    n = len(lineas)
    while i < n:
        m = RE_LISTA.match(lineas[i])
        if not m or len(m.group(1)) != sangria or m.group(2)[0].isdigit() != ordenada:
            if m and len(m.group(1)) > sangria and items:
                items[-1].append(lineas[i][sangria + 2:] if len(m.group(1)) >= sangria + 2 else lineas[i].lstrip())
                i += 1
                continue
            break
        contenido_ind = len(m.group(1)) + len(m.group(2)) + 1
        item = [m.group(3)]
        i += 1
        hubo_blanco = False
        while i < n:
            l = lineas[i]
            if not l.strip():
                hubo_blanco = True
                item.append('')
                i += 1
                continue
            ind = len(l) - len(l.lstrip())
            if ind >= max(contenido_ind, sangria + 2):
                item.append(l[min(ind, contenido_ind):] if ind >= contenido_ind else l.lstrip())
                hubo_blanco = False
                i += 1
                continue
            if RE_LISTA.match(l) and len(RE_LISTA.match(l).group(1)) > sangria:
                item.append(l[sangria + 2:] if ind >= sangria + 2 else l.lstrip())
                i += 1
                continue
            if not hubo_blanco and not es_inicio_bloque(l):
                item.append(l.strip())  # continuación perezosa del párrafo
                i += 1
                continue
            break
        while item and not item[-1].strip():
            item.pop()
        items.append(item)
        # Dentro de la misma lista puede haber una línea en blanco entre elementos
        k = i
        while k < n and not lineas[k].strip():
            k += 1
        if k < n and RE_LISTA.match(lineas[k]) and len(RE_LISTA.match(lineas[k]).group(1)) == sangria and RE_LISTA.match(lineas[k]).group(2)[0].isdigit() == ordenada:
            i = k
    partes = []
    for item in items:
        cuerpo = bloques(ctx, item)
        if cuerpo.count('<p>') == 1 and cuerpo.startswith('<p>') and cuerpo.endswith('</p>'):
            cuerpo = cuerpo[3:-4]
        elif cuerpo.startswith('<p>') and '<p>' not in cuerpo[3:]:
            cuerpo = cuerpo[3:].replace('</p>', '', 1)
        m_fin = re.search(r'\s*(<span class="foto-tel">(?:<img [^>]*>)+</span>)$', cuerpo)
        if m_fin and not cuerpo.startswith('<span class="foto-tel">') and '<p>' not in cuerpo:
            # La miniatura escrita al final del paso se pone delante (a un lado de la frase).
            cuerpo = m_fin.group(1) + cuerpo[:m_fin.start()]
        mini = cuerpo.startswith('<span class="foto-tel">')
        if ordenada and ctx.tutorial and sangria == 0 and not mini:
            if 'class="hueco video' not in cuerpo and '<video' not in cuerpo:
                cuerpo += marcador('vídeo', 'Vídeo de este paso')
        if mini:
            # Paso con su miniatura: la foto a un lado y la frase al otro.
            fin = cuerpo.index('</span>', cuerpo.rindex('<img')) + len('</span>')
            cuerpo = '%s<span class="paso-txt">%s</span>' % (cuerpo[:fin], cuerpo[fin:].strip())
            partes.append('<li class="con-mini">%s</li>' % cuerpo)
            continue
        partes.append('<li>%s</li>' % cuerpo)
    if ordenada:
        clase = 'pasos linea' if ctx.tutorial and sangria == 0 else 'pasos'
        if any('class="con-mini"' in x for x in partes):
            clase += ' visuales'
        return i, '<ol class="%s"%s>%s</ol>' % (clase, ' start="%d" style="counter-reset:paso %d"' % (inicio, inicio - 1) if inicio != 1 else '', ''.join(partes))
    return i, '<ul>%s</ul>' % ''.join(partes)


# ---------------------------------------------------------------- índice de cada plataforma
def leer_indice(dir_fuente, plat):
    ruta = os.path.join(dir_fuente, 'indice.md')
    titulo, intro, secciones = plat.get('nombre'), '', []
    if os.path.isfile(ruta):
        actual = None
        parrafo_intro = []
        for l in leer(ruta).splitlines():
            m = RE_TITULO.match(l)
            if m and len(m.group(1)) == 1:
                titulo = m.group(2).strip()
                continue
            if m and len(m.group(1)) >= 2:
                actual = {'titulo': m.group(2).strip(), 'paginas': []}
                secciones.append(actual)
                continue
            m = re.match(r'^\s*[-*+]\s+\[([^\]]+)\]\(([^)#\s]+\.md)(#[^)]*)?\)', l)
            if m:
                if actual is None:
                    actual = {'titulo': 'Páginas', 'paginas': []}
                    secciones.append(actual)
                actual['paginas'].append((m.group(1).strip(), m.group(2).strip()))
                continue
            if actual is None and l.strip() and not l.startswith('#'):
                parrafo_intro.append(l.strip())
            elif actual is None and not l.strip() and parrafo_intro and not intro:
                intro = ' '.join(parrafo_intro)
        if not intro and parrafo_intro:
            intro = ' '.join(parrafo_intro)
    else:
        aviso('%s: falta indice.md' % plat['id'])
    # Las páginas que no salen en el índice, al final (con aviso).
    listadas = {p for s in secciones for _, p in s['paginas']}
    sueltas = sorted(f for f in os.listdir(dir_fuente) if f.endswith('.md') and f != 'indice.md' and f not in listadas)
    for f in sueltas:
        if f == 'tutorial-rapido.md':
            continue
        aviso('%s: %s no sale en indice.md; se añade en «Más»' % (plat['id'], f))
    otras = [f for f in sueltas if f != 'tutorial-rapido.md']
    if otras:
        secciones.append({'titulo': 'Más', 'paginas': [(titulo_de(os.path.join(dir_fuente, f)), f) for f in otras]})
    # El tutorial rápido, siempre lo primero.
    existe_tut = os.path.isfile(os.path.join(dir_fuente, 'tutorial-rapido.md'))
    for s in secciones:
        s['paginas'] = [p for p in s['paginas'] if p[1] != 'tutorial-rapido.md' or not existe_tut]
    secciones = [s for s in secciones if s['paginas']]
    if existe_tut:
        if secciones and secciones[0]['titulo'].lower().startswith(('empez', 'primer', 'para empezar', 'inicio')):
            secciones[0]['paginas'].insert(0, ('Tutorial rápido', 'tutorial-rapido.md'))
        else:
            secciones.insert(0, {'titulo': 'Primeros pasos', 'paginas': [('Tutorial rápido', 'tutorial-rapido.md')]})
    for s in secciones:
        for _, p in s['paginas']:
            if not os.path.isfile(os.path.join(dir_fuente, p)):
                aviso('%s/indice.md: enlace roto a %s' % (plat['id'], p))
        s['paginas'] = [(t, p) for t, p in s['paginas'] if os.path.isfile(os.path.join(dir_fuente, p))]
    return titulo, intro, [s for s in secciones if s['paginas']]


def titulo_de(ruta):
    for l in leer(ruta).splitlines():
        m = RE_TITULO.match(l)
        if m and len(m.group(1)) == 1:
            return m.group(2).strip()
    return os.path.basename(ruta)[:-3].replace('-', ' ').capitalize()


# ---------------------------------------------------------------- diagramas automáticos
# (patrón del nombre de página, plataformas o None, diagrama[, título antes del que se inserta])
REGLAS_DIAGRAMA = [
    (r'^requisitos$', ('windows', 'android'), 'sin-internet', r'^##\s+Sin internet'),
    (r'sincroni', None, 'sincronizacion'),
    (r'(sin-internet|sin-conexion|offline|internet)', None, 'sin-internet'),
    (r'(google-play|instalar|descargar|ediciones|versiones)', ('android',), 'completa-vs-play'),
    (r'(apps-conectadas|conectad|integraci|otras-apps)', None, 'apps-conectadas'),
    (r'^captur', ('windows', 'android'), 'captura-pin-anotar'),
]


def insertar_diagrama_auto(texto, plat, nombre):
    if '```diagrama' in texto:
        return texto
    base = nombre[:-3]
    for regla in REGLAS_DIAGRAMA:
        patron, solo, diag = regla[:3]
        if solo and plat not in solo:
            continue
        if re.search(patron, base) and os.path.isfile(os.path.join(DIAGRAMAS, diag + '.svg')):
            lineas = texto.split('\n')
            h2 = [k for k, l in enumerate(lineas) if re.match(r'^##\s', l)]
            bloque = ['', '```diagrama ' + diag, '```', '']
            pos = h2[1] if len(h2) > 1 else len(lineas)
            if len(regla) > 3:
                destino = [k for k, l in enumerate(lineas) if re.match(regla[3], l, re.I)]
                if destino:
                    pos = destino[0]
            return '\n'.join(lineas[:pos] + bloque + lineas[pos:])
    return texto


# ---------------------------------------------------------------- portada ilustrada de cada página
ICONO_PLAT = {
    'windows': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
    'android': '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    'ios': '<rect x="2.5" y="5" width="13" height="16" rx="2"/><rect x="14.5" y="9" width="7" height="12.5" rx="1.6"/>',
    'mac': '<rect x="4" y="4.5" width="16" height="11" rx="1.8"/><path d="M2 19h20l-1.5-3.5h-17z"/>',
    'linux': '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="m7 10 3 2.5L7 15M12.5 15.5H17"/>',
}


def portada_svg(plat, nombre, titulo):
    h = int(hashlib.sha1((plat + nombre).encode('utf-8')).hexdigest(), 16)
    rnd = [(h >> (k * 8)) & 255 for k in range(12)]
    gid = 'pg-' + hashlib.sha1((plat + nombre).encode()).hexdigest()[:6]
    x0 = 560 + rnd[0] % 120
    tarjetas = []
    for k in range(3):
        x = 120 + k * 120 + rnd[k + 1] % 40
        y = 46 + (rnd[k + 4] % 70)
        w = 150 + rnd[k + 7] % 60
        tarjetas.append('<g transform="rotate(%d %d %d)"><rect class="pc-card" x="%d" y="%d" width="%d" height="96" rx="12"/>'
                        '<rect class="pc-line" x="%d" y="%d" width="%d" height="8" rx="4"/><rect class="pc-line" x="%d" y="%d" width="%d" height="8" rx="4" opacity=".6"/>'
                        '<circle cx="%d" cy="%d" r="7" fill="url(#%s)"/></g>' % (
                            (rnd[k + 9] % 14) - 7, x + w // 2, y + 48, x, y, w, x + 16, y + 26, w - 60, x + 16, y + 44, w - 90,
                            x + w - 18, y + 18, gid))
    return ('<svg class="portada-pag" viewBox="0 0 1000 240" role="presentation" aria-hidden="true" focusable="false" preserveAspectRatio="xMidYMid slice">'
            '<defs><linearGradient id="%s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#19D3F5"/><stop offset=".5" stop-color="#2F5BFF"/><stop offset="1" stop-color="#8A2BFF"/></linearGradient></defs>'
            '<rect class="pc-bg" width="1000" height="240"/>'
            '<circle cx="%d" cy="120" r="170" class="pc-orb" /><circle cx="%d" cy="120" r="112" class="pc-orb"/>'
            '<path d="M%d 120 L%d %d" class="pc-haz"/><path d="M%d 120 L%d %d" class="pc-haz"/>'
            '%s'
            '<g transform="translate(%d 60)"><rect width="120" height="120" rx="30" fill="url(#%s)"/>'
            '<g transform="translate(30 30) scale(2.5)" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">%s</g></g>'
            '<circle cx="%d" cy="%d" r="9" fill="url(#%s)" opacity=".8"/><circle cx="%d" cy="%d" r="6" fill="url(#%s)" opacity=".6"/>'
            '</svg>') % (gid, x0 + 60, x0 + 60, x0 + 60, x0 - 120, 40 + rnd[2] % 40, x0 + 60, x0 + 230, 200 - rnd[3] % 40,
                         ''.join(tarjetas), x0, gid, ICONO_PLAT.get(plat, ICONO_PLAT['windows']),
                         x0 + 60 + 112, 120 - 30, gid, x0 + 60 - 150, 120 + 70, gid)


# ---------------------------------------------------------------- plantilla
FUENTES = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
           '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">')
SOL_LUNA = ('<svg class="sol" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/></svg>'
            '<svg class="luna" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>')


def cabeza(titulo, descripcion, canonica, prefijo, robots=None):
    return ('<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n%s'
            '<link rel="canonical" href="%s">\n<meta name="theme-color" content="#F4F6FB">\n'
            '<meta property="og:type" content="article">\n<meta property="og:site_name" content="MAIRUMAX">\n<meta property="og:locale" content="es_ES">\n'
            '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:url" content="%s">\n'
            '<meta property="og:image" content="%s/pindesk/og.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            '<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="%s">\n<meta name="twitter:description" content="%s">\n'
            '<meta name="twitter:image" content="%s/pindesk/og.png">\n'
            '<link rel="icon" href="%s../img/pindesk-logo.svg" type="image/svg+xml">\n'
            '<script src="%stema.js"></script>\n%s\n<link rel="stylesheet" href="%spindesk.css">\n<link rel="stylesheet" href="%sdocs/docs.css">\n</head>\n') % (
        esc(titulo), esc(descripcion), '<meta name="robots" content="%s">\n' % robots if robots else '', esc(canonica),
        esc(titulo), esc(descripcion), esc(canonica), SITIO, esc(titulo), esc(descripcion), SITIO,
        prefijo, prefijo, FUENTES, prefijo, prefijo)


def barra_superior(prefijo, plat_actual, plataformas, opciones_plat):
    """prefijo: ruta hasta pindesk/. opciones_plat: [(id, nombre, url relativa)]."""
    sel = ''
    if opciones_plat:
        sel = ('<label class="selplat"><span class="sr">Plataforma</span><select data-ir aria-label="Plataforma del manual">%s</select></label>' %
               ''.join('<option value="%s"%s>%s</option>' % (esc(u), ' selected' if i == plat_actual else '', esc(n)) for i, n, u in opciones_plat))
    return ('<a class="saltar" href="#contenido">Saltar al contenido</a>\n'
            '<header class="cab docs-cab"><div class="docs-barra">'
            '<button class="cajon-btn" type="button" aria-controls="lateral" aria-expanded="false" aria-label="Abrir el índice del manual">'
            '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg></button>'
            '<a class="docs-marca" href="%sindex.html" aria-label="PinDesk, portada"><img src="%s../img/pindesk-logo.svg" alt="" width="30" height="30"><span>PinDesk</span><em>Manual</em></a>'
            '<div class="buscador" role="search"><label class="sr" for="q">Buscar en el manual</label>'
            '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>'
            '<input id="q" type="search" placeholder="Buscar en el manual" autocomplete="off" spellcheck="false" aria-controls="resultados" aria-expanded="false" aria-autocomplete="list" role="combobox">'
            '<span class="atajo" aria-hidden="true"><kbd>Ctrl</kbd><kbd>K</kbd></span>'
            '<div class="resultados" id="resultados" role="listbox" aria-label="Resultados" hidden></div></div>'
            '%s<button class="tema" type="button" data-tema-boton aria-label="Cambiar el tema">%s</button>'
            '</div></header>\n') % (prefijo, prefijo, sel, SOL_LUNA)


def pie(prefijo):
    return ('<footer class="pie-web"><div class="wrap"><span>PinDesk es un proyecto de <a href="%s../index.html">MAIRUMAX</a>.</span>'
            '<nav aria-label="Legal"><a href="%sindex.html">PinDesk</a><a href="%s../pindesk-privacidad.html">Privacidad</a><a href="%s../pindesk-terminos.html">Términos</a></nav></div></footer>\n') % (prefijo, prefijo, prefijo, prefijo)


def guiones(prefijo, raiz_docs):
    return '<script src="%sdocs/busqueda.js"></script>\n<script src="%sdocs/docs.js"></script>\n' % (prefijo, prefijo)


def lateral(plat, secciones, actual, titulo_plat):
    partes = ['<nav class="lateral" id="lateral" aria-label="Índice del manual de %s"><div class="lateral-in">' % esc(titulo_plat),
              '<a class="lat-inicio%s" href="index.html"%s>%s</a>' % (' activo' if actual == 'index.html' else '', ' aria-current="page"' if actual == 'index.html' else '', esc(titulo_plat))]
    for s in secciones:
        abierta = True
        partes.append('<details class="lat-sec"%s><summary>%s</summary><ul>' % (' open' if abierta else '', esc(s['titulo'])))
        for t, p in s['paginas']:
            url = p[:-3] + '.html'
            act = url == actual
            partes.append('<li><a href="%s"%s>%s</a></li>' % (url, ' class="activo" aria-current="page"' if act else '', esc(t)))
        partes.append('</ul></details>')
    partes.append('</div></nav><div class="velo" data-cerrar-cajon hidden></div>')
    return ''.join(partes)


def aviso_apple(plat):
    if plat not in ('mac', 'ios'):
        return ''
    return ('<aside class="caja desarrollo" role="note"><p class="caja-t"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/></svg>Versión en desarrollo: aún no hay descarga pública</p>'
            '<p>Esta guía describe la app tal como se está construyendo; puede cambiar antes de publicarse.</p></aside>')


# ---------------------------------------------------------------- generación
def generar():
    js, datos = leer_config()
    if importar_apps(datos):
        guardar_config(js, datos)
        print('config.js: apps actualizadas desde apps-conectadas.json')
    os.makedirs(DIAGRAMAS, exist_ok=True)
    escribir(os.path.join(DIAGRAMAS, 'apps-conectadas.svg'), diagrama_apps(datos['apps']))

    plataformas = datos['plataformas']
    fuentes = {}
    for p in plataformas:
        propia = os.path.join(MANUAL, p['id'])
        if os.path.isfile(os.path.join(propia, 'indice.md')) or (os.path.isdir(propia) and any(f.endswith('.md') for f in os.listdir(propia))):
            fuentes[p['id']] = (propia, False)
        elif os.path.isdir(os.path.join(EJEMPLO, p['id'])):
            fuentes[p['id']] = (os.path.join(EJEMPLO, p['id']), True)
            print('%s: sin contenido en _manual/, se usan los ejemplos' % p['id'])
        else:
            aviso('%s: no hay manual ni ejemplos' % p['id'])
    todas = {pid: {f for f in os.listdir(d) if f.endswith('.md')} for pid, (d, _) in fuentes.items()}

    # Limpia el HTML generado antes (las páginas que ya no existen no deben quedar).
    for pid in list(fuentes) + [p['id'] for p in plataformas]:
        d = os.path.join(SALIDA, pid)
        if os.path.isdir(d):
            for f in os.listdir(d):
                if f.endswith('.html'):
                    os.remove(os.path.join(d, f))

    indice_busqueda = []
    urls_sitemap = []
    resumen_plats = []
    for p in plataformas:
        if p['id'] not in fuentes:
            continue
        dir_fuente, de_ejemplo = fuentes[p['id']]
        dir_salida = os.path.join(SALIDA, p['id'])
        titulo_plat, intro, secciones = leer_indice(dir_fuente, p)
        nombre_plat = p['nombre'] + (' (%s)' % p['subtitulo'] if p['id'] == 'ios' and p.get('subtitulo') else '')
        orden = [(s['titulo'], t, f) for s in secciones for t, f in s['paginas']]
        paginas_html = {}
        for _, _, f in orden:
            ctx = Pagina(p['id'], f, dir_fuente, dir_salida, todas[p['id']], todas)
            texto = insertar_diagrama_auto(leer(os.path.join(dir_fuente, f)), p['id'], f)
            lineas = texto.replace('\r\n', '\n').split('\n')
            titulo, subtitulo = None, ''
            k = 0
            while k < len(lineas) and not lineas[k].strip():
                k += 1
            if k < len(lineas) and RE_TITULO.match(lineas[k]) and RE_TITULO.match(lineas[k]).group(1) == '#':
                titulo = RE_TITULO.match(lineas[k]).group(2).strip()
                k += 1
                while k < len(lineas) and not lineas[k].strip():
                    k += 1
                if k < len(lineas) and not es_inicio_bloque(lineas[k]) and (k + 1 >= len(lineas) or not lineas[k + 1].strip()):
                    subtitulo = lineas[k].strip()
                    k += 1
            cuerpo = bloques(ctx, lineas[k:])
            paginas_html[f] = (titulo or titulo_de(os.path.join(dir_fuente, f)), subtitulo, cuerpo, ctx)

        opciones = []
        for q in plataformas:
            if q['id'] not in fuentes:
                continue
            opciones.append((q['id'], q['nombre'], q['id']))

        def opciones_para(f):
            res = []
            for qid, qn, _ in opciones:
                destino = f if f in todas.get(qid, ()) else None
                url = ('../%s/%s' % (qid, destino[:-3] + '.html')) if destino else '../%s/index.html' % qid
                res.append((qid, qn, url))
            return res

        prefijo = '../../'
        for idx, (sec, tit_indice, f) in enumerate(orden):
            titulo, subtitulo, cuerpo, ctx = paginas_html[f]
            url = f[:-3] + '.html'
            canonica = '%s/pindesk/docs/%s/%s' % (SITIO, p['id'], url)
            desc = subtitulo or texto_busqueda(cuerpo)[:155]
            anterior = orden[idx - 1] if idx > 0 else None
            siguiente = orden[idx + 1] if idx + 1 < len(orden) else None
            nav = '<nav class="ant-sig" aria-label="Anterior y siguiente">'
            nav += ('<a class="ant" href="%s"><small>Anterior</small><span>%s</span></a>' % (anterior[2][:-3] + '.html', esc(paginas_html[anterior[2]][0]))) if anterior else '<span></span>'
            nav += ('<a class="sig" href="%s"><small>Siguiente</small><span>%s</span></a>' % (siguiente[2][:-3] + '.html', esc(paginas_html[siguiente[2]][0]))) if siguiente else ''
            nav += '</nav>'
            toc = ''
            if ctx.toc:
                toc = '<aside class="toc" aria-label="En esta página"><p class="toc-t">En esta página</p><ul>%s</ul></aside>' % ''.join(
                    '<li class="n%d"><a href="#%s">%s</a></li>' % (n, i, esc(t)) for n, i, t in ctx.toc)
            migas = ('<nav class="migas" aria-label="Ruta"><ol><li><a href="../index.html">Manual</a></li><li><a href="index.html">%s</a></li><li>%s</li><li aria-current="page">%s</li></ol></nav>' %
                     (esc(nombre_plat), esc(sec), esc(titulo)))
            ejemplo = '<p class="ejemplo">Página de ejemplo: se sustituirá por el manual definitivo.</p>' if de_ejemplo else ''
            jsonld = json.dumps({'@context': 'https://schema.org', '@type': 'TechArticle', 'headline': titulo, 'description': desc, 'inLanguage': 'es',
                                 'url': canonica, 'about': {'@type': 'SoftwareApplication', 'name': 'PinDesk', 'operatingSystem': p['nombre']},
                                 'publisher': {'@type': 'Organization', 'name': 'MAIRUMAX', 'url': SITIO + '/'}}, ensure_ascii=False)
            html_pag = (cabeza('%s · Manual de PinDesk para %s' % (titulo, nombre_plat), desc, canonica, prefijo) +
                        '<body class="docs%s" data-plataforma="%s" data-raiz="../">\n' % (' es-tutorial' if ctx.tutorial else '', p['id']) +
                        barra_superior(prefijo, p['id'], plataformas, opciones_para(f)) +
                        '<div class="docs-rejilla">' + lateral(p['id'], secciones, url, titulo_plat) +
                        '<main id="contenido" class="hoja"><article class="articulo">' + migas +
                        '<p class="antetitulo-doc">%s · %s</p>' % (esc(sec), esc(nombre_plat)) +
                        '<h1>%s</h1>' % esc(titulo) + ('<p class="subtitulo">%s</p>' % en_linea(ctx, subtitulo) if subtitulo else '') +
                        ejemplo + aviso_apple(p['id']) +
                        '<figure class="portada">%s</figure>' % portada_svg(p['id'], f, titulo) +
                        '<div class="prosa">%s</div>' % cuerpo + nav + '</article></main>' + toc + '</div>\n' +
                        '<script type="application/ld+json">%s</script>\n' % jsonld +
                        pie(prefijo) + guiones(prefijo, '../') + '</body>\n</html>\n')
            escribir(os.path.join(dir_salida, url), html_pag)
            urls_sitemap.append('/pindesk/docs/%s/%s' % (p['id'], url))
            indice_busqueda.append({'p': p['id'], 'pn': p['nombre'], 's': sec, 't': titulo, 'd': subtitulo,
                                    'u': '%s/%s' % (p['id'], url), 'h': [[i, t] for n, i, t in ctx.toc],
                                    'x': texto_busqueda(cuerpo)[:1200]})

        # Índice de la plataforma
        tarjetas = []
        for s in secciones:
            items = ''.join('<li><a href="%s"><strong>%s</strong>%s</a></li>' % (f[:-3] + '.html', esc(paginas_html[f][0]),
                            '<span>%s</span>' % esc(texto_plano(en_linea(paginas_html[f][3], paginas_html[f][1]))) if paginas_html[f][1] else '')
                            for _, f in s['paginas'])
            tarjetas.append('<section class="ind-sec"><h2 id="%s">%s</h2><ul>%s</ul></section>' % (slug(s['titulo']), esc(s['titulo']), items))
        tut = ''
        if 'tutorial-rapido.md' in paginas_html:
            tut = ('<a class="tut-destacado" href="tutorial-rapido.html"><span class="tut-ico"><svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l10-6.5z"/></svg></span>'
                   '<span><small>Empieza aquí</small><strong>Tutorial rápido</strong><em>%s</em></span></a>' % esc(paginas_html['tutorial-rapido.md'][1] or 'Lo esencial, paso a paso.'))
        canonica = '%s/pindesk/docs/%s/' % (SITIO, p['id'])
        estado = '<span class="chapa %s">%s</span>' % (esc(p['estado']), esc(p['estado_texto']))
        html_ind = (cabeza('Manual de PinDesk para %s' % nombre_plat, intro or 'Manual de PinDesk para %s.' % nombre_plat, canonica, prefijo) +
                    '<body class="docs" data-plataforma="%s" data-raiz="../">\n' % p['id'] +
                    barra_superior(prefijo, p['id'], plataformas, [(qid, qn, '../%s/index.html' % qid) for qid, qn, _ in opciones]) +
                    '<div class="docs-rejilla sin-toc">' + lateral(p['id'], secciones, 'index.html', titulo_plat) +
                    '<main id="contenido" class="hoja"><article class="articulo">' +
                    '<nav class="migas" aria-label="Ruta"><ol><li><a href="../index.html">Manual</a></li><li aria-current="page">%s</li></ol></nav>' % esc(nombre_plat) +
                    '<p class="antetitulo-doc">Manual · %s %s</p>' % (esc(nombre_plat), estado) +
                    '<h1>%s</h1>' % esc(titulo_plat) + ('<p class="subtitulo">%s</p>' % esc(intro) if intro else '') +
                    ('<p class="ejemplo">Manual de ejemplo: se sustituirá por el definitivo.</p>' if de_ejemplo else '') + aviso_apple(p['id']) +
                    '<figure class="portada">%s</figure>' % portada_svg(p['id'], 'indice', titulo_plat) +
                    tut + en_accion(p['id'], '../../medios/', '') + '<div class="ind-secs">%s</div>' % ''.join(tarjetas) + '</article></main></div>\n' +
                    pie(prefijo) + guiones(prefijo, '../') + '</body>\n</html>\n')
        escribir(os.path.join(dir_salida, 'index.html'), html_ind)
        urls_sitemap.insert(len(urls_sitemap) - len(orden), '/pindesk/docs/%s/' % p['id'])
        resumen_plats.append((p, nombre_plat, titulo_plat, intro, len(orden)))

    # Portada del manual
    tarjetas = ''.join(
        '<li class="plat-man"><a href="%s/"><span class="pm-ico"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></span>'
        '<strong>%s</strong><span class="chapa %s">%s</span><em>%d páginas</em></a><a class="pm-tut" href="%s/tutorial-rapido.html">Tutorial rápido →</a></li>' % (
            p['id'], ICONO_PLAT.get(p['id'], ''), esc(np), esc(p['estado']), esc(p['estado_texto']), n, p['id'])
        for p, np, tp, it, n in resumen_plats)
    html_home = (cabeza('Manual de PinDesk', 'Manual de PinDesk para Windows, Android, iPhone y iPad, Mac y Linux: tutorial rápido, guías paso a paso y preguntas frecuentes.',
                        SITIO + '/pindesk/docs/', '../') +
                 '<body class="docs portada-man" data-raiz="">\n' + barra_superior('../', None, plataformas, []) +
                 '<main id="contenido" class="man-inicio wrap"><nav class="migas" aria-label="Ruta"><ol><li><a href="../index.html">PinDesk</a></li><li aria-current="page">Manual</li></ol></nav>'
                 '<h1>Manual de PinDesk</h1><p class="subtitulo">Elige tu aparato. Cada manual empieza con un tutorial rápido y sigue con guías paso a paso.</p>'
                 '<ul class="plats-man">%s</ul>%s%s</main>\n' % (tarjetas, en_accion('android', '../medios/', 'android/'), estado_html(todas)) + pie('../') + guiones('../', '') + '</body>\n</html>\n')
    escribir(os.path.join(SALIDA, 'index.html'), html_home)

    escribir(os.path.join(SALIDA, 'busqueda.js'),
             '/* Índice de búsqueda del manual. Generado por herramientas/generar-docs.py: no editar a mano. */\n'
             'window.PINDESK_BUSQUEDA = ' + json.dumps(indice_busqueda, ensure_ascii=False, separators=(',', ':')) + ';\n')

    sitemap_y_robots(['/pindesk/', '/pindesk/docs/'] + urls_sitemap)
    print('Manual generado: %d páginas en %d plataformas. Avisos: %d' % (len(indice_busqueda), len(resumen_plats), len(AVISOS)))


def estado_html(todas):
    """herramientas/_manual/estado-plataformas.md, si existe, como sección de la portada del manual."""
    ruta = os.path.join(MANUAL, 'estado-plataformas.md')
    if not os.path.isfile(ruta):
        return ''
    ctx = Pagina('', 'estado-plataformas.md', MANUAL, SALIDA, set(), todas)
    lineas = [('#' + l) if re.match(r'^#{1,5}\s', l) else l for l in leer(ruta).splitlines()]
    return '<section class="estado prosa">%s</section>' % bloques(ctx, lineas)


def sitemap_y_robots(urls_pindesk):
    """sitemap.xml con todas las páginas indexables del sitio (las que no llevan noindex)."""
    urls = []
    for f in sorted(os.listdir(RAIZ)):
        if f.endswith('.html'):
            contenido = leer(os.path.join(RAIZ, f))
            if re.search(r'<meta[^>]+name="robots"[^>]+noindex', contenido) or 'http-equiv="refresh"' in contenido:
                continue
            urls.append('/' if f == 'index.html' else '/' + f)
    urls += urls_pindesk
    vistos, lista = set(), []
    for u in urls:
        if u not in vistos:
            vistos.add(u)
            lista.append(u)
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in lista:
        xml.append('  <url><loc>%s%s</loc></url>' % (SITIO, esc(u)))
    xml.append('</urlset>')
    escribir(os.path.join(RAIZ, 'sitemap.xml'), '\n'.join(xml) + '\n')
    ruta = os.path.join(RAIZ, 'robots.txt')
    linea = 'Sitemap: %s/sitemap.xml' % SITIO
    if os.path.exists(ruta):
        robots = leer(ruta)
        if linea not in robots:
            escribir(ruta, robots.rstrip('\n') + '\n\n' + linea + '\n')
    else:
        escribir(ruta, 'User-agent: *\nAllow: /\n\n' + linea + '\n')


if __name__ == '__main__':
    generar()
    sys.exit(0)
