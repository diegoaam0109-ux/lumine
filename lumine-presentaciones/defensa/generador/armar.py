"""Arma la presentación de la defensa final (Ruta 213) a partir de un solo archivo de contenido.

Uso: python3 lumine-presentaciones/defensa/generador/armar.py
Escribe defensa/laminas.html y defensa/deck-data.js. Los expertos salen de defensa/expertos/expertos.json.
Toda cifra sale del informe final (Lumine_Fase5_Informe_final.docx, 28-11-2026). Cambiar contenido aquí, no en el HTML.
"""
import hashlib, json, math, os, re, html as H

AQUI = os.path.dirname(os.path.abspath(__file__))
DEF = os.path.dirname(AQUI)
N_MAIN = 43
PARADAS = [('Problema', 2), ('Entorno', 7), ('Evidencia', 13), ('Plan', 22), ('Números', 31), ('Decisión', 41)]

# ---------------------------------------------------------------- piezas comunes
def ruta(n):
    X0, X1 = 96, 1824
    x = lambda k: X0 + (X1 - X0) * (k - 1) / (N_MAIN - 1)
    pos = x(n); km = round(213 * (n - 1) / (N_MAIN - 1))
    sec = max([k for _, k in PARADAS if k <= n] or [0])
    par = ''.join(f'<g class="pa{" ok" if k <= n else ""}{" aqui" if k == sec else ""}"><circle cx="{x(k):.0f}" cy="40" r="7"/>'
                  f'<text x="{x(k):.0f}" y="84" text-anchor="middle">{t}</text></g>' for t, k in PARADAS)
    return (f'<svg class="ruta" viewBox="0 0 1920 100" width="1920" height="100" aria-hidden="true">'
            f'<line x1="{X0}" y1="40" x2="{X1}" y2="40" class="r-base"/><line x1="{X0}" y1="40" x2="{pos:.0f}" y2="40" class="r-hecho"/>{par}'
            f'<g class="r-auto"><svg x="{pos - 58:.0f}" y="6" width="116" height="34" viewBox="80 90 1040 290" class="mini"><g data-auto="mini"></g></svg></g></svg>'
            f'<div class="odo"><b>{km}</b> km de 213</div>')

def pc(t):  # el «%» nunca va en Michroma
    return t.replace('%', '<span class="pc">%</span>')

def cab(ceja, sub, main, em):
    return f'<p class="ceja">{ceja} <b>{sub}</b></p><h2 class="tit">{pc(main)} <em>{em}</em></h2>'

def fuente(t):
    return f'<p class="fuente">{t}</p>'

def kpis(items, f=None):
    out = []
    for i, it in enumerate(items):
        dt, dd = it[0], it[1]
        fa = f' data-f="{it[2]}"' if len(it) > 2 and it[2] else (f' data-f="{f}"' if f else '')
        out.append(f'<div{fa}><dt>{dt}</dt><dd>{dd}</dd></div>')
    return '<dl class="kpis">' + ''.join(out) + '</dl>'

def cuenta(v, dec=0, esp=.3, dur=1.2):
    txt = f'{v:,.{dec}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return f'<span data-cuenta="{v}" data-dec="{dec}" data-espera="{esp}" data-dur="{dur}">{txt}</span>'

def auto(modo='kit', w=1000, clase='dib traza enc', extra=''):
    h = w * 430 / 1200
    return (f'<svg class="svg {clase}" viewBox="0 0 1200 430" width="{w:.0f}" height="{h:.0f}">'
            f'<line x1="40" y1="372" x2="1160" y2="372" class="suelo"/><g data-auto="{modo}"></g>{extra}</svg>')

RAYADO_DEF = ('<defs><pattern id="rayado" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
          '<rect width="12" height="12" fill="rgba(34,184,240,.25)"/><line x1="0" y1="0" x2="0" y2="12" stroke="#22b8f0" stroke-width="4"/></pattern></defs>')
RAYADO = ''  # la trama vive en un <svg> global, visible, para que las láminas ocultas no la anulen

def columnas(vals, etiq, w=1100, h=470, vmin=None, vmax=None, dec=1, clases=None, f=None, sufijo=''):
    vmin = min(0, min(vals)) if vmin is None else vmin
    vmax = max(0, max(vals)) if vmax is None else vmax
    top, bot = 50, h - 60
    y = lambda v: top + (vmax - v) / (vmax - vmin) * (bot - top)
    n = len(vals); paso = w / n; bw = paso * .56
    out = [f'<svg class="svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{RAYADO}<line x1="0" y1="{y(0):.1f}" x2="{w}" y2="{y(0):.1f}" class="eje0"/>']
    for i, (v, e) in enumerate(zip(vals, etiq)):
        x = i * paso + (paso - bw) / 2
        cl = (clases[i] if clases else ('bar' if v >= 0 else 'bar g'))
        y0, y1 = (y(v), y(0)) if v >= 0 else (y(0), y(v))
        anim = 'by' if v >= 0 else 'byn'
        txt = f'{v:,.{dec}f}'.replace(',', 'X').replace('.', ',').replace('X', '.') + sufijo
        if v < 0: txt = '−' + txt[1:]
        ty = y(v) - 14 if v >= 0 else y(v) + 40
        out.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{max(y1 - y0, 2):.1f}" class="{cl} {anim}" style="--d:{.2 + i * .12:.2f}s"/>'
                   f'<text x="{x + bw / 2:.1f}" y="{ty:.1f}" text-anchor="middle" class="vl">{txt}</text>'
                   f'<text x="{x + bw / 2:.1f}" y="{h - 14}" text-anchor="middle" class="et">{e}</text>')
    out.append('</svg>')
    return ''.join(out)

def gauge(cx, cy, R, vmax, marca, valor, lbl):
    def pt(v, r):
        a = math.radians(180 - v / vmax * 180); return cx + r * math.cos(a), cy - r * math.sin(a)
    def arco(v0, v1, r):
        x0, y0 = pt(v0, r); x1, y1 = pt(v1, r); return f'M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}'
    tk = []
    for v in range(0, vmax + 1):
        M = v % 5 == 0; a = pt(v, R - 2); b = pt(v, R - (40 if M else 20))
        tk.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" class="{"tkM" if M else "tk"}"/>')
        if M:
            t = pt(v, R - 78); tk.append(f'<text x="{t[0]:.1f}" y="{t[1] + 9:.1f}" class="tkt">{v}%</text>')
    k1, k2, kl = pt(marca, R + 8), pt(marca, R - 56), pt(marca, R + 60)
    rot = -90 + valor / vmax * 180
    return (f'<path d="{arco(0, vmax, R)}" class="g-fondo"/><path d="{arco(0, marca, R)}" class="g-bajo"/>'
            f'<path d="{arco(marca, valor, R)}" class="g-sobre" pathLength="1"/>{"".join(tk)}'
            f'<line x1="{k1[0]:.1f}" y1="{k1[1]:.1f}" x2="{k2[0]:.1f}" y2="{k2[1]:.1f}" class="g-ku"/>'
            f'<text x="{kl[0]:.1f}" y="{kl[1] - 26:.1f}" class="g-kut" text-anchor="middle">{lbl}</text>'
            f'<g class="aguja" style="--rot:{rot:.2f}deg;transform-origin:{cx}px {cy}px"><path d="M{cx - 10} {cy - R + 150} L{cx} {cy - R + 44} L{cx + 10} {cy - R + 150} Z"/></g>')

# ---------------------------------------------------------------- fuentes que se repiten
F_INF = 'Fuente: Elaboración propia.'
F_ENC = 'Fuente: Encuesta del equipo, n = 196, 2026. Muestra no probabilística: resultados indicativos.'
F_COL = 'Fuente: Garretón (2026b). Combustibles se disparan: los nuevos precios por región. Emol. Kilometraje y rendimiento: supuesto del equipo.'

L = []   # láminas principales
def lam(fondo, cuerpo, who, sec, notas, titulo, turnos=None, ruta_n=True, clase='', extra=None):
    L.append(dict(fondo=fondo, cuerpo=cuerpo, who=who, sec=sec, notas=notas, titulo=titulo, turnos=turnos, ruta=ruta_n, clase=clase, extra=extra or {}))

# Expertos: nombre, cargo, foto y logo, públicos con su autorización (defensa/expertos/).
EXPERTOS = {e['eje']: e for e in json.load(open(os.path.join(DEF, 'expertos', 'expertos.json'), encoding='utf-8'))}
def nombres(t):
    return re.sub(r'\{\{(\w+)\.(\w+)\}\}', lambda m: EXPERTOS[m.group(1)][m.group(2)], t)

def onda_pts(fase, amp, base, pico=0):
    # Periódica cada 1920 px y dibujada en dos anchos: al desplazarla 1920 px a la izquierda el corte no se nota.
    # pico: aceleraciones del motor a combustión, picos hacia arriba (más consumo) que el kit suaviza.
    pts = []
    for i in range(385):
        t = i * 10 / 1920
        y = base + amp * (.62 * math.sin(2 * math.pi * (t * 4 + fase)) + .25 * math.sin(2 * math.pi * (t * 9 + fase * 1.7)) + .13 * math.sin(2 * math.pi * t))
        if pico:
            y -= pico * (max(0, math.sin(2 * math.pi * (t * 5 + .15))) ** 12 + .7 * max(0, math.sin(2 * math.pi * (t * 7 + .55))) ** 14)
        pts.append((i * 10, y))
    return pts

def onda(fase, amp, base, pico=0):
    return 'M' + ' L'.join(f'{x},{y:.1f}' for x, y in onda_pts(fase, amp, base, pico))

def ahorro_area():
    # Área entre el consumo original (arriba) y el consumo con el kit (abajo): el ahorro, sin cifras ni escala.
    a, b = onda_pts(0, 58, 96, 44), onda_pts(.02, 50, 158)
    return 'M' + ' L'.join(f'{x},{y:.1f}' for x, y in a + b[::-1]) + ' Z'

# Cables del kit sobre la imagen rayos-oscuro.jpg (coordenadas de la imagen, 1920 × 1081): de la batería a la
# unidad de control y de ahí al motor de la rueda trasera, uno por cada cable naranjo.
CABLES = [
    [(989, 885), (959, 872), (919, 862), (904, 839), (909, 816), (934, 810), (964, 812), (1004, 822), (1164, 824), (1304, 822), (1324, 812), (1344, 800), (1384, 796), (1424, 800), (1464, 806)],
    [(989, 885), (959, 872), (919, 862), (904, 839), (909, 818), (934, 818), (964, 817), (1004, 828), (1164, 829), (1304, 828), (1344, 834), (1384, 848), (1424, 856), (1464, 861)],
]
def flujo():
    d = lambda c: 'M' + ' L'.join(f'{x},{y}' for x, y in c)
    caminos = ''.join(f'<path class="pn" d="{d(c)}" pathLength="100" style="--r:{i * .25}s"/><path class="pc" d="{d(c)}" pathLength="100" style="--r:{i * .25}s"/>' for i, c in enumerate(CABLES))
    return f'<svg class="flujo" viewBox="0 0 1920 1081" aria-hidden="true">{caminos}</svg>'

def foto(src, estilo='', pie='Imagen ilustrativa'):
    # Foto integrada a la lámina: marco con esquinas suaves, color enfriado y el rótulo como pie, fuera de la imagen.
    return f'<figure class="foto-l" style="{estilo}"><div class="marco"><img src="img/{src}.jpg" alt=""></div><figcaption>{pie}</figcaption></figure>'

# =========================================================================== 1 · Apertura
lam('negro', f'''<img class="foto" src="img/rayos-oscuro.jpg" alt="">
<div class="velo"></div>
<div class="halo"></div><div class="escaneo"></div>{flujo()}
<header class="barra"><span class="lg" data-logo="40"></span><span class="der">Ruta 213 · <b>0</b> km</span></header>
<div class="p-tit"><p class="rot">Defensa final · Taller Integrador II · Grupo 1</p>
<h1 class="tit">Lumine Motors</h1>
<p class="lema">Tu mismo auto, ahora híbrido.</p></div>
<svg class="osc" viewBox="0 0 1920 260" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="gAhorro" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="230"><stop offset="0" stop-color="#22b8f0" stop-opacity=".18"/><stop offset="1" stop-color="#22b8f0" stop-opacity=".03"/></linearGradient></defs><g class="mueve m0"><path class="area" d="{ahorro_area()}"/></g><g class="mueve m1"><path class="t1" d="{onda(0, 58, 96, 44)}" pathLength="1"/></g><g class="mueve m2"><path class="t2" d="{onda(.02, 50, 158)}" pathLength="1"/></g></svg>
<div class="osc-et"><span><i class="c1"></i>Consumo del auto original</span><span><i class="c2"></i>Consumo con el kit</span></div>
<footer class="pie">Diego Alarcón · Benjamín Torres · Lukas Verdugo<span>Profesor guía Roberto Brito · ICMA 1001 · UNAB · Diciembre de 2026</span></footer>
<p class="cred">Imagen ilustrativa</p>''',
    'Diego · Lukas · Torres', 20,
    ['<b>Diego:</b> Buenos días, profesor y comisión. Somos Diego Alarcón, Benjamín Torres y Lukas Verdugo, y presentamos Lumine Motors.',
     '<b>Lukas:</b> Un colectivero recorre 213 kilómetros al día y, desde marzo, paga $370 más por cada litro. Proponemos que pueda gastar menos sin cambiar su auto.',
     '<b>Torres:</b> Partimos por lo que ocurrió en marzo.'],
    'Portada: Tu mismo auto, ahora híbrido', turnos={'Diego': 7, 'Lukas': 8, 'Torres': 5}, ruta_n=False, clase='portada')

# =========================================================================== 2 a 15 · Torres
def salto():
    w, h = 1000, 210; y = lambda v: 20 + (1600 - v) / 500 * (h - 76)
    return (f'<svg class="svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><line x1="0" y1="{h - 34}" x2="{w}" y2="{h - 34}" class="eje0"/>'
            f'<polyline points="0,{y(1168.9):.0f} 520,{y(1168.9):.0f} 520,{y(1538.9):.0f} {w},{y(1538.9):.0f}" class="linea" pathLength="1"/>'
            f'<text x="6" y="{y(1168.9) - 16:.0f}" class="vl" style="fill:var(--mu)">$1.168,9</text><text x="{w - 6}" y="{y(1538.9) - 16:.0f}" text-anchor="end" class="vl ac">$1.538,9</text>'
            f'<line x1="520" y1="{h - 44}" x2="520" y2="{h - 24}" class="eje0"/><text x="520" y="{h - 2}" text-anchor="middle" class="et fg">26 de marzo · bencina 93 en la RM, por litro</text></svg>')
lam('blanco', cab('01 · El problema', 'Contexto', 'La bencina subió $370 por litro', 'en un solo día') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1000px 1fr;gap:80px">
 <div><p class="prota" style="font-size:170px">+${cuenta(370, esp=.4)}</p>
  <p class="leyenda" style="max-width:none">por litro, de una vez: la mayor alza desde que existen registros.</p>
  <div style="margin-top:20px">{salto()}</div></div>
 {kpis([('Más de 99%', 'del transporte depende de derivados del petróleo', 1),
        ('24,7%', 'de las emisiones del país viene del transporte (2020)', 1),
        ('2035', 'desde ahí solo se venderían autos cero emisiones', 2)]).replace('<dl class="kpis">', '<dl class="kpis kpis-c">')}
</div><p class="nota cierre-ctx" data-f="2">La bencina se encareció de golpe y la transición mira al auto nuevo, no al que ya circula.</p></div>''' + fuente('Fuentes: Garretón (2026a y 2026b). Emol; Ministerio del Medio Ambiente (2022). Inventario Nacional de Gases de Efecto Invernadero 1990-2020; Ministerio de Energía (2021). Estrategia Nacional de Electromovilidad.'),
    'Torres', 25,
    ['El 26 de marzo la bencina de 93 subió $370 por litro de una sola vez, la mayor alza de combustibles desde que existen registros. En la Región Metropolitana pasó de $1.168,9 a $1.538,9.',
     '[Clic] Chile importa casi todo el petróleo que consume, el transporte depende en más de 99% de sus derivados y en 2020 aportó el 24,7% de las emisiones de gases de efecto invernadero. [Clic] La respuesta del Estado mira al auto nuevo: la Estrategia Nacional de Electromovilidad fija que desde 2035 solo se vendan vehículos livianos cero emisiones. ¿Y qué pasa con el que ya circula?'],
    'La bencina subió $370 por litro en un solo día')

lam('blanco', cab('01 · El problema', 'El auto que ya circula', 'Quien usa su auto a diario', 'paga cada alza sin alternativa') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1fr 780px;gap:64px">
 <div><p class="rot">Cambiar de auto</p><p class="prota">{cuenta(20, esp=.3)} <small>meses</small></p>
  <p class="leyenda">del ingreso mediano cuesta el eléctrico nuevo más barato.</p>
  {kpis([('$13.990.000', 'el eléctrico más barato del mercado', 1),
        ('9,4 a 11,9 años', 'edad promedio del parque: la mayoría compra usado', 2)]).replace('<dl class="kpis">', '<dl class="kpis" style="display:grid;grid-template-columns:1fr 1fr;gap:36px;margin-top:20px">')}</div>
 {foto('aplicacion-dia')}
</div></div>''' + fuente('Fuentes: INE (2026). Encuesta Suplementaria de Ingresos 2025; Autofact (2026). Los autos eléctricos más baratos en Chile en 2026; ANAC (2022). Informe parque automotriz en circulación 2021; Aladda (2025), citada en BioBioChile (2026).'),
    'Torres', 30,
    ['El alza pesa más sobre quien usa el auto para trabajar, porque para esa persona la bencina es un costo diario que no puede postergar. En la Región Metropolitana son unos 162.780 vehículos: taxis, colectivos y autos de aplicación.',
     '[Clic] Con 200 kilómetros al día, el alza de marzo significó unos $7.400 más por jornada. [Clic] Y cambiar de auto no está a su alcance: el eléctrico más barato cuesta $13.990.000, unos 20 meses del ingreso mediano.'],
    'Quien usa su auto a diario paga cada alza sin alternativa')

KM_GASTO = [(80, 319845), (120, 479767), (150, 599709), (200, 799612), (213, 851587), (250, 999515)]
def gasto_km():
    # Tabla A8.1 del informe: gasto mensual en bencina a $1.538,9 por litro; la parte rayada es lo que sumó el alza de $370.
    w, h, top, bot = 1120, 470, 54, 410
    y = lambda v: bot - v / 1000000 * (bot - top)
    paso = w / len(KM_GASTO); bw = paso * .6; f = 370 / 1538.9
    o = [f'<svg class="svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><line x1="0" y1="{bot}" x2="{w}" y2="{bot}" class="eje0"/>']
    for i, (km, g) in enumerate(KM_GASTO):
        x = i * paso + (paso - bw) / 2; ref = km == 213
        alto = bot - y(g); base = alto * (1 - f)
        cl = 'bar' if ref else 'bar g'
        o.append(f'<g class="by" style="--d:{.2 + i * .1:.1f}s;transform-box:fill-box;transform-origin:bottom">'
                 f'<rect x="{x:.0f}" y="{bot - base:.0f}" width="{bw:.0f}" height="{base:.0f}" class="{cl}"/>'
                 f'<rect x="{x:.0f}" y="{y(g):.0f}" width="{bw:.0f}" height="{alto - base:.0f}" class="bar h"/></g>')
        txt = f'${g:,}'.replace(',', '.')
        o.append(f'<text x="{x + bw / 2:.0f}" y="{y(g) - 14:.0f}" text-anchor="middle" class="vl"{" style=" + chr(34) + "fill:var(--ac)" + chr(34) if ref else ""}>{txt}</text>')
        o.append(f'<text x="{x + bw / 2:.0f}" y="{bot + 34}" text-anchor="middle" class="et fg">{km} km</text>')
        if ref:
            o.append(f'<text x="{x + bw / 2:.0f}" y="{bot + 62}" text-anchor="middle" class="et" style="fill:var(--ac)">referencia</text>')
    o.append('</svg>')
    return ''.join(o)
lam('blanco', cab('01 · El problema', 'Intensidad de uso', 'Cuanto más se maneja,', 'más pesa cada alza') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1120px 1fr;gap:64px">
 <div><p class="rot">Gasto en bencina al mes, según kilómetros diarios</p><div style="margin-top:10px">{gasto_km()}</div>
  <div class="leyenda-g"><span><i class="lg-b"></i>Antes del alza</span><span><i class="lg-h"></i>Lo que sumó el alza de marzo</span></div></div>
 <div><div data-f="1"><p class="rot">Quién maneja tanto</p><p class="cifra-seg">{cuenta(162780, esp=.1, dur=1.2)}</p>
   <p class="leyenda" style="font-size:26px;margin-top:2px">taxis, colectivos y autos de aplicación en la RM</p></div>
  <dl class="roles roles-c" style="margin-top:12px"><div data-f="2"><dt>Usa</dt><dd>El conductor: maneja y nota el gasto</dd></div>
   <div data-f="2"><dt>Decide y paga</dt><dd>El dueño, aunque no maneje: el 11,4% de los conductores de aplicación arrienda</dd></div></dl>
  <p class="prio" data-f="3"><span>Prioridad</span>Colectiveros y conductores de aplicación dueños de su auto</p></div>
</div></div>''' + fuente('Fuentes: Garretón (2026b). Emol; INE (2025). Parque de vehículos en circulación 2024; Fielbaum y Tirachini (2021). The sharing economy and the job market. Autos de aplicación: estimación del equipo. Seis días a la semana y 10 km por litro: supuesto del equipo.'),
    'Torres', 25,
    ['(guion en guion.py)'],
    'Cuanto más se maneja, más pesa cada alza')

PROH = '<svg width="64" height="64" viewBox="0 0 64 64" style="color:var(--mu)"><circle cx="32" cy="32" r="27" fill="none" stroke="currentColor" stroke-width="5"/><line x1="13" y1="51" x2="51" y2="13" stroke="currentColor" stroke-width="5"/></svg>'
ALZA = '<svg width="64" height="64" viewBox="0 0 64 64" style="color:var(--ac)"><polyline points="6,52 24,34 36,44 58,16" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><polyline points="42,16 58,16 58,32" fill="none" stroke="currentColor" stroke-width="5"/></svg>'
lam('blanco', cab('01 · El problema', 'Cómo se resuelve hoy', 'Las salidas actuales excluyen', 'al auto con años o exigen cambiarlo') + f'''
<div class="zona"><div class="vias">
 <div><p class="via">Eléctrico con subsidio</p>{PROH}<p class="corte">Cambiar de auto</p><p class="det">Cupos cerrados en la RM</p></div>
 <div><p class="via">Conversión a gas</p>{PROH}<p class="corte">Hasta siete años</p><p class="det">Gasco y Abastible</p></div>
 <div><p class="via">Modificación informal</p>{PROH}<p class="corte">Sin certificar</p><p class="det">Ni revisión técnica ni seguro</p></div>
 <div class="nada"><p class="via">No hacer nada</p>{ALZA}<p class="corte">Pagar cada alza</p></div></div>
 <p class="nota" style="position:absolute;left:0;right:0;bottom:0" data-f="1">Se transfieren 3,4 usados por cada auto nuevo, y el auto con años no tiene salida formal.</p>
</div>''' + fuente('Fuentes: Ministerio de Energía (2026b). Programa Mi Taxi Eléctrico; Gasco (s.f.). Convierte tu auto a gas; Subsecretaría de Transportes (2026a). Certificación de vehículos a gas; CAVEM (2026). Informe de transferencias e inscripciones de vehículos.'),
    'Torres', 25,
    ['Ese conductor tiene hoy cuatro salidas. El eléctrico con subsidio exige entregar su auto y aportar $8.092.400, y en la Región Metropolitana los cupos están cerrados. La conversión a gas de Gasco y Abastible solo admite autos con hasta siete años desde su primera inscripción. La modificación informal no se puede certificar. Y la mayoría elige no hacer nada.',
     '[Clic] En un país que transfiere 3,4 usados por cada auto nuevo, el auto con años queda sin una salida formal.'],
    'Las salidas actuales excluyen al auto con años o exigen cambiarlo')

lam('negro', cab('01 · La solución', 'Propuesta de valor', 'Dos motores eléctricos atrás', 'y el motor original, intacto') + f'''
<div class="zona"><div class="kitimg"><img src="img/kit-oscuro.jpg" alt=""></div>
 <div class="kit-et"><span style="left:20px"><b>01</b>Unidad de control</span><span style="left:410px"><b>02</b>Batería 2,14 kWh</span><span style="left:770px"><b>03</b>Dos motores en rueda</span></div>
 <div style="position:absolute;left:1190px;right:0;top:0"><p class="rot" style="letter-spacing:.14em">Para quien trabaja con su auto</p>{kpis([('$86.358 a $153.286', 'menos al mes en bencina con Plus, de 120 a 213 km diarios <span class="marca">simulación</span>', 1),
   ('Sin enchufe', 'la batería se carga al frenar: no depende de una red de carga', 2)])}
  <p class="nota" data-f="2" style="font-size:30px;margin-top:4px">Mismo auto: motor, transmisión y frenos originales.</p></div>
 <p class="cred" style="right:auto;left:0;bottom:-4px;color:var(--gris)">Imagen ilustrativa</p>
</div>''' + fuente('Fuente: Elaboración propia. Ahorro: simulación del equipo con 18,0% para Plus, sin medición en autos chilenos.'),
    'Torres', 30,
    ['Lumine sería un taller que hibrida el auto que el cliente ya tiene. El kit suma dos motores eléctricos en las ruedas traseras, una batería de litio-titanato de 2,14 kWh que se carga al frenar y una unidad de control calibrada para cada modelo. No toca el motor, la transmisión ni la alimentación.',
     '[Clic] Hay dos versiones: Esencial, con motores de 4.000 watts, y Plus, con 6.000. [Clic] En nuestra simulación, el colectivo de referencia ahorraría $153.286 al mes con Plus, un 18,0%. Es una estimación que el proyecto experimental tiene que medir. Y el freno, el ABS y el control de estabilidad originales se conservan.'],
    'Dos motores eléctricos atrás y el motor original, intacto')

# PESTEL
fac = [('Político', 10, 1), ('Económico', 15, -1), ('Social', 15, 3), ('Tecnológico', 25, 4), ('Ambiental', 10, 2), ('Legal', 25, 1)]
sv = ['<svg class="svg" viewBox="0 0 1000 480" width="1000" height="480"><line x1="560" y1="10" x2="560" y2="450" class="eje0"/>']
for i, (f_, w_, p_) in enumerate(fac):
    yy = 20 + i * 72; x0 = 560; ww = p_ * 70
    sv.append(f'<text x="330" y="{yy + 40}" text-anchor="end" class="et fg" style="font-size:28px">{f_}</text><text x="350" y="{yy + 40}" class="et">{w_}%</text>'
              f'<rect x="{min(x0, x0 + ww)}" y="{yy + 10}" width="{abs(ww)}" height="44" class="{"bar" if p_ > 0 else "bar g"} bx" style="--d:{.2 + i * .1:.1f}s;transform-origin:{"left" if p_ > 0 else "right"}"/>'
              f'<text x="{x0 + ww + (14 if p_ > 0 else -14)}" y="{yy + 44}" text-anchor="{"start" if p_ > 0 else "end"}" class="vl">{"+" if p_ > 0 else "−"}{abs(p_)}</text>')
sv.append('<text x="350" y="475" class="et">peso</text><text x="560" y="475" text-anchor="middle" class="et">0 · escala de −5 a +5</text></svg>')
lam('blanco', cab('02 · El entorno', 'PESTEL', 'Entorno favorable moderado:', '+1,85, con la norma pendiente') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1000px 1fr;gap:60px">
 <div>{''.join(sv)}</div>
 <div><p class="rot">Balance ponderado</p><p class="prota" style="font-size:150px">+{cuenta(1.85, 2, esp=.8)}</p>
  <div data-f="1" style="margin-top:18px"><p class="rot" style="color:var(--fg)">Oportunidades</p><p class="leyenda" style="font-size:28px;margin-top:6px">Vía experimental para probar<br>Tecnología madura<br>El conductor conserva su auto</p></div>
  <div data-f="2" style="margin-top:18px"><p class="rot" style="color:var(--fg)">Amenazas</p><p class="leyenda" style="font-size:28px;margin-top:6px">Sin norma se prueba, pero no se vende<br>Dólar y litio al alza</p></div></div>
</div></div>''' + fuente('Fuente: Elaboración propia con base en Ministerio de Transportes y Telecomunicaciones (2021). Decreto Supremo N° 67 de 2020; Banco Central de Chile (2026), INE (2026), Ministerio del Medio Ambiente (2026) y Dornoff et al. (2022).'),
    'Torres', 25,
    ['El análisis PESTEL da +1,85 en una escala de −5 a +5: un entorno favorable moderado. Lo que más pesa es la tecnología, con +4, y lo legal, con apenas +1.',
     '[Clic] Las dos oportunidades más fuertes: la tecnología ya se fabrica a escala y se vende como kit en otros mercados, y el conductor chileno conserva su auto. [Clic] Las dos amenazas deciden cuándo y a qué costo entrar: sin una norma que incluya los sistemas aditivos no se vende, y el dólar y el litio encarecen el kit justo cuando el cliente puede pagar menos.'],
    'Entorno favorable moderado: +1,85, con la norma pendiente')

# Porter
fz = [('Rivalidad', 10, 1.63), ('Nuevos entrantes', 20, 3.75), ('Sustitutos', 30, 3.67), ('Proveedores', 15, 2.67), ('Clientes', 25, 2.83)]
sv = ['<svg class="svg" viewBox="0 0 1060 470" width="1060" height="470">']
for i, (f_, w_, v_) in enumerate(fz):
    yy = 10 + i * 84; ww = v_ * 130
    sv.append(f'<text x="320" y="{yy + 44}" text-anchor="end" class="et fg" style="font-size:28px">{f_}</text><text x="320" y="{yy + 74}" text-anchor="end" class="et">peso {w_}%</text>'
              f'<rect x="350" y="{yy + 12}" width="650" height="50" fill="none" stroke="var(--ln)"/>'
              f'<rect x="350" y="{yy + 12}" width="{ww:.0f}" height="50" class="{"bar" if f_ == "Sustitutos" else "bar g"} bx" style="--d:{.2 + i * .1:.1f}s"/>'
              f'<text x="{350 + ww + 14:.0f}" y="{yy + 48}" class="vl">{str(v_).replace(".", ",")}</text>')
sv.append('<text x="1000" y="465" text-anchor="end" class="et">intensidad de 0 a 5</text></svg>')
lam('blanco', cab('02 · El entorno', 'Cinco fuerzas de Porter', 'Industria de atractivo medio:', 'los sustitutos son la fuerza principal') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1060px 1fr;gap:56px">
 <div>{''.join(sv)}</div>
 <div><p class="rot">Intensidad ponderada</p><p class="prota" style="font-size:150px">{cuenta(3.12, 2, esp=.7)}</p><p class="leyenda" style="font-size:28px">sobre 5. Industria: las alternativas para gastar menos combustible.</p>
  <p class="nota" data-f="1" style="margin-top:24px">Los sustitutos aportan 1,10: el conductor tiene opciones sin riesgo regulatorio.</p></div>
</div></div>''' + fuente('Fuente: Elaboración propia con base en Porter (2008). Estrategia competitiva.'),
    'Torres', 20,
    ['Definimos la industria como las alternativas que tiene un conductor para gastar menos combustible. La intensidad ponderada es 3,12 sobre 5: atractivo medio. La amenaza de nuevos entrantes es la más intensa, 3,75, porque la misma vía legal que usaríamos queda abierta a otros.',
     '[Clic] Pero la fuerza principal son los sustitutos, que aportan 1,10 de los 3,12: el conductor tiene opciones sin riesgo regulatorio, o puede no hacer nada.'],
    'Industria de atractivo medio: los sustitutos son la fuerza principal')

ALT = [('Gas', 'Gasco y Abastible'), ('Híbrido nuevo', 'MG 3 Hybrid'), ('Eléctrico nuevo', 'Changan Lumin 3P'), ('Lumine', 'hibridación aditiva')]
FILAS = [('Conserva el auto del cliente', 'snns', False), ('Sirve al auto con más de siete años', 'nnns', True),
         ('Cuesta menos que un auto nuevo', 'snns', False), ('Funciona sin red de carga', 'ssns', False), ('Certificación reconocida hoy', 'sssp', False)]
def punto(v):
    return {'s': '<i class="pt si"></i>', 'n': '<i class="pt no"></i>', 'p': '<i class="pt pend"></i><span class="pend-t">con la norma</span>'}[v]
mc = '<div class="fila cab"><div></div>' + ''.join(f'<div class="alt{" lu" if i == 3 else ""}"><b>{a}</b><span>{m}</span></div>' for i, (a, m) in enumerate(ALT)) + '</div>'
mc += ''.join(f'<div class="fila{" clave" if k else ""}"><div class="atr">{t}</div>' + ''.join(f'<div class="c{" lu" if i == 3 else ""}">{punto(v)}</div>' for i, v in enumerate(vs)) + '</div>' for t, vs, k in FILAS)
lam('blanco', cab('02 · El entorno', 'Competidores y posicionamiento', 'Nadie más conserva', 'el auto con más de siete años') + f'''
<div class="zona"><div class="comp">{mc}<i class="foco" data-f="1"></i></div>
 <p class="nota" data-f="1" style="position:absolute;left:0;right:0;bottom:0">Nos diferenciamos con el mismo auto, sin enchufe ni límite de antigüedad.</p></div>''' +
    fuente('Fuente: Elaboración propia con base en Gasco (s.f.), Subsecretaría de Transportes (2026a), Autocosmos (2026), Autofact (2026) y OLADE (2026).'),
    'Torres', 25,
    ['Comparamos a Lumine con las alternativas que existen hoy en cinco atributos que el conductor valora. El gas es la más barata, pero solo admite autos con hasta siete años. El MG 3 Hybrid y el Changan Lumin 3P exigen cambiar de auto. A Lumine le falta la certificación, que llega con la norma.',
     '[Clic] La fila que decide es esta: el auto con más de siete años no tiene hoy ninguna alternativa formal, y Lumine sería la única. Por eso no competimos por precio, sino por conservar cualquier auto, y el proyecto experimental va antes que cualquier venta.'],
    'Nadie más conserva el auto con más de siete años')

lam('blanco', cab('02 · El entorno', 'FODA', 'Las amenazas son la norma', 'y el costo del kit') + '''
<div class="zona"><div class="g2" style="grid-template-columns:1.6fr 1fr;gap:64px">
 <div class="matriz">
  <div class="q"><b>F</b><h4>Fortalezas</h4><p>Biblioteca de calibraciones · técnicos formados en casa</p></div>
  <div class="q"><b>D</b><h4>Debilidades</h4><p>Ahorro que varía con el uso · precio alto al contado</p></div>
  <div class="q"><b>O</b><h4>Oportunidades</h4><p>Sin competidor directo · vía legal para probar</p></div>
  <div class="q a"><b>A</b><h4>Amenazas</h4><p>Sin norma no hay venta · dólar y litio al alza</p></div></div>
 <div class="acciones" data-f="1"><p class="rot">Once estrategias, tres temas</p>
  <ol><li><b>01</b><span>Habilitación formal<small>proyecto experimental y convenios</small></span></li><li><b>02</b><span>Acceso comercial<small>modelos frecuentes, cuotas y kit a precio fijo</small></span></li><li><b>03</b><span>Conocimiento y escala<small>ahorro medido por un tercero y técnicos propios</small></span></li></ol></div>
</div></div>''' + fuente('Fuente: Elaboración propia con base en Weihrich (1982). The TOWS matrix.'),
    'Torres', 20,
    ['El FODA resume lo anterior. Las fortalezas son internas: la biblioteca de calibraciones y la formación propia de técnicos. Las debilidades: un ahorro que varía con el uso y un precio alto para pagar al contado. Las oportunidades: un segmento sin competidores directos y una vía legal para probar. Y las amenazas: la norma y el costo del kit.',
     '[Clic] El cruce da once estrategias en tres temas. Habilitación formal: el proyecto experimental y los convenios con una aseguradora y una planta de revisión. Acceso comercial: calibrar primero los modelos más frecuentes, pagar en cuotas con terceros y comprar el kit a precio fijo por doce meses. Y conocimiento y escala: medir el ahorro con un tercero y formar a nuestros técnicos.'],
    'Las amenazas son la norma y el costo del kit')

emb = [('Mercado total (TAM)', 4409729, 'autos y taxis a combustión del país', 1100), ('Mercado disponible (SAM)', 1685930, 'los mismos, en la Región Metropolitana', 900),
       ('Segmento de entrada', 73908, 'taxis, colectivos y autos de aplicación de alto kilometraje', 680),
       ('Meta en cinco años (SOM)', 2850, 'instalaciones: lo que el taller puede atender con los modelos calibrados', 300)]
eb = ''.join(f'<div data-f="{i}" style="display:flex;align-items:center;gap:32px;margin-bottom:34px"><div style="width:{w}px;height:110px;flex:none;background:{"var(--ac)" if i == 3 else ("var(--tinta-p)" if i == 2 else "#c8cace")};display:flex;align-items:center;padding-left:28px">'
             f'<b style="font:700 68px ArchivoC;color:{"#fff" if i in (2, 3) else "var(--tinta-p)"}">{f"{v:,}".replace(",", ".")}</b></div><div style="flex:1;min-width:0"><p style="font:500 28px ArchivoSC;letter-spacing:.08em;text-transform:uppercase;color:var(--fg)">{t}</p><p style="font:400 28px/1.3 Archivo;color:var(--mu);margin-top:4px">{d}</p></div></div>'
             for i, (t, v, d, w) in enumerate(emb))
lam('blanco', cab('02 · El mercado', 'TAM, SAM y SOM', 'Entrada: 73.908 autos laborales', 'y meta de 2.850 en cinco años') + f'<div class="zona" style="top:392px">{eb}</div>' +
    fuente('Fuentes: INE (2025). Parque de vehículos en circulación 2024; elaboración propia. Supuesto del equipo: 30% de los autos de aplicación son de alto kilometraje.'),
    'Torres', 25,
    ['El mercado total son 4.409.729 autos y taxis a combustión; el disponible, 1.685.930 en la Región Metropolitana.',
     '[Clic] Nuestro segmento de entrada son 73.908 vehículos de uso laboral de alto kilometraje. [Clic] Y nuestra meta son 2.850 instalaciones en cinco años, lo que el taller puede atender con los modelos calibrados.'],
    'Entrada: 73.908 autos laborales y meta de 2.850 en cinco años')

lam('negro', cab('02 · El modelo', 'Canvas', 'La biblioteca de calibraciones', 'une los nueve bloques del modelo') + '''
<div class="zona" style="top:396px"><div class="canvas">
 <div style="grid-column:1;grid-row:1/3"><h4>Socios clave</h4><p>Proveedores, 3CV (certificación vehicular), revisión técnica, aseguradoras y pagos</p></div>
 <div style="grid-column:2;grid-row:1"><h4>Actividades clave</h4><p>Calibrar, instalar y formar técnicos</p></div>
 <div style="grid-column:3;grid-row:1/3"><h4>Propuesta de valor</h4><p>Tu mismo auto, ahora híbrido: menos bencina, con el ahorro estimado antes de pagar</p></div>
 <div style="grid-column:4;grid-row:1"><h4>Relación</h4><p>Garantía e informe a tres meses</p></div>
 <div style="grid-column:5;grid-row:1/3"><h4>Segmentos</h4><p>Uso laboral de alto kilometraje en la RM</p></div>
 <div class="ac" style="grid-column:2;grid-row:2"><h4>Recurso clave</h4><p>Biblioteca de calibraciones<small>dinamómetro y técnicos habilitados</small></p></div>
 <div style="grid-column:4;grid-row:2"><h4>Canales</h4><p>Plataforma y taller; luego la Red Lumine</p></div>
 <div style="grid-column:1/3;grid-row:3"><h4>Costos</h4><p>Kit importado (variable) · personas y taller (fijo)</p></div>
 <div style="grid-column:3/6;grid-row:3"><h4>Ingresos</h4><p>Pago único por instalación, en cuotas con terceros · licencias a la red</p></div>
</div></div>''' + fuente('Fuente: Elaboración propia con base en Osterwalder y Pigneur (2012). Generación de modelos de negocio.'),
    'Torres', 20,
    ['El modelo de negocio se ordena en los nueve bloques del lienzo. Paga el dueño del auto, en un pago único por instalación, con cuotas a través de terceros: Lumine no da crédito directo. Llegamos por la plataforma comercial y el taller propio, y desde el tercer año por la Red Lumine.',
     'La pieza que une todo es la biblioteca de calibraciones: permite prometer un ahorro por modelo antes de instalar, no se compra en el mercado y se licencia a la red sin entregarla.'],
    'La biblioteca de calibraciones une los nueve bloques del modelo')

lam('blanco', cab('03 · La evidencia', 'Supuestos abiertos', 'Cinco preguntas abiertas', 'antes de invertir') + '''
<div class="zona"><div class="preguntas">
 <div><b>1</b><p>¿Quién hibridaría primero?</p></div><div><b>2</b><p>¿Qué pesa más: precio o confianza?</p></div>
 <div><b>3</b><p>¿Qué respaldos necesita para confiar?</p></div><div><b>4</b><p>¿Cuánto pagaría?</p></div><div><b>5</b><p>¿Cómo lo financiaría?</p></div></div>
 <div class="estado-p"><div><span class="rot" style="color:var(--mu)">Ya concluimos</span>El problema existe · nadie atiende al auto con años · la biblioteca sostiene el modelo</div>
  <div class="ac"><span class="rot">Todavía supuesto</span>Que el segmento pagaría, cuánto y cómo</div></div>
</div>''' + fuente('Fuente: Elaboración propia.'),
    'Torres', 20,
    ['Al cerrar el modelo teníamos respaldo secundario para la necesidad y el entorno, pero que el segmento pagaría, cuánto y cómo eran supuestos nuestros. Por eso, antes de definir el plan comercial, nos planteamos cinco preguntas: quién hibridaría primero, qué pesa más entre precio y confianza, qué respaldos necesita el cliente, cuánto pagaría y cómo lo financiaría.'],
    'Cinco preguntas abiertas antes de invertir')

et = [('Exploratoria', '4', '', 'entrevistas', 'Lenguaje y barreras del cliente'), ('Expertos', '5', '', 'especialistas', 'Condiciones técnicas y legales'),
      ('Encuesta', '196', 'de 201', 'respuestas válidas', 'Intención, precio y forma de pago'), ('En profundidad', '4', '', 'entrevistas', 'Interpretar los resultados')]
eh = ''.join(f'<div class="e{" ac" if i == 2 else ""}" style="left:{i * 456}px"{f" data-f={chr(34)}{i}{chr(34)}" if i else ""}><p class="n">{n}{f"<small>{sm}</small>" if sm else ""}</p><p class="u">{u}</p>'
             f'<i class="dot"></i><p class="nom">{i + 1} · {a}</p><p class="para">{c}</p></div>' for i, (a, n, sm, u, c) in enumerate(et))
lam('blanco', cab('03 · La evidencia', 'Diseño de la investigación', 'Investigamos en cuatro etapas,', 'de escuchar a medir') + f'''
<div class="zona"><p class="leyenda" style="margin:0 0 30px;max-width:none"><span class="rot" style="margin-right:16px">Objetivo</span>medir la disposición a adoptar la hibridación aditiva y qué la explica.</p>
 <div class="etapas" style="height:calc(100% - 92px)"><div class="eje-t"><i></i></div>{eh}</div></div>''' +
    fuente('Fuentes: Entrevistas a expertos, 2026; Encuesta del equipo, n = 196, 2026.'),
    'Torres', 25,
    ['El objetivo fue medir la disposición a adoptar la hibridación aditiva y qué la explica. Lo hicimos en cuatro etapas. Cuatro entrevistas exploratorias nos dieron el lenguaje y las barreras del cliente.',
     '[Clic] Cinco expertos fijaron las condiciones técnicas y legales. [Clic] Una encuesta de 201 respuestas, 196 válidas, midió intención, precio y forma de pago. [Clic] Y cuatro entrevistas en profundidad nos ayudaron a interpretar los resultados.'],
    'Investigamos en cuatro etapas, de escuchar a medir')

EXP = [('estado', 'Estado'), ('transporte', 'Transporte'), ('industria', 'Industria'), ('mecanica', 'Mecánica'), ('innovacion', 'Innovación')]
VALIDO = {'estado': 'La vía del proyecto experimental',
          'transporte': 'El seguimiento del ahorro a tres meses',
          'industria': 'Probar entre 30.000 y 50.000 km antes de vender',
          'mecanica': 'Seguridad, ABS y garantía de la batería',
          'innovacion': 'Sin comprensión no hay adopción'}
def logo_extra(k):
    # Segundo logo solo cuando el experto tiene dos afiliaciones vigentes (Gómez Sotta: UNAB y Santo Tomás).
    x = EXPERTOS[k].get('logo_extra')
    return f'<img class="logo-inst izq" src="expertos/{x["src"]}" alt="{x["alt"]}">' if x else ''
fi = ''.join(f'<div class="ficha"><div class="ph"><img class="foto" src="expertos/{k}-foto.jpg" alt=""><img class="logo-inst" src="expertos/{EXPERTOS[k].get('logo', k + '-logo.png')}" alt="{EXPERTOS[k]["institucion"]}">{logo_extra(k)}</div>'
             f'<p class="area">{a}</p><p class="nom">{EXPERTOS[k]["nombre"]}</p><p class="cargo">{EXPERTOS[k]["cargo"]}</p><p class="valido">{VALIDO[k]}</p></div>' for k, a in EXP)
lam('blanco', cab('03 · La evidencia', 'Expertos consultados', 'Cinco expertos, cinco miradas:', 'Estado, academia, industria y técnica') +
    f'<div class="zona" style="top:392px;bottom:120px"><div class="fichas">{fi}</div></div>' +
    fuente('Fuente: Entrevistas a expertos, 2026.'),
    'Torres', 35,
    ['Escuchamos a cinco especialistas, uno por área. Desde el Estado, {{estado.nombre}}, {{estado.cargo}}, validó la vía del proyecto experimental. Desde el transporte, {{transporte.nombre}}, el seguimiento del ahorro a tres meses. Desde la industria, {{industria.nombre}}, que ya hibrida camiones, la necesidad de probar antes de vender. Desde la mecánica, {{mecanica.nombre}}, la seguridad y la garantía de la batería. Y desde la innovación, {{innovacion.nombre}}, que sin comprensión no hay adopción.'],
    'Cinco expertos, cinco miradas: Estado, academia, industria y técnica')

# =========================================================================== 16 a 27 · Diego
lam('blanco', cab('03 · La evidencia', 'Conclusiones comunes', 'Los cinco coincidieron:', 'probar en autos reales antes de vender') + '''
<div class="zona"><div class="g2 b">
 <div><div class="rostros">''' + ''.join(f'<img src="expertos/{k}-foto.jpg" alt="" style="--d:{.1 + i * .1:.1f}s">' for i, (k, _) in enumerate(EXP)) + '''</div>
  <p class="prota" style="font-size:150px">5 <small>de 5</small></p><p class="leyenda">especialistas: probar en autos reales, con la medición de un tercero.</p></div>
 <div>''' + kpis([('Autorización por taller y modelo', 'Estado, mecánica y transporte', 1), ('La barrera: confianza en el ahorro', 'industria, innovación, transporte y mecánica', 1),
                   ('Garantía de la batería', 'mecánica, transporte e industria', 1)]).replace('<dt>', '<dt style="font:700 40px/1.1 ArchivoC">') + '''
  <p class="nota" data-f="2" style="margin-top:18px">Nos cuestionaron: los motores en rueda suelen ser de baja potencia y quedan expuestos.</p></div>
</div></div>''' + fuente('Fuente: Entrevistas a expertos, 2026.'),
    'Diego', 35,
    ['Los cinco expertos coincidieron en una conclusión: probar en autos reales antes de vender, con la medición de un tercero. La industria recomendó recorrer entre 30.000 y 50.000 kilómetros por auto.',
     '[Clic] También coincidieron en que la autorización se da por taller y por combinación de kit y modelo, en que la barrera es la confianza en el ahorro y en que la batería necesita garantía. [Clic] Y nos cuestionaron algo: los motores en rueda suelen ser de baja potencia y quedan expuestos. Lo respondemos con la garantía y con la prueba del proyecto experimental.'],
    'Los cinco coincidieron: probar en autos reales antes de vender')

hip = [('H1', 'La intención es mayor en el uso laboral', 'intención por tipo de uso'), ('H2', 'La intención no varía con edad ni género', 'intención por edad y género'),
       ('H3', 'El ahorro predomina, junto a otro motivo', 'valoración de motivos'), ('H4', 'La barrera es la confianza, no el precio', 'primera duda'),
       ('H5', 'El respaldo externo da más confianza', 'valoración de respaldos'), ('H6', 'Prefieren hibridar a las alternativas', 'elección frente a auto nuevo')]
hb = ''.join(f'<div><b>{a}</b><p>{b}</p><small>Se mide con: {c}</small></div>' for a, b, c in hip)
lam('blanco', cab('03 · La evidencia', 'Hipótesis', 'De lo que escuchamos salieron', 'seis hipótesis medibles') +
    f'<div class="zona"><div class="hip">{hb}</div></div>' +
    fuente('Fuente: Elaboración propia.'),
    'Diego', 20,
    ['De la segmentación y de lo que escuchamos salieron seis hipótesis, formuladas antes de ver los datos. Cada una se mide con una variable de la encuesta: la intención por tipo de uso, por edad y por género; la valoración de las motivaciones; la primera duda; la confianza que da cada respaldo, y la preferencia frente a un auto nuevo.'],
    'De lo que escuchamos salieron seis hipótesis medibles')

def waffle():
    # 196 respuestas válidas en un cuadrado de 14 x 14 (sin un cuadro suelto); las 5 descartadas van en la leyenda.
    out = ['<svg class="svg waffle" viewBox="0 0 488 488" width="488" height="488" aria-hidden="true">']
    for i in range(196):
        c, r = i % 14, i // 14; cl = 'l' if i < 111 else 'p'
        out.append(f'<rect x="{c * 35}" y="{r * 35}" width="28" height="28" class="{cl}" style="--d:{.15 + i * .004:.3f}s"/>')
    return ''.join(out) + '</svg>'
lam('blanco', cab('03 · La evidencia', 'Etapa cuantitativa', '196 conductores encuestados,', 'con cuotas por tipo de uso') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:488px 1fr;gap:120px">
 <div>{waffle()}</div>
 <div class="leyenda-w"><div><i style="background:var(--ac)"></i><b>111</b><span>uso laboral</span></div><div><i style="background:var(--fg);opacity:.78"></i><b>85</b><span>uso particular</span></div>
  <div><i style="border:2px solid var(--mu)"></i><b style="color:var(--mu)">5</b><span>descartadas, de 201 respuestas en línea</span></div>
  <p class="nota" data-f="1" style="margin-top:18px;font-size:30px">No probabilística: una aleatoria habría exigido 385 casos. Resultados indicativos.</p></div>
</div></div>''' + fuente('Fuente: Encuesta del equipo, n = 196, 2026.'),
    'Diego', 20,
    ['La encuesta tuvo 33 preguntas en línea, entre el 15 de octubre y el 12 de noviembre. Usamos cuotas, con al menos 40 casos de uso laboral y 40 particulares. De 201 respuestas quedaron 196 válidas.',
     '[Clic] La muestra no es probabilística: una aleatoria habría exigido 385 casos y no existe un listado de conductores. Por eso leemos los resultados como indicativos.'],
    '196 conductores encuestados, con cuotas por tipo de uso')

ver = [('H1', 'Respaldada', '69,4% frente a 41,2% (p < 0,001)', 1), ('H2', 'Sin diferencia', 'edad y género no la explican', 1), ('H3', 'Respaldada', 'ahorro: 4,40 de 5', 1),
       ('H4', 'No se cumplió', 'precio y daño empatan: 60 y 60', 2), ('H5', 'No se cumplió', 'garantía escrita 4,13 frente a 3,96', 2), ('H6', 'Respaldada', '89,3% de los interesados', 2)]
vb = ''.join(f'<tr data-f="{f}"><td class="num" style="color:var(--ac)">{a}</td><td style="font-weight:700;color:{"var(--ac)" if b == "Respaldada" else "var(--fg)"}">{b}</td><td style="color:var(--mu)">{c}</td></tr>' for a, b, c, f in ver)
barras = columnas([69.4, 41.2], ['Uso laboral', 'Particular'], w=600, h=380, vmin=0, vmax=80, sufijo='%', clases=['bar', 'bar g'])
lam('blanco', cab('03 · La evidencia', 'Medimos y encontramos', 'El uso laboral quiere más:', '69,4% frente a 41,2%') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:600px 1fr;gap:80px">
 <div><p class="rot">Instalaría el kit</p>{barras}
  <p class="nota km-nota" data-f="1">Lo explica el kilometraje: con 4.000 km o más al mes, razón de probabilidades de 2,59, y el tipo de uso deja de ser significativo</p></div>
 <table class="tabla g"><tr><th></th><th>Resultado</th><th>Dato</th></tr>{vb}</table>
</div></div>''' + fuente(F_ENC),
    'Diego', 40,
    ['Medimos y encontramos que el uso laboral tiene más intención de instalar: 69,4% frente a 41,2% en los particulares, una diferencia significativa. La intención no varió con la edad ni con el género, y el ahorro fue la motivación mejor valorada, con 4,40 de 5.',
     '[Clic] Dos hipótesis no se cumplieron: el precio empató con el temor a dañar el auto como primera duda, y la garantía escrita dio más confianza que el respaldo externo. Entre los interesados, el 89,3% prefiere hibridar a cambiar de auto.'],
    'El uso laboral quiere más: 69,4% frente a 41,2%')

inte = [('Probar antes de vender', 'Precio y daño empatan como primera duda', 'Vender con el ahorro medido'),
        ('Garantía de la batería', 'Garantía escrita: 4,13 de 5', 'Garantía al centro de la oferta'),
        ('El cliente necesita financiamiento', 'Plus: aceptación entre 27% y 52%', 'Pago en cuotas con terceros')]
ib = ''.join(''.join(f'<div class="{k}"{f" data-f={chr(34)}{i}{chr(34)}" if i else ""}>{t}</div>' for k, t in (('c', a), ('f', '→'), ('c', b), ('f', '→'), ('d', c))) for i, (a, b, c) in enumerate(inte))
lam('blanco', cab('03 · La evidencia', 'Conclusión integrada', 'Pagarían si pueden financiarlo', 'y si ven el ahorro medido') +
    f'<div class="zona"><div class="cruce"><div class="h">Expertos</div><div class="h" style="border:0"></div><div class="h">Encuesta</div><div class="h" style="border:0"></div><div class="h">Decisión</div>{ib}</div></div>' +
    fuente('Fuentes: Entrevistas a expertos, 2026; Encuesta del equipo, n = 196, 2026.'),
    'Diego', 25,
    ['Al cruzar ambas etapas, la conclusión es una: el segmento pagaría si puede financiarlo y si ve el ahorro medido. Expertos y encuesta coinciden en probar antes de vender. [Clic] Coinciden en la garantía. [Clic] Y en el financiamiento: la aceptación de Plus queda entre 27% y 52%.',
     'Difieren en algo: los expertos ponían la confianza como barrera principal y la encuesta mostró que el precio pesa igual. Por eso comunicamos precio y evidencia juntos.'],
    'Pagarían si pueden financiarlo y si ven el ahorro medido')

lam('negro', cab('03 · La evidencia', 'Qué cambió en el proyecto', 'La evidencia cambió', 'cinco decisiones del plan') + '''
<div class="zona"><div class="cambios">
 <div><p class="k">1</p><h3>Se mantuvo</h3><ul><li>Prioridad del uso laboral</li></ul></div>
 <div class="ac" data-f="1"><p class="k">5</p><h3>Se modificaron</h3><ul><li>Vender después de medir</li><li>Ahorro informado con un intervalo</li><li>Foco en la intensidad de uso</li><li>Garantía de batería al centro</li><li>Mensaje según el perfil</li></ul></div>
 <div data-f="2"><p class="k">2</p><h3>Se descartaron</h3><ul><li>Segmentar por edad o género</li><li>Leer la preferencia como participación</li></ul></div>
</div></div>''' + fuente('Fuente: Elaboración propia con base en Entrevistas a expertos, 2026, y Encuesta del equipo, n = 196, 2026.'),
    'Diego', 25,
    ['La evidencia cambió el plan. Mantuvimos la prioridad del uso laboral.',
     '[Clic] Modificamos cinco decisiones: la venta parte después de medir en el proyecto experimental; el ahorro se informa con un intervalo, según el kilometraje; el foco está en la intensidad de uso; la garantía de la batería pasa al centro de la oferta, y el mensaje cambia según el perfil. [Clic] Y descartamos segmentar por edad o género.'],
    'La evidencia cambió cinco decisiones del plan')

lam('negro', cab('04 · El plan', 'Objetivos de marketing', 'Meta del primer año: 270 autos', 'y la promesa cumplida en 80%') + '''
<div class="zona"><div class="g2" style="grid-template-columns:600px 1fr;gap:56px">
 <div><p class="rot">Instalaciones del primer año</p><p class="prota" style="font-size:230px;color:var(--celeste)">''' + cuenta(270, esp=.3) + '''</p>
  <p class="leyenda">con una conversión que sube de 15% a 30% al mes 12.</p>
  <p class="leyenda" style="color:var(--gris);font-size:28px;margin-top:24px">Segmento: el dueño de un auto de alto kilometraje urbano en la RM.</p></div>
 <div data-f="1" style="display:grid;grid-template-columns:repeat(3,1fr);gap:28px;align-content:center">''' + ''.join(
    f'<div style="text-align:center"><svg class="anillo" viewBox="0 0 240 240" width="300" height="300"><circle cx="120" cy="120" r="100" class="fondo-a"/>'
    f'<circle cx="120" cy="120" r="100" class="val" pathLength="1" style="--v:{v / 100}" transform="rotate(-90 120 120)"/><text x="120" y="146" text-anchor="middle">{v}<tspan class="pcs">%</tspan></text></svg>'
    f'<p class="leyenda" style="font-size:28px;color:var(--suave);margin-top:12px">{t}</p></div>'
    for v, t in ((60, 'de las ventas en Plus'), (80, 'de clientes con el ahorro mínimo, a tres meses'), (80, 'de notas 4 o 5 en confianza'))) + '''</div>
</div></div>''' +
    fuente('Fuente: Elaboración propia con base en Kaplan y Norton (1997 y 2004). Cuadro de mando integral; Mapas estratégicos.'),
    'Diego', 25,
    ['Con segmentación concentrada en el dueño de un auto de alto kilometraje urbano, el objetivo general es instalar y certificar 2.850 kits en cinco años con un ahorro medido en cada uno. Para el primer año: 270 instalaciones, con una conversión que sube de 15% a 30% al mes 12.',
     '[Clic] Que Plus llegue al 60% de las ventas; que al menos el 80% de los clientes cumpla el ahorro mínimo informado a los tres meses, y al menos 80% de notas 4 o 5 en confianza.'],
    'Meta del primer año: 270 autos y la promesa cumplida en 80%')

ans = '''<svg class="svg" viewBox="0 0 760 500" width="760" height="500"><defs><marker id="fa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="12" markerHeight="12" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#22b8f0"/></marker></defs>
<text x="290" y="24" text-anchor="middle" class="et">Producto existente</text><text x="600" y="24" text-anchor="middle" class="et">Producto nuevo</text>
<text x="16" y="160" class="et" transform="rotate(-90 16 160)" text-anchor="middle">Mercado existente</text><text x="16" y="380" class="et" transform="rotate(-90 16 380)" text-anchor="middle">Mercado nuevo</text>
<rect x="140" y="44" width="300" height="220" fill="none" stroke="var(--ln)"/><rect x="450" y="44" width="300" height="220" fill="rgba(34,184,240,.16)" stroke="#22b8f0" stroke-width="2"/>
<rect x="140" y="274" width="300" height="220" fill="none" stroke="var(--ln)"/><rect x="450" y="274" width="300" height="220" fill="none" stroke="var(--ln)"/>
<text x="290" y="150" text-anchor="middle" class="et fg" style="font-size:28px">Penetración</text><text x="290" y="186" text-anchor="middle" class="et">año 2</text>
<text x="600" y="150" text-anchor="middle" class="et fg" style="font-size:28px">Desarrollo de producto</text><text x="600" y="186" text-anchor="middle" class="et" style="fill:#22b8f0">entrada</text>
<text x="290" y="380" text-anchor="middle" class="et">Desarrollo de mercado</text>
<text x="600" y="376" text-anchor="middle" class="et fg" style="font-size:28px">Diversificación</text><text x="600" y="412" text-anchor="middle" class="et">relacionada</text><text x="600" y="446" text-anchor="middle" class="et">Red Lumine, año 3</text>
<path d="M520 210 C440 236 380 236 330 210" fill="none" stroke="#22b8f0" stroke-width="3" marker-end="url(#fa)"/><path d="M330 214 C410 290 500 300 546 318" fill="none" stroke="#22b8f0" stroke-width="3" marker-end="url(#fa)"/></svg>'''
mapa = '''<svg class="svg" viewBox="0 0 800 512" width="800" height="512"><line x1="90" y1="440" x2="780" y2="440" class="eje0"/><line x1="90" y1="20" x2="90" y2="440" class="eje0"/>
<text x="435" y="504" text-anchor="middle" class="et">antigüedad del auto que admite</text><text x="30" y="230" class="et" transform="rotate(-90 30 230)" text-anchor="middle">inversión inicial</text>
<text x="200" y="468" text-anchor="middle" class="et">auto nuevo</text><text x="440" y="468" text-anchor="middle" class="et">hasta 7 años</text><text x="680" y="468" text-anchor="middle" class="et">sin límite</text>
<circle cx="200" cy="70" r="14" fill="var(--mu)"/><text x="222" y="62" class="et fg">MG 3 Hybrid · $16.990.000</text>
<circle cx="200" cy="140" r="14" fill="var(--mu)"/><text x="222" y="132" class="et fg">Eléctrico · $13.990.000</text>
<circle cx="440" cy="395" r="14" fill="var(--mu)"/><text x="440" y="366" text-anchor="middle" class="et fg">Gas: menor costo</text>
<circle cx="680" cy="320" r="20" fill="#22b8f0"/><text x="680" y="282" text-anchor="middle" class="vl ac">Lumine</text><text x="680" y="372" text-anchor="middle" class="et fg">$4,6 a $5,3 M</text></svg>'''
lam('negro', cab('04 · El plan', 'Ansoff y posicionamiento', 'Entrada con producto nuevo,', 'crecimiento por profundidad') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:760px 1fr;gap:60px"><div>{ans}</div><div data-f="1">{mapa}</div></div></div>''' +
    fuente('Fuente: Elaboración propia con base en Ansoff (1957), BioBioChile (2026), Gasco (s.f.), Autofact (2026) y Autocosmos (2026).'),
    'Diego', 25,
    ['Entramos con desarrollo de producto: el mercado ya busca gastar menos, pero no existe hibridación aditiva para autos livianos en Chile. Desde el segundo año crecemos por penetración, con más instalaciones sobre cada modelo ya calibrado: crecemos por profundidad. Desde el tercero sumamos la Red Lumine, una diversificación relacionada.',
     '[Clic] En el mapa de posicionamiento quedamos solos en la franja de los autos que se conservan sin límite de antigüedad, con una inversión de $4,6 a $5,3 millones, entre un cuarto y un tercio del híbrido nuevo.'],
    'Entrada con producto nuevo, crecimiento por profundidad')

mix = [('Producto', 'tres niveles', 'Esencial o Plus; batería con 3 años de garantía', 0),
       ('Precio', 'basado en el valor', '$4.590.000 y $5.290.000 con IVA', 0),
       ('Plaza', 'directa, luego red', 'Taller propio y plataforma; red desde el año 3', 1),
       ('Promoción', 'educativa', 'Casos con ahorro medido', 1),
       ('Personas', 'desarrollo propio', 'Dúos formados con Lumine Habilita', 2),
       ('Procesos', 'estandarización', 'Un procedimiento por modelo', 2),
       ('Evidencia física', 'medición', 'Informe de ahorro a tres meses', 2)]
mb = ''.join(f'<div{" data-f=" + chr(34) + str(f) + chr(34) if f else ""}><h4>{a}</h4><i>{b}</i><p>{c}</p></div>' for a, b, c, f in mix)
mb += '<div class="une" data-f="2" style="padding:14px 12px"><h4 style="color:var(--celeste);letter-spacing:.1em">Plataforma comercial</h4><p>Une plaza, promoción, procesos y evidencia física</p></div>'
lam('negro', cab('04 · El plan', 'Mix de marketing · 7P', 'Cada variable del mix', 'responde a una duda que medimos') +
    f'<div class="zona"><div class="mix">{mb}</div></div>' +
    fuente('Fuente: Elaboración propia.'),
    'Diego', 35,
    ['Cada variable del mix responde a lo que medimos. Producto: Esencial o Plus, con garantía de tres años para la batería y dos para el resto. Precio, basado en el valor para el cliente: $4.590.000 y $5.290.000 con IVA; el colectivo de referencia recupera Plus en 34,5 meses y su ahorro cubre la cuota de un crédito a 48 meses.',
     '[Clic] Plaza: el taller propio y la plataforma comercial; desde el tercer año, la red. Promoción educativa, con casos medidos. [Clic] Personas formadas por nosotros, procesos estandarizados y, como evidencia física, el informe a tres meses. La plataforma comercial une plaza, promoción, procesos y evidencia física.'],
    'Cada variable del mix responde a una duda que medimos')

def resultado(poster, pasos_, marca_, qr, url_txt):
    pz = ''.join(f'<div class="paso"{f" data-f={chr(34)}{i}{chr(34)}" if i else ""}><b>{i + 1}</b><div><h4>{a}</h4><p>{b}</p></div></div>' for i, (a, b) in enumerate(pasos_))
    return (f'<div class="zona"><div class="pantalla"><img src="img/{poster}" alt=""></div>'
            f'<div class="pasos-r">{pz}<span class="marca">{marca_}</span>'
            f'<div class="qr-r"><img src="recursos/{qr}" alt=""><p>Pruébala<br><b>{url_txt}</b></p></div></div></div>')
VIDEO_BOX = {'x': 5.0, 'y': 37.037, 'w': 54.167, 'h': 54.167}
QR_BOX = {'x': 61.458, 'y': 78.704, 'w': 7.292}
lam('negro', cab('04 · El plan', 'Resultado de la estrategia comercial', 'La puerta del canal directo', 'ya está construida') +
    resultado('pagina-poster.jpg', [('Conoce', 'la propuesta y casos con ahorro medido'), ('Calcula', 'su ahorro según modelo y kilometraje'),
                                    ('Verifica', 'si su auto es compatible'), ('Agenda', 'el diagnóstico en el taller')],
              'Ahorro referencial, no garantizado', 'qr-ventas.svg', 'diegoaam0109-ux.github.io/lumine/ventas') +
    fuente('Fuente: Elaboración propia. Plataforma comercial de Lumine Motors, prototipo funcional.'),
    'Diego', 25,
    ['Esa mezcla ya tiene su herramienta. La plataforma comercial, que ya desarrollamos, es la puerta de entrada del canal directo: el conductor conoce la propuesta, calcula su ahorro con el estimador según su modelo y su kilometraje, [Clic] verifica si su auto es compatible [Clic] y agenda un diagnóstico. [Clic] El estimador entrega una referencia, no un ahorro garantizado. Pueden probarla con el código.'],
    'La puerta del canal directo ya está construida',
    extra={'video': {'src': '../fase3/video/pagina.mp4', 'box': VIDEO_BOX},
           'qr': {'src': 'recursos/qr-ventas.svg', 'url': 'https://diegoaam0109-ux.github.io/lumine/ventas/', 'box': QR_BOX, 'label': '', 'alt': 'QR a la plataforma comercial de Lumine'}})

col_inst = columnas([270, 505, 640, 650, 785], ['Año 1', 'Año 2', 'Año 3', 'Año 4', 'Año 5'], w=1000, h=480, vmin=0, vmax=900, dec=0)
lam('negro', cab('04 · El plan', 'Demanda y presupuesto', 'La captación limita las ventas,', 'no el tamaño del mercado') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1000px 1fr;gap:64px">
 <div><p class="rot">Instalaciones por año</p>{col_inst}</div>
 <div>{kpis([('$1.113,6 → $3.393,5 <small>M</small>', 'ingresos del año 1 al año 5', 1), ('$10.000', 'por cotización; conversión de 15% a 30%', 1),
            ('$273,1 <small>M</small>', 'presupuesto de marketing en cinco años: 2,3% de los ingresos', 2)])}</div>
</div></div>''' + fuente(F_INF),
    'Diego', 25,
    ['Las ventas se estiman de abajo hacia arriba. Así llegamos a 270 instalaciones el primer año y 785 el quinto. El mercado no es el límite: instalaríamos entre 44% y 57% de la demanda atendible.',
     '[Clic] En pesos, los ingresos pasan de $1.113,6 a $3.393,5 millones. La pauta digital genera cotizaciones a unos $10.000 cada una, solo de modelos calibrados, y la conversión sube de 15% a 30%. [Clic] El presupuesto de marketing suma $273,1 millones, 2,3% de los ingresos.'],
    'La captación limita las ventas, no el tamaño del mercado')

flujo = [('Cotización y asesoría', 'verificador y estimador de ahorro'), ('Instalación', '4 controles: apto · masa y reparto · aislación · frenado'),
         ('Certificación y entrega', 'firma el Responsable Técnico'), ('Posventa', 'informe de ahorro a tres meses')]
fb = ''.join(f'<div class="tarjeta{" ac" if i == 1 else ""}"><h3>{i + 1} · {a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(flujo))
lam('blanco', cab('04 · El plan', 'Operaciones', 'Un auto por jornada de dúo,', 'con cuatro controles') + f'''
{foto('duo-taller-claro', 'position:absolute;right:96px;top:596px;width:660px;height:354px;z-index:1')}
<div class="zona"><div class="tarjetas t-una" style="grid-template-columns:repeat(4,1fr)">{fb}</div>
 <div style="position:absolute;left:0;bottom:0;width:1000px">{kpis([('8,4 h', 'por auto: una jornada de dúo', 1), ('15 autos', 'al mes por dúo; uso de 70% a 73%', 1), ('Dúos y kits', 'ponen el límite diario', 2)]).replace('<dl class="kpis">', '<dl class="kpis" style="display:grid;grid-template-columns:repeat(3,1fr);gap:36px">')}</div>
</div>''' +
    fuente('Fuente: Elaboración propia. Tiempos: estimación del equipo.'),
    'Diego', 20,
    ['Seguimos un auto desde la cotización hasta la posventa. El verificador confirma que el modelo está calibrado y el estimador entrega su ahorro. En el taller, un dúo interviene el auto en una jornada, con cuatro controles que detienen el avance: que el auto sea apto, la masa y el reparto entre ejes, la aislación de alta tensión y el frenado en el dinamómetro. El Responsable Técnico firma el certificado.',
     '[Clic] Son 8,4 horas por auto; un dúo instala 15 autos al mes y usaríamos entre 70% y 73% de la capacidad. En la operación diaria, el límite lo ponen las horas de los dúos y la llegada de los kits.'],
    'Un auto por jornada de dúo, con cuatro controles')

lam('blanco', cab('04 · El plan', 'Recursos humanos · Organigrama y dotación', 'Estructura simple,', 'con técnicos formados en casa') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1080px 1fr;gap:48px">
 <figure class="org-l"><img src="img/anexos/organigrama.png" alt="Organigrama de Lumine Motors"></figure>
 <div><div data-f="1"><p class="prota" style="font-size:120px">24 <small>de 39</small></p><p class="leyenda" style="font-size:28px;margin-top:6px">competencias del técnico que ninguna formación en Chile entrega hoy <span class="marca">estimación</span></p></div>
  <div data-f="2" style="margin-top:22px"><p class="rot">Personas al cierre de cada año</p>{columnas([13, 15, 19, 24, 25], ['A1', 'A2', 'A3', 'A4', 'A5'], w=600, h=250, vmin=0, vmax=30, dec=0)}</div></div>
</div></div>''' + fuente('Fuente: Elaboración propia con base en Mintzberg y Observatorio Laboral Metropolitano et al. (2020).'),
    'Diego', 20,
    ['(guion en guion.py)'],
    'Estructura simple, con técnicos formados en casa')

lam('negro', cab('04 · El plan', 'Resultado de la estrategia de personas', 'La formación propia ya tiene', 'su plataforma: Lumine Habilita') +
    resultado('habilita-poster.jpg', [('Selecciona', 'prueba, jornada técnica y entrevista'), ('Forma', 'avanza solo al demostrar lo anterior'),
                                      ('Valida', 'la seguridad, con un evaluador externo'), ('Escala', 'suscripción de la red por técnico')],
              'Prototipo demostrable', 'qr-habilita.svg', 'diegoaam0109-ux.github.io/lumine/habilita') +
    fuente('Fuente: Elaboración propia con base en Bloom (1968) y DGUV (2021). Lumine Habilita, prototipo funcional.'),
    'Lukas', 25,
    ['Gracias, Diego. La formación propia también ya tiene su plataforma: Lumine Habilita. Selecciona con una prueba de fundamentos, una jornada técnica y una entrevista, [Clic] y el técnico avanza solo cuando demuestra lo anterior. [Clic] La seguridad eléctrica la valida un evaluador externo, [Clic] y la red pagaría una suscripción por cada técnico. Pueden probarla con el código.'],
    'La formación propia ya tiene su plataforma: Lumine Habilita',
    extra={'video': {'src': '../fase3/video/habilita.mp4', 'box': VIDEO_BOX},
           'qr': {'src': 'recursos/qr-habilita.svg', 'url': 'https://diegoaam0109-ux.github.io/lumine/habilita/', 'box': QR_BOX, 'label': '', 'alt': 'QR a la demostración de Lumine Habilita'}})

# =========================================================================== 28 a 39 · Lukas
def gantt():
    X0, X1 = 380, 1720; meses = 84  # enero de 2027 a diciembre de 2033
    X = lambda m: X0 + (X1 - X0) * m / meses
    out = ['<svg class="svg" viewBox="0 0 1728 520" width="1728" height="520">']
    for a in range(8):
        out.append(f'<line x1="{X(a * 12):.0f}" y1="0" x2="{X(a * 12):.0f}" y2="470" class="eje"/>' + (f'<text x="{X(a * 12) + 8:.0f}" y="28" class="et fg">{2027 + a}</text>' if a < 7 else ''))
    filas = [('Proyecto experimental', '3 autos, sin cobro', [(0, 12, 'D.S. 67')], None, 0),
             ('Norma (supuesto)', 'que incluya los sistemas aditivos', [], (12, 'ene. 2028'), 0),
             ('Preapertura', 'local, equipos y primer dúo', [(12, 18, '$218,6 M')], None, 1),
             ('Operación del taller', 'apertura en julio de 2028', [(18, 30, '1 a 4 dúos'), (30, 42, ''), (42, 54, '5 dúos'), (54, 66, ''), (66, 78, '6 dúos')], None, 1),
             ('Red Lumine', 'desde el año 3', [(42, 54, '3'), (54, 66, '8'), (66, 78, '16 talleres')], None, 2)]
    for i, (t, s, barras, hito, f) in enumerate(filas):
        y = 52 + i * 84
        g = f'<g data-f="{f}">' if f else '<g>'
        g += f'<text x="0" y="{y + 30}" class="et fg" style="font-size:28px">{t}</text><text x="0" y="{y + 60}" class="et">{s}</text>'
        for j, (a, b, lab) in enumerate(barras):
            cl = 'bar' if i >= 3 else 'bar g'
            g += f'<rect x="{X(a) + 2:.0f}" y="{y + 12}" width="{X(b) - X(a) - 4:.0f}" height="44" class="{cl} bx" style="--d:{.2 + j * .12:.2f}s;opacity:{1 - (j % 2) * .25}"/>'
            if lab: g += f'<text x="{X(a) + 12:.0f}" y="{y + 44}" class="vl" style="fill:{"#031015" if i >= 3 else "#fff"};font-size:28px">{lab}</text>'
        if hito:
            m, lab = hito; x = X(m)
            g += f'<path d="M{x:.0f} {y + 10} l24 24 l-24 24 l-24 -24 Z" fill="var(--fd)" stroke="var(--fg)" stroke-width="3"/>' + (f'<text x="{x + 34:.0f}" y="{y + 44}" class="et fg">{lab}</text>' if lab else '')
        out.append(g + '</g>')
    out.append(f'<g data-f="1"><line x1="{X(18):.0f}" y1="40" x2="{X(18):.0f}" y2="480" stroke="var(--ac)" stroke-width="3" stroke-dasharray="10 8"/>'
               f'<text x="{X(18) + 12:.0f}" y="506" class="et" style="fill:var(--ac)">Se abre solo con la norma publicada</text></g></svg>')
    return ''.join(out)
lam('blanco', cab('04 · El plan', 'Implementación · Carta Gantt', 'Primero probar, luego normar', 'y recién después abrir') +
    f'<div class="zona" style="top:384px;bottom:120px">{gantt()}<p class="leyenda" data-f="2" style="position:absolute;left:0;right:0;bottom:6px;max-width:none;font-size:28px">'
    f'<span class="rot" style="margin-right:14px">Presupuesto</span>Preapertura $218,6 M · Año 1: personas $160,6 M y gasto de operación del taller $66,1 M</p></div>' +
    fuente('Fuente: Elaboración propia con base en el Decreto Supremo N° 67 de 2020. Fecha de la norma: supuesto del equipo.'),
    'Lukas', 35,
    ['La implementación sigue una secuencia: probar, normar y recién después abrir. En 2027, el proyecto experimental bajo el Decreto 67 prueba el kit en tres autos, sin cobrar, y postularía a un fondo público de investigación y desarrollo, el Startup CTCI de la ANID. Suponemos la norma en enero de 2028.',
     '[Clic] Con ella parte una preapertura de seis meses que desembolsa $218,6 millones, y el taller abriría en julio de 2028 con un dúo, hasta llegar a cuatro en el décimo mes. El primer año, las personas cuestan $160,6 millones y el local, $66,1. [Clic] Desde el tercer año, la Red Lumine suma 3, 8 y 16 talleres.'],
    'Primero probar, luego normar y recién después abrir')

seg = [(88.4, 'Equipos', 'dinamómetro, local y bodega'), (77.0, 'Puesta en marcha y software', ''), (230.4, 'Capital de trabajo', 'kits pagados y déficit de la caja'), (6.3, '', '')]
tot = 402.1; W = 1728; xs = 0; sb = ['<svg class="svg" viewBox="0 0 1728 310" width="1728" height="310">']
for i, (v, t, d) in enumerate(seg):
    w = W * v / tot
    sb.append(f'<rect x="{xs:.0f}" y="10" width="{w - 4:.0f}" height="170" class="{"bar" if i == 2 else "bar g"} bx" style="--d:{.3 + i * .15:.2f}s"/>')
    if t:
        sb.append(f'<text x="{xs + 4:.0f}" y="228" class="vl" style="font-size:44px">${str(v).replace(".", ",")} M</text><text x="{xs + 4:.0f}" y="266" class="et fg">{t}</text><text x="{xs + 4:.0f}" y="298" class="et">{d}</text>')
    xs += w
sb.append('</svg>')
lam('blanco', cab('05 · Los números', 'Inversión inicial', 'Abrir el taller exige', '$402,1 millones en el año 0') + f'''
<div class="zona"><p class="prota" style="font-size:150px">${cuenta(402.1, 1, esp=.3)} <small>millones</small></p><div style="margin-top:24px">{''.join(sb)}</div>
 <p class="leyenda" style="font-size:26px;max-width:none">Más garantía de arriendo ($3,6 M) y costo financiero del calendario ($2,7 M).</p></div>''' +
    fuente(F_INF),
    'Lukas', 25,
    ['Primero, lo que necesita el proyecto. Abrir el taller exige $402,1 millones en el año cero. $88,4 millones son equipos, y la partida mayor es el dinamómetro de chasis, que alimenta la biblioteca de calibraciones. $77,0 millones son la puesta en marcha y el software. Y $230,4 millones son capital de trabajo.'],
    'Abrir el taller exige $402,1 millones en el año 0')

caja = [-218.6, -244.6, -269.1, -298.0, -311.0, -346.0, -379.9, -370.9, -390.1, -387.7, -412.0, -405.6, -402.4]
def linea_caja():
    w, h = 1200, 470; X = lambda m: 70 + m * (w - 110) / 12; Y = lambda v: 30 + (-v - 200) / 230 * (h - 90)
    pts = ' '.join(f'{X(m):.0f},{Y(v):.0f}' for m, v in enumerate(caja))
    s = [f'<svg class="svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    for v in (-200, -300, -400):
        s.append(f'<line x1="60" y1="{Y(v):.0f}" x2="{w - 30}" y2="{Y(v):.0f}" class="eje"/><text x="50" y="{Y(v) + 8:.0f}" text-anchor="end" class="et">{str(v).replace("-", "−")}</text>')
    for m in range(13):
        s.append(f'<text x="{X(m):.0f}" y="{h - 12}" text-anchor="middle" class="et">{m}</text>')
    s.append(f'<polygon points="{X(0):.0f},{Y(-200):.0f} {pts} {X(12):.0f},{Y(-200):.0f}" class="area"/><polyline points="{pts}" class="linea" pathLength="1"/>')
    s.append(f'<g data-f="1"><circle cx="{X(10):.0f}" cy="{Y(-412.0):.0f}" r="12" class="punto"/><text x="{X(10):.0f}" y="{Y(-412.0) + 50:.0f}" text-anchor="middle" class="vl ac">mes 10</text></g></svg>')
    return ''.join(s)
lam('blanco', cab('05 · Los números', 'Capital de trabajo', 'La caja toca fondo', 'en el décimo mes de operación') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1200px 1fr;gap:56px">
 <div><p class="rot">Caja acumulada del primer año, millones</p>{linea_caja()}</div>
 <div>{kpis([('$180,8 <small>M</small>', 'el mayor déficit de la caja operativa', 1), ('2 meses', 'viaja el kit: se paga al pedir y al embarcar; el cliente paga al instalar', 2)])}</div>
</div></div>''' + fuente('Fuente: Elaboración propia con base en Sapag Chain et al. (2014). Preparación y evaluación de proyectos.'),
    'Lukas', 30,
    ['El capital de trabajo se calculó con el déficit acumulado máximo, mes a mes. La caja parte con los desembolsos de la preapertura y toca fondo en el décimo mes de operación.',
     '[Clic] El mayor déficit operativo llega a $180,8 millones. [Clic] La causa es el ciclo del kit: lo pagamos al pedirlo y al embarcarlo, viaja cerca de dos meses, y el cliente paga el saldo recién al instalar.'],
    'La caja toca fondo en el décimo mes de operación')

wf = '''<svg class="svg" viewBox="0 0 1100 470" width="1100" height="470">''' + RAYADO + '''<line x1="0" y1="420" x2="1100" y2="420" class="eje0"/>
<rect x="40" y="40" width="230" height="380" class="bar g by"/><text x="155" y="26" text-anchor="middle" class="vl">$4.210.084</text><text x="155" y="458" text-anchor="middle" class="et fg">Ingreso neto</text>
<rect x="320" y="40" width="230" height="292" class="bar byn" style="--d:.5s"/><text x="435" y="200" text-anchor="middle" class="vl" style="fill:#031015;font-size:48px">76,8%</text><text x="435" y="458" text-anchor="middle" class="et fg">Kit · $3,23 M</text>
<g data-f="1"><rect x="600" y="332" width="230" height="18" class="bar n"/><text x="715" y="458" text-anchor="middle" class="et">Otros variables</text>
<rect x="880" y="350" width="200" height="70" class="bar h"/><text x="980" y="336" text-anchor="middle" class="vl ac">$0,78 M</text><text x="980" y="458" text-anchor="middle" class="et fg">Margen</text></g></svg>'''
lam('blanco', cab('05 · Los números', 'Ingresos y costos', 'De cada $100 de ingreso,', 'el kit se lleva $76,8') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1100px 1fr;gap:60px"><div><p class="rot">Por instalación, mezcla 40% Esencial y 60% Plus</p><div style="margin-top:22px">{wf}</div></div>
 <div>{foto('kit-claro', 'height:300px;margin-top:-10px')}<p class="leyenda" style="font-size:30px">Costeado pieza por pieza, sin descuentos por volumen.</p>
  <p class="nota" data-f="1" style="margin-top:18px;font-size:30px">Margen de contribución desde el año 3, después de garantía, medios de pago y comisiones.</p></div></div></div>''' +
    fuente('Fuente: Elaboración propia con base en Servicio de Impuestos Internos (2026). Dólar observado 2026.'),
    'Lukas', 30,
    ['Por instalación entran $4.210.084 netos, ponderando 40% Esencial y 60% Plus. El kit cuesta $3,23 millones en esa mezcla: de cada $100 de ingreso, se lleva $76,8. Lo costeamos pieza por pieza, al precio publicado más bajo entre las opciones que cumplen la ficha técnica, sin descuentos por volumen.',
     '[Clic] Después de la garantía, los medios de pago y las comisiones, quedan $0,78 millones de margen de contribución por instalación desde el tercer año.'],
    'De cada $100 de ingreso, el kit se lleva $76,8')

fp = columnas([-402.1, -80.6, 160.3, 151.0, 104.7, 419.4], ['Año 0', 'Año 1', 'Año 2', 'Año 3', 'Año 4', 'Año 5'], w=1150, h=480, vmin=-540, vmax=450)
lam('blanco', cab('05 · Los números', 'Flujo de caja puro', 'Consume caja el primer año', 'y la genera desde el segundo') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1150px 1fr;gap:56px"><div>{fp}</div>
 <div data-f="1">{kpis([('$228,5 <small>M</small>', 'del año 5 son recuperaciones: capital de trabajo, valor de desecho y garantía')])}</div></div></div>''' +
    fuente(F_INF),
    'Lukas', 20,
    ['El flujo puro mide el proyecto como si los socios pusieran todo el dinero. Consume $80,6 millones el primer año y genera caja desde el segundo. El cuarto baja porque entra un dúo nuevo.',
     '[Clic] Y el quinto incluye $228,5 millones de recuperaciones: el capital de trabajo, el valor de desecho y la garantía de arriendo.'],
    'Consume caja el primer año y la genera desde el segundo')

def escalera():
    H, Y0 = 470, 410; y = lambda v: Y0 - v / 9 * 360
    def barra(x, v0, v1, cl, d):
        return f'<rect x="{x}" y="{y(v1):.0f}" width="230" height="{y(v0) - y(v1):.0f}" class="{cl} by" style="--d:{d}s"/>'
    return (f'<svg class="svg" viewBox="0 0 960 {H}" width="960" height="{H}"><line x1="0" y1="{Y0}" x2="960" y2="{Y0}" class="eje0"/>'
            + barra(20, 0, 2.63, 'bar g', .2) + f'<text x="135" y="{y(2.63) - 16:.0f}" text-anchor="middle" class="vl">2,63%</text><text x="135" y="{Y0 + 40}" text-anchor="middle" class="et fg">Libre de riesgo</text>'
            + f'<line x1="250" y1="{y(2.63):.0f}" x2="350" y2="{y(2.63):.0f}" class="guia"/>'
            + barra(350, 2.63, 8.13, 'bar', .5) + f'<text x="465" y="{y(5.4):.0f}" text-anchor="middle" class="vl" style="fill:#fff;font-size:30px">1,03 ×</text><text x="465" y="{y(5.4) + 38:.0f}" text-anchor="middle" class="vl" style="fill:#fff;font-size:28px">(4,23% + 1,10%)</text>'
            + f'<text x="465" y="{Y0 + 40}" text-anchor="middle" class="et fg">Beta × premios</text><line x1="580" y1="{y(8.13):.0f}" x2="680" y2="{y(8.13):.0f}" class="guia"/>'
            + barra(680, 0, 8.13, 'bar', .8).replace('class="bar', 'style="fill:var(--fg)" class="bar') + f'<text x="795" y="{y(8.13) - 16:.0f}" text-anchor="middle" class="vl" style="font-size:44px">8,13%</text><text x="795" y="{Y0 + 40}" text-anchor="middle" class="et fg">Ku</text></svg>')
lam('blanco', cab('05 · Los números', 'Ku: tasa exigida al proyecto sin deuda', 'Ku de 8,13%:', 'dos industrias, según su peso') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1fr 960px;gap:72px">
 <div><p class="rot">Beta de dos industrias, por su peso</p>
  <div style="display:flex;height:120px;margin-top:22px;gap:4px"><div style="flex:76.8;background:var(--celeste-t);color:#fff;padding:18px 20px;font:700 52px/1 ArchivoC">76,8%</div><div style="flex:23.2;background:var(--linea2-p);padding:18px 14px;font:700 52px/1 ArchivoC">23,2%</div></div>
  <div class="leyenda-w" style="margin-top:18px"><div><i style="background:var(--celeste-t)"></i><span style="color:var(--fg)">Autopartes: el kit es una autoparte</span></div><div><i style="background:var(--linea2-p)"></i><span style="color:var(--fg)">Servicio automotriz: lo instalamos y calibramos</span></div></div>
  <p class="prota" style="font-size:120px;margin-top:18px">β 1,03 <small>beta ponderado</small></p></div>
 <div data-f="1"><p class="rot">CAPM: modelo de valoración de activos de capital</p>{escalera()}</div></div>
 <p class="nota" data-f="2" style="position:absolute;left:0;right:0;bottom:-8px">Si vendemos una pieza y un servicio, nuestro riesgo es la mezcla de ambos.</p></div>''' +
    fuente('Fuente: Elaboración propia con base en Damodaran (2026a y 2026b). Betas by sector; Country risk premiums; Banco Central de Chile (2026). Bonos de la Tesorería en UF a 10 años.'),
    'Lukas', 30,
    ['La tasa sale del CAPM. Como no existe una industria igual a la nuestra, combinamos dos de la base de Damodaran según su peso en el negocio: autopartes, porque el kit es una autoparte, y servicio automotriz, porque lo instalamos y calibramos.',
     '[Clic] Con una tasa libre de riesgo de 2,63%, un premio de mercado de 4,23% y 1,10% de riesgo país, Ku llega a 8,13%. [Clic] Dicho simple: si vendemos una pieza y un servicio, nuestro riesgo es la mezcla de ambos.'],
    'Ku de 8,13%: dos industrias, según su peso')

lam('negro', cab('05 · Los números', 'Indicadores', 'Crea valor: TIR de 16,13%', 'contra un Ku de 8,13%') + f'''
<div class="zona" style="top:400px"><svg class="svg" viewBox="0 0 1000 560" width="900" height="504" style="position:absolute;left:0;top:0">{gauge(500, 520, 440, 20, 8.13, 16.13, "KU 8,13%")}</svg>
 <div class="lect" style="position:absolute;left:0;width:900px;top:300px"><b>{cuenta(16.13, 2, esp=.5, dur=1.5)}</b><em>%</em><i>TIR del proyecto puro</i></div>
 <div style="position:absolute;right:0;width:600px;top:0">{kpis([('$140,2 <small>M</small>', 'VAN del proyecto puro', 1), ('Año 2', 'sobre el equilibrio: 505 frente a 435', 2)])}</div></div>''' +
    fuente(F_INF),
    'Lukas', 35,
    ['El proyecto puro crea valor: su TIR es de 16,13%, frente a un Ku de 8,13%. [Clic] Su VAN es de $140,2 millones.',
     '[Clic] Y desde el segundo año opera sobre el equilibrio: 505 instalaciones frente a las 435 necesarias.'],
    'Crea valor: TIR de 16,13% contra un Ku de 8,13%')

lam('negro', cab('05 · Los números', 'Cómo se financia', 'Como sus comparables:', '70% socios y 30% crédito') + '''
<div class="zona"><p class="leyenda" style="margin:0 0 26px;max-width:none"><span class="rot" style="margin-right:16px">Industrias comparables</span>deuda equivalente a 42,37% del patrimonio.</p>
 <div data-f="1" style="display:flex;height:220px;gap:6px"><div style="flex:70.24;background:var(--celeste);padding:24px 28px;color:#031015"><b style="font:700 72px/1 ArchivoC">$279,5 M</b><p style="font:500 26px ArchivoSC;letter-spacing:.1em;text-transform:uppercase;margin-top:10px">Socios · 70,24%</p></div>
 <div style="flex:29.76;background:var(--linea2);padding:24px 28px"><b style="font:700 72px/1 ArchivoC">$122,6 M</b><p style="font:500 26px ArchivoSC;letter-spacing:.1em;text-transform:uppercase;margin-top:10px;color:var(--suave)">Crédito · 29,76%</p></div></div>
 <p class="leyenda" data-f="2" style="margin-top:28px;max-width:none">Crédito a cinco años: cinco cuotas de $30,6 M y un costo real de 7,86%. <span class="marca">supuesto</span></p></div>''' +
    fuente('Fuente: Elaboración propia con base en Damodaran (2026a). Betas by sector. Plazo del crédito: supuesto del equipo.'),
    'Lukas', 25,
    ['¿Cómo se financian los proyectos de esta industria? Las empresas comparables tienen una deuda equivalente al 42,37% de su patrimonio: cerca de 30% deuda y 70% patrimonio.',
     '[Clic] Seguimos esa proporción: los socios aportan $279,5 millones y un crédito bancario pone $122,6 millones. [Clic] Es a cinco años, con cinco cuotas de $30,6 millones y un costo real de 7,86%. Una empresa sin historia accedería al crédito con garantías estatales como Fogape.'],
    'Como sus comparables: 70% socios y 30% crédito')

fi_ = columnas([-279.5, -111.2, 129.7, 121.9, 78.5, 389.8], ['Año 0', 'Año 1', 'Año 2', 'Año 3', 'Año 4', 'Año 5'], w=1150, h=480, vmin=-540, vmax=450)
lam('negro', cab('05 · Los números', 'Flujo del inversionista', 'Con el crédito, el socio', 'aporta menos y gana más') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1150px 1fr;gap:56px"><div>{fi_}</div>
 <div>{kpis([('8,22%', 'Ke: lo que exige el socio, con el riesgo del crédito', 1), ('18,41%', 'TIR del socio, con un VAN de $144,6 M', 2)])}</div></div></div>''' +
    fuente(F_INF),
    'Lukas', 20,
    ['Con el crédito, el socio aporta $279,5 millones en vez de $402,1. Su flujo es negativo el primer año, porque además paga la primera cuota, y positivo desde el segundo.',
     '[Clic] Lo que exige el socio, Ke, sube apenas a 8,22%, porque el banco cobra como si asumiera casi todo el riesgo del crédito. [Clic] Y como la deuda cuesta 7,86%, menos de lo que rinde el proyecto, la TIR del socio sube a 18,41%, con un VAN de $144,6 millones.'],
    'Con el crédito, el socio aporta menos y gana más')


def escenarios():
    k = .9; c0 = 560 + 522.7 * k + 40
    filas = [('Central', 144.6, '$144,6 M', '2.850 instalaciones · TIR 18,41%', 'bar', 0), ('Pesimista', -522.7, '−$522,7 M', '1.345 instalaciones · TIR −19,84%', 'bar g', 1),
             ('Optimista', 470.5, '$470,5 M', '3.745 instalaciones · TIR 32,70%', 'bar', 2)]
    o = ['<svg class="svg" viewBox="0 0 1728 500" width="1728" height="500">']
    for i, (n, v, t, d, cl, f) in enumerate(filas):
        y = 20 + i * 150; x = c0 if v >= 0 else c0 + v * k; w = abs(v) * k
        g = f'<g{f" data-f={chr(34)}{f}{chr(34)}" if f else ""}><text x="0" y="{y + 44}" class="etq">{n}</text><text x="0" y="{y + 84}" class="etq2">{d}</text>'
        g += f'<rect x="{x:.0f}" y="{y + 8}" width="{w:.0f}" height="84" class="{cl} bx" style="transform-origin:{"left" if v >= 0 else "right"}{";opacity:.55" if n == "Optimista" else ""}"/>'
        inside = n == 'Pesimista'
        tx = (x + 20) if inside else (c0 + v * k + 18)
        g += f'<text x="{tx:.0f}" y="{y + 70}" class="vgr" style="fill:{"var(--tinta)" if n != "Central" else "var(--celeste)"}">{t}</text></g>'
        o.append(g)
    o.append(f'<line x1="{c0:.0f}" y1="6" x2="{c0:.0f}" y2="470" class="zona-cero"/><text x="{c0:.0f}" y="498" text-anchor="middle" class="et fg">VAN del socio = 0</text></svg>')
    return ''.join(o)
lam('negro', cab('05 · Los números', 'Escenarios', 'Según la demanda, el VAN', 'va de −$522,7 a +$470,5 millones') +
    f'<div class="zona">{escenarios()}</div>' +
    fuente(F_INF),
    'Lukas', 25,
    ['Los escenarios mueven lo que la investigación no pudo medir: el costo por cotización y la conversión. En el central, el socio recupera su aporte descontado en 4,45 años y el proyecto puro, en 4,51.',
     '[Clic] En el pesimista instalaríamos 1.345 autos y el VAN del socio caería a −$522,7 millones. [Clic] En el optimista, 3.745 autos y $470,5 millones.'],
    'Según la demanda, el VAN va de −$522,7 a +$470,5 millones')

sens = [('−5,0%', [418.2, 423.6, 437.7, 448.8, 455.5]), ('−2,5%', [270.9, 275.9, 289.0, 302.0, 308.4]), ('Sin cambio', [123.1, 128.1, 140.2, 151.8, 160.7]),
        ('+2,5%', [-26.2, -20.9, -9.9, 0.6, 9.1]), ('+5,0%', [-182.1, -175.7, -165.1, -154.1, -147.2])]
def celda(v):
    a = min(1, abs(v) / 460) * .8 + .12
    t = f'{abs(v):,.1f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    cero = ' cero' if abs(v) < 1 else ''
    return f'<td class="{"p" if v >= 0 else "m"}{cero}" style="--a:{a:.2f}"{" data-f=" + chr(34) + "1" + chr(34) if cero else ""}>{"−" if v < 0 else ""}{t}</td>'
sb_ = ''.join(f'<tr{" class=fila-k" if k == "+2,5%" else ""}><th style="text-align:right">{k}</th>{"".join(celda(v) for v in vs)}</tr>' for k, vs in sens)
def tornado():
    lo, hi, X0, X1 = -200, 480, 470, 1180
    X = lambda v: X0 + (v - lo) / (hi - lo) * (X1 - X0)
    f = lambda v: (('−' if v < 0 else '') + f'{abs(v):,.1f}'.replace(',', 'X').replace('.', ',').replace('X', '.'))
    o = [f'<svg class="svg" viewBox="0 0 1180 470" width="1180" height="470">']
    filas = [('Costo del kit', 'de −5% a +5%', 437.7, -165.1, 'kit −5%', 'kit +5%', 40), ('Conversión del primer mes', 'de 10% a 20%', 160.7, 123.1, '20%', '10%', 250)]
    for t, sub, v1, v2, e1, e2, y in filas:
        a_, b_ = min(v1, v2), max(v1, v2)
        o.append(f'<text x="0" y="{y + 62}" class="etq">{t}</text><text x="0" y="{y + 100}" class="etq2">{sub}</text>')
        if a_ < 0:
            o.append(f'<rect x="{X(a_):.0f}" y="{y + 20}" width="{X(0) - X(a_):.0f}" height="110" class="bar g bx" style="transform-origin:right;--d:.5s"/>')
        o.append(f'<rect x="{X(max(a_, 0)):.0f}" y="{y + 20}" width="{X(b_) - X(max(a_, 0)):.0f}" height="110" class="bar bx" style="--d:.5s"/>')
        if b_ - a_ > 150:
            o.append(f'<text x="{X(b_) - 14:.0f}" y="{y + 88}" text-anchor="end" class="vgr" style="fill:#031015;font-size:44px">{f(b_)}</text>')
            o.append(f'<text x="{X(a_) + 14:.0f}" y="{y + 88}" class="vgr" style="font-size:44px">{f(a_)}</text>')
        else:
            o.append(f'<text x="{X(a_) - 14:.0f}" y="{y + 88}" text-anchor="end" class="vgr" style="font-size:44px">{f(a_)}</text>')
            o.append(f'<text x="{X(b_) + 14:.0f}" y="{y + 88}" class="vgr" style="font-size:44px">{f(b_)}</text>')
    o.append(f'<line x1="{X(0):.0f}" y1="20" x2="{X(0):.0f}" y2="410" class="zona-cero"/><text x="{X(0):.0f}" y="446" text-anchor="middle" class="et fg">VAN = 0</text>')
    o.append(f'<line x1="{X(140.2):.0f}" y1="20" x2="{X(140.2):.0f}" y2="410" class="guia"/><text x="{X(140.2):.0f}" y="446" text-anchor="middle" class="et">central: $140,2 M</text>')
    o.append(f'<g data-f="1"><circle cx="{X(0):.0f}" cy="115" r="16" class="punto cero-k"/><text x="{X(0) - 26:.0f}" y="20" text-anchor="end" class="vl ac">kit +2,3%: VAN en cero</text></g></svg>')
    return ''.join(o)
lam('negro', cab('05 · Los números', 'Sensibilidad · VAN puro en millones de pesos', 'El costo del kit pesa más', 'que la conversión del primer año') + f'''
<div class="zona"><div class="g2" style="grid-template-columns:1180px 1fr;gap:56px">
 <div>{tornado()}</div>
 <div>{kpis([('+2,3%', 'en el kit, o −1,96% en el precio, deja el VAN puro en cero', 1), ('$25.229', 'más por kit con cada $10 de alza del dólar', 2)])}</div>
</div></div>''' + fuente(F_INF),
    'Lukas', 30,
    ['Medimos cuánto mueve el VAN cada variable. La conversión del primer mes, entre 10% y 20%, lo mueve en unos $38 millones; el costo del kit, entre −5% y +5%, en más de $600 millones.',
     '[Clic] Un alza de 2,3% en el kit, o una baja de 1,96% en el precio, deja el VAN puro en cero. [Clic] Y como cada $10 de alza del dólar suma $25.229 al kit, bastaría un alza de unos $30 sobre los $984,49 que usamos para llegar a ese umbral.'],
    'El costo del kit pesa más que la conversión del primer año')

def umbral():
    X0, X1, a, b = 0, 1728, 3.10, 3.40; X = lambda v: X0 + (v - a) / (b - a) * (X1 - X0)
    o = ['<svg class="svg" viewBox="0 0 1728 230" width="1728" height="230">']
    o.append(f'<rect x="{X(3.31):.0f}" y="70" width="{X1 - X(3.31):.0f}" height="70" class="no-inv"/><rect x="0" y="70" width="{X(3.31):.0f}" height="70" fill="rgba(34,184,240,.14)"/>')
    o.append(f'<rect x="0" y="70" width="{X(3.23):.0f}" height="70" class="bar bx" style="opacity:.9"/>')
    for v, t in ((3.15, 'Esencial $3,15'), (3.29, 'Plus $3,29')):
        o.append(f'<line x1="{X(v):.0f}" y1="140" x2="{X(v):.0f}" y2="156" class="eje0"/><text x="{X(v):.0f}" y="182" text-anchor="middle" class="et">{t}</text>')
    o.append(f'<text x="{X(3.23) - 16:.0f}" y="118" text-anchor="end" class="vl" style="fill:#031015">Hoy: $3,23 M</text>')
    o.append(f'<line x1="{X(3.31):.0f}" y1="40" x2="{X(3.31):.0f}" y2="160" class="umbral"/><text x="{X(3.31):.0f}" y="30" text-anchor="middle" class="vl ac">$3,31 M</text>')
    o.append(f'<text x="{X(3.31) + 24:.0f}" y="118" class="etq">No se invierte</text><text x="{(X(3.23) + X(3.31)) / 2:.0f}" y="62" text-anchor="middle" class="etq2">+2,3%</text>')
    o.append('<text x="0" y="218" class="etq2">Costo ponderado del kit, millones de pesos netos</text></svg>')
    return ''.join(o)
lam('negro', cab('06 · La decisión', 'Mitigación del riesgo del kit', 'Si el kit cotiza sobre $3,31 M,', 'no se invierte') + f'''
<div class="zona">{umbral()}<div class="tarjetas" style="grid-template-columns:repeat(3,1fr);gap:48px;margin-top:22px">
 <div class="tarjeta ac" data-f="1"><h3>Contrato marco</h3><p style="color:var(--tinta)">Licitación entre proveedores y precio fijo por doce meses</p></div>
 <div class="tarjeta ac" data-f="1"><h3>Cobertura cambiaria</h3><p style="color:var(--tinta)">Forward de dólares por embarque, con la garantía COBEX de Corfo</p></div>
 <div class="tarjeta ac" data-f="1"><h3>Precio</h3><p style="color:var(--tinta)">Palanca adicional, dentro de la disposición a pagar medida</p></div></div>
 <p class="nota" data-f="2" style="position:absolute;left:0;right:0;bottom:0">Y otro riesgo, a la vista: sin las recuperaciones del año 5, el VAN puro sería −$14,4 millones.</p></div>''' +
    fuente('Fuente: Elaboración propia con base en ChileAtiende (2026). Garantía Corfo: programa de Cobertura al Fomento del Comercio Exterior (COBEX).'),
    'Lukas', 25,
    ['Por eso fijamos una regla: la inversión comercial se compromete solo con una cotización formal del kit ponderado bajo $3,31 millones.',
     '[Clic] El suministro se licita entre proveedores, con un contrato a precio fijo por doce meses; cada embarque se cubre con un forward de dólares, y el precio queda como palanca adicional. [Clic] Y somos transparentes con otro riesgo: el valor depende de operar hasta el quinto año; sin sus recuperaciones, el VAN puro sería −$14,4 millones.'],
    'Si el kit cotiza sobre $3,31 M, no se invierte')

# =========================================================================== 40 y 41 · Conclusión y cierre
lam('negro', cab('06 · La decisión', 'Conclusión integrada', 'Invertir por etapas:', 'probar, normar y recién vender') + '''
<div class="zona"><div class="conc" style="height:330px">
 <div class="col" data-f="1"><h3>Entorno</h3><p class="cifra">+1,85</p><p>Necesidad real, sin oferta que la cubra. El obstáculo es el plazo de la norma.</p></div>
 <div class="col" data-f="2"><h3>Mercado y plan</h3><p class="cifra">69,4<span class="pc">%</span></p><p>de intención en el uso laboral.<br><b>La operación cabe en un taller:</b> 2.850&nbsp;instalaciones, con Lumine&nbsp;Habilita.</p></div>
 <div class="col" data-f="3"><h3>Números y riesgo</h3><p class="cifra" style="color:var(--celeste)">$140,2 M</p><p>de VAN del proyecto, con TIR de 16,13%. Con financiamiento mixto, el socio obtiene $144,6 M y 18,41%. El riesgo es el kit: regla de $3,31 M.</p></div></div>
 <div class="etapas-f" data-f="3"><div class="l"></div>
  <div class="p" style="left:0"><i></i><b>2027</b><span>Proyecto experimental, 3 autos</span></div>
  <div class="p" style="left:600px"><i></i><b>Enero 2028</b><span>Norma <span class="marca" style="font-size:24px">supuesto</span></span></div>
  <div class="p" style="left:1200px"><i></i><b>Julio 2028</b><span>Apertura del taller</span></div></div>
</div>''' + fuente(F_INF),
    'Lukas · Torres · Diego', 90,
    ['<b>[Clic] Lukas:</b> En conclusión. La necesidad es real y ninguna oferta actual la cubre. El entorno es favorable moderado, +1,85, y el obstáculo legal es el plazo de la norma, no la legalidad del servicio. Competimos por diferenciación enfocada, con la biblioteca de calibraciones y el método Lumine como ventajas sostenibles.',
     '<b>[Clic] Torres:</b> El cliente existe y se mide por su kilometraje: el uso laboral mostró 69,4% de intención. La operación cabe en un taller, con 2.850 instalaciones en cinco años, y Lumine Habilita resuelve la falta de técnicos.',
     '<b>[Clic] Diego:</b> Los números cierran, con poco margen: un VAN de $140,2 millones y una TIR de 16,13% para el proyecto; con financiamiento mixto, el socio obtiene $144,6 millones y 18,41%. El mayor riesgo es el kit, que pesa 76,8% del ingreso; lo mitigamos con un contrato a precio fijo, cobertura cambiaria y la regla de $3,31 millones. Por eso recomendamos avanzar por etapas: el proyecto experimental en 2027 con tres autos, la norma que suponemos para enero de 2028 y la apertura en julio, solo con la norma publicada, el ahorro medido y el kit bajo el umbral.'],
    'Invertir por etapas: probar, normar y recién vender', turnos={'Lukas': 25, 'Torres': 25, 'Diego': 40})

lam('negro', '''<img class="foto" src="img/segmento-oscuro.jpg" alt=""><div class="velo"></div><div class="brillo"></div>
<div class="lineas"><p class="marca-c"><span data-logo="56"></span>Motors</p><div class="l2" data-f="1">Tu mismo auto,</div><em data-f="2">ahora híbrido.</em><i class="horizonte" data-f="2"></i></div>
<p class="cred">Imagen ilustrativa</p>''',
    'Diego · Torres · Lukas', 10,
    ['<b>Diego:</b> Lumine Motors.', '<b>[Clic] Torres:</b> Tu mismo auto,', '<b>[Clic] Lukas:</b> ahora híbrido. Muchas gracias.'],
    'Cierre: Lumine Motors, tu mismo auto, ahora híbrido', turnos={'Diego': 3, 'Torres': 3, 'Lukas': 4}, clase='cierre')

# =========================================================================== Guion oral (generador/guion.py)
import sys
sys.path.insert(0, AQUI)
from guion import G, RECORTE, PREGUNTAS, QUIEN
PPM = 130
def _palabras(t):
    t = re.sub(r'\[[^\]]*\]', ' ', t); t = re.sub(r'<b>\w+:</b>', ' ', t); t = re.sub(r'<[^>]+>', ' ', t)
    return len([w for w in H.unescape(t).split() if re.search(r'\w', w)])
def _segundos(t):
    extra = 2 if 'silencio de 2 segundos' in t else 0
    return _palabras(t) / PPM * 60 + t.count('[Clic') * 1 + t.count('[PAUSA') * 1.5 + extra
def _marcas(t):
    t = re.sub(r'\[PAUSA[^\]]*\]', lambda m: f'<span style="color:#ffd38a">{m.group(0)}</span>', t)
    t = re.sub(r'\[(?!PAUSA)[^\]]*\]', lambda m: f'<span style="color:#7fc8e6;font-style:italic">{m.group(0)}</span>', t)
    return t.replace(' / ', ' <span style="color:#7fc8e6">/</span> ')
usados = set()
for s_ in L:
    g = G.get(s_['titulo']); assert g, 'falta guion para: ' + s_['titulo']
    usados.add(s_['titulo'])
    s_['notas'] = [_marcas(p) for p in g]; s_['guion'] = g
    if s_['titulo'] in QUIEN: s_['who'] = QUIEN[s_['titulo']]
    hablantes = re.findall(r'<b>(\w+):</b>', ' '.join(g))
    if hablantes:
        tu = {}
        for p in g:
            m = re.match(r'<b>(\w+):</b>', p); tu[m.group(1)] = tu.get(m.group(1), 0) + _segundos(p)
        s_['turnos'] = {k: round(v) for k, v in tu.items()}; s_['sec'] = sum(s_['turnos'].values())
        s_['who'] = ' · '.join(dict.fromkeys(hablantes))
    else:
        s_['sec'] = round(_segundos(' '.join(g))); s_['turnos'] = None
assert usados == set(G), 'guion sin lámina: ' + str(set(G) - usados)

# =========================================================================== Anexos
A = []
def anexo(code, titulo, pregunta, claves, cuerpo, fuente_, fondo='blanco'):
    A.append(dict(code=code, titulo=titulo, pregunta=pregunta, claves=claves, cuerpo=cuerpo, fuente=fuente_, fondo=fondo))

kit = [('Dos motores en las ruedas traseras', '1.013.119', '1.149.431'), ('Dos controladores Fardriver', '606.446', '606.446'), ('31 celdas de litio-titanato', '327.308', '327.308'),
       ('Gestión de la batería, 200 A', '146.965', '146.965'), ('Contactor principal', '138.496', '138.496'), ('Pinzas y discos traseros', '134.269', '134.269'),
       ('Fusible y portafusible', '128.337', '128.337'), ('Unidad de control Macchina M2', '103.312', '103.312'), ('Flete, seguro y derechos', '100.455', '100.755'),
       ('Dos bridas de aluminio <span class="marca">est.</span>', '83.898', '83.898'), ('Barras y consumibles', '82.413', '82.413'), ('Caja de la batería <span class="marca">est.</span>', '80.728', '80.728'),
       ('Cortacorriente de emergencia', '69.270', '69.270'), ('Sensor de presión de freno', '64.217', '64.217'), ('Cable de potencia', '37.395', '37.395')]
def tabla_kit(r):
    return '<table class="tabla" style="font-size:24px"><tr><th>Pieza</th><th class="r">Esencial</th><th class="r">Plus</th></tr>' + ''.join(
        f'<tr><td style="font-size:24px;padding:8px 10px">{a}</td><td class="r" style="font-size:24px;padding:8px 10px">${b}</td><td class="r" style="font-size:24px;padding:8px 10px">${c}</td></tr>' for a, b, c in r) + '</table>'
anexo('A1', 'Costo del kit pieza por pieza', '¿Cuánto cuesta el kit y cómo se costeó?', ['kit', 'costo', 'proveedor', 'piezas', 'precio'],
      f'<div class="g2" style="gap:48px">{tabla_kit(kit[:8])}{tabla_kit(kit[8:])}</div>',
      'Fuente: Elaboración propia con precios de proveedores consultados en noviembre de 2026; pesos netos de IVA, dólar de $984,49. Total: Esencial $3,15 M, Plus $3,29 M, mezcla $3,23 M. «est.»: estimación de costo de fabricación.')
anexo('A2', 'Criterios del proyecto experimental', '¿Qué pasa si la norma no llega o el ahorro no se cumple?', ['norma', 'proyecto experimental', 'D.S. 67', 'ahorro', 'criterios'],
      '<table class="tabla"><tr><th>Qué se mide</th><th>Avanzar</th><th>Ajustar</th><th>Detener o postergar</th></tr>'
      '<tr><td>Ahorro urbano</td><td>Plus se recupera en 36 meses o menos (cerca de 17%)</td><td>Entre 12% y 17%</td><td>Bajo 12%: rediseñar</td></tr>'
      '<tr><td>Frenado</td><td>Igual o mayor que el original</td><td>Fallas corregibles</td><td>Pérdida no corregible</td></tr>'
      '<tr><td>Batería</td><td>Dentro de lo declarado</td><td>Degradación mayor</td><td>Riesgo térmico</td></tr>'
      '<tr><td>Costo del kit</td><td>Cotización con margen</td><td>Margen estrecho</td><td>Sin margen: postergar</td></tr></table>'
      '<p class="leyenda" style="margin-top:24px;max-width:none">Ruta: preparación (meses 1 a 3 de 2027) · resolución en 30 días hábiles · circulación con kit (meses 5 a 10) · memoria en 45 días hábiles · decisión en el mes 12.</p>',
      'Fuente: Elaboración propia con base en el Decreto Supremo N° 67 de 2020, Ministerio de Transportes y Telecomunicaciones.')
anexo('A3', 'Ahorro simulado y referencias', '¿El ahorro está medido o es simulado?', ['ahorro', 'simulado', 'medido', 'ICCT', 'SEG'],
      '<div class="tarjetas" style="grid-template-columns:1.2fr 1fr 1fr;gap:40px">'
      '<div class="tarjeta ac"><h3>Simulación del equipo</h3><p>Colectivo: 14,5% con Esencial y 18,0% con Plus. Aplicación: 12,2% y 14,9%. Estimación de ingeniería, sin medición en autos chilenos.</p></div>'
      '<div class="tarjeta"><h3>ICCT (2022)</h3><p>Híbridos ligeros de 48 V: de cerca de 7% a casi 16% menos CO2, en homologación y con motores de 15 a 16 kW.</p></div>'
      '<div class="tarjeta"><h3>SEG Automotive</h3><p>Declara hasta 25% para sus máquinas de 48 V en el eje trasero; cifra del fabricante, sin medición independiente.</p></div></div>'
      '<p class="nota" style="margin-top:30px">Las tres cifras no se mezclan: el proyecto experimental mide el ahorro real.</p>',
      'Fuentes: Dornoff et al. (2022). Mild-hybrid vehicles, ICCT. SEG Automotive (s.f.). Our 48V mild hybrid e-machines. Simulación del equipo.')
anexo('A4', 'Precio, cuota y recuperación', '¿En cuánto tiempo se paga el kit?', ['recuperación', 'payback', 'cuota', 'crédito', 'kilometraje', 'precio'],
      '<div class="g2" style="gap:56px"><table class="tabla"><tr><th>Concepto</th><th class="r">Esencial</th><th class="r">Plus</th></tr>'
      '<tr><td>Precio con IVA</td><td class="r">$4.590.000</td><td class="r">$5.290.000</td></tr><tr><td>Pie de 30%</td><td class="r">$1.377.000</td><td class="r">$1.587.000</td></tr>'
      '<tr><td>Cuota a 48 meses</td><td class="r">$101.600</td><td class="r">$117.100</td></tr><tr><td>Ahorro del colectivo</td><td class="r">$123.480</td><td class="r">$153.286</td></tr>'
      '<tr><td>Meses para recuperar</td><td class="r">37,2</td><td class="r">34,5</td></tr></table>'
      + kpis([('3 años', 'Plus se recupera en tres años desde unos 204 km diarios'), ('4 años', 'desde unos 153 km diarios'), ('Más de 5', 'con 120 km diarios o menos')]) + '</div>',
      'Fuente: Elaboración propia; crédito de consumo a 24,6% anual (octubre de 2026); ahorro simulado; bencina a $1.538,9 y 10 km por litro (supuesto del equipo).')
anexo('A5', 'Embudo y conversión', '¿De dónde sale la conversión y cuánto cuesta captar?', ['conversión', 'embudo', 'cotización', 'pauta', 'demanda'],
      kpis([('$10.000', 'por cotización: US$0,70 por clic ÷ 7,52% de conversión × $984,49 = $9.164, redondeado al alza'),
            ('15% → 30%', 'conversión de cotización a pedido, del mes 1 al 12; bajo 20,9% (con certeza) y 31,9% (definitiva y precio aceptado)'), ('$700.000 → $1.500.000', 'pauta mensual, desde el décimo mes'),
            ('15 autos', 'al mes por dúo; un dúo nuevo cuando los pedidos superan el 80% de la capacidad')]),
      'Fuente: Elaboración propia con base en el costo por clic publicado para Chile y el libro de cálculo del pronóstico.')
anexo('A6', 'Escenarios completos', '¿Qué variable es la más sensible?', ['escenarios', 'sensibilidad', 'VAN', 'TIR', 'pesimista', 'optimista'],
      '<table class="tabla"><tr><th>Concepto</th><th class="r">Pesimista</th><th class="r">Central</th><th class="r">Optimista</th></tr>'
      '<tr><td>Costo por cotización</td><td class="r">$15.000</td><td class="r">$10.000</td><td class="r">$7.500</td></tr>'
      '<tr><td>Conversión del primer mes / de régimen</td><td class="r">10% / 20%</td><td class="r">15% / 30%</td><td class="r">20% / 30%</td></tr>'
      '<tr><td>Instalaciones en cinco años</td><td class="r">1.345</td><td class="r">2.850</td><td class="r">3.745</td></tr>'
      '<tr><td>VAN a Ke (millones)</td><td class="r">−522,7</td><td class="r">144,6</td><td class="r">470,5</td></tr>'
      '<tr><td>TIR</td><td class="r">−19,84%</td><td class="r">18,41%</td><td class="r">32,70%</td></tr>'
      '<tr><td>Recuperación descontada</td><td class="r">No recupera</td><td class="r">4,45 años</td><td class="r">3,55 años</td></tr></table>'
      '<p class="leyenda" style="margin-top:20px;max-width:none">El crédito se mantiene en $122,6 M en los tres escenarios; la diferencia de caja la absorben los socios.</p>',
      'Fuente: Elaboración propia con el libro de cálculo, hoja de escenarios.')
anexo('A7', 'Tasas de descuento', '¿Por qué ese beta y esa tasa?', ['beta', 'tasa', 'Ku', 'Ke', 'CAPM', 'Damodaran', 'WACC'],
      '<table class="tabla"><tr><th>Parámetro</th><th class="r">Valor</th><th>Origen</th></tr>'
      '<tr><td>Tasa libre de riesgo real</td><td class="r">2,63%</td><td>Bonos de la Tesorería en UF a 10 años, 28-10-2026</td></tr>'
      '<tr><td>Premio de mercado + riesgo país</td><td class="r">4,23% + 1,10%</td><td>Damodaran</td></tr>'
      '<tr><td>Beta sin deuda</td><td class="r">1,03</td><td>76,8% × 1,13 (autopartes) + 23,2% × 0,71 (servicio automotriz)</td></tr>'
      '<tr><td>Deuda / patrimonio</td><td class="r">42,37%</td><td>76,8% × 41,46% + 23,2% × 45,36%</td></tr>'
      '<tr><td>Beta apalancado</td><td class="r">1,05</td><td>Con el beta de la deuda (0,98)</td></tr>'
      '<tr><td>Ku · Ke · Kd</td><td class="r">8,13% · 8,22% · 7,86%</td><td>Kd: tasa comercial 8,1% + 3 puntos, real</td></tr>'
      '<tr><td>WACC (referencia)</td><td class="r">7,58%</td><td>70,24% × Ke + 29,76% × Kd × (1 − t)</td></tr></table>'
      '<p class="leyenda" style="margin-top:14px;max-width:none;font-size:26px">Beta de arriba hacia abajo (Damodaran): desapalancado por industria y luego apalancado con el beta de la deuda (Hamada ajustado).</p>',
      'Fuente: Elaboración propia con base en Damodaran (2026a y 2026b) y Banco Central de Chile (2026). Recargo de 3 puntos: supuesto del equipo.')
anexo('A8', 'El crédito', '¿Cuánto cuesta el crédito y qué aporta?', ['crédito', 'deuda', 'cuota', 'intereses', 'banco', 'Fogape'],
      kpis([('$122,6 M', 'a cinco años, cuota francesa de $30,6 M, sin año de gracia'), ('$30,4 M', 'de intereses en cinco años'),
            ('$5,2 M', 'VAN de la deuda: el ahorro tributario llega tarde por las pérdidas de arrastre'), ('$145,4 M', 'VAN ajustado (VAN puro + VAN de la deuda)')]),
      'Fuente: Elaboración propia con el libro de cálculo del proyecto. Plazo del crédito: supuesto del equipo.')
anexo('A9', 'La operación, años 1 a 5', '¿Cómo crece la capacidad?', ['capacidad', 'dúos', 'modelos', 'biblioteca', 'operación', 'Gantt'],
      '<table class="tabla"><tr><th></th><th class="r">Año 1</th><th class="r">Año 2</th><th class="r">Año 3</th><th class="r">Año 4</th><th class="r">Año 5</th></tr>'
      '<tr><td>Instalaciones</td><td class="r">270</td><td class="r">505</td><td class="r">640</td><td class="r">650</td><td class="r">785</td></tr>'
      '<tr><td>Capacidad de los dúos</td><td class="r">384</td><td class="r">720</td><td class="r">891</td><td class="r">900</td><td class="r">1.071</td></tr>'
      '<tr><td>Dúos al cierre</td><td class="r">4</td><td class="r">4</td><td class="r">5</td><td class="r">5</td><td class="r">6</td></tr>'
      '<tr><td>Personas al cierre</td><td class="r">13</td><td class="r">15</td><td class="r">19</td><td class="r">24</td><td class="r">25</td></tr></table>'
      '<p class="leyenda" style="margin-top:22px;max-width:none">Biblioteca: 11 modelos el primer año, 19 al cierre del segundo y 31 al quinto.</p>',
      'Fuente: Elaboración propia con el libro de cálculo, escenario central.')
anexo('A10', 'La Red Lumine', '¿Cómo gana dinero la red y cuándo parte?', ['red', 'talleres', 'licencia', 'regiones'],
      kpis([('$6.000.000', 'paquete de entrada por taller, con la formación de dos técnicos <span class="marca">supuesto</span>'),
            ('$250.000 + $45.000', 'cuota mensual del taller y por cada técnico inscrito <span class="marca">supuesto</span>'),
            ('3, 8 y 16', 'talleres en los años 3, 4 y 5'), ('$24,1 → $97,0 M', 'ingresos de la red del año 3 al año 5')]),
      'Fuente: Elaboración propia. Precios de la red: supuestos del equipo.')
habtab = ''.join(f'<tr><td class="num" style="color:var(--ac)">{a}</td><td>{b}</td><td>{c}</td><td class="r">{d}</td><td class="r">{e}</td></tr>' for a, b, c, d, e in
                 [('1', 'Aprendiz asistido', 'Encargado de seguridad del dúo', '7', '64'), ('2', 'Habilitado con supervisión', 'Instala con un nivel 3 o 4 al lado', '23', '136'),
                  ('3', 'Autónomo', 'Instala en dúo y firma su trabajo', '8', '40'), ('4', 'Formador', 'Enseña y valida a otros', '1', '24')])
anexo('A11', 'Lumine Habilita: niveles', '¿Cómo se forma y valida un técnico?', ['Habilita', 'técnicos', 'competencias', 'niveles', 'formación', 'INACAP'],
      f'<table class="tabla"><tr><th></th><th>Nivel</th><th>Qué habilita</th><th class="r">Competencias</th><th class="r">Horas</th></tr>{habtab}</table>'
      '<p class="leyenda" style="margin-top:22px;max-width:none">39 competencias en 13 módulos. Seguridad con evaluador externo y 100% de aprobación; nivel 3 tras 90 días de trabajo observado.</p>',
      'Fuente: Elaboración propia con base en DGUV (2021). Information 209-093. Horas del kit: estimación del equipo.')
anexo('A12', 'Encuesta: precio y forma de pago', '¿Cuánto pagarían y cómo?', ['encuesta', 'precio', 'disposición a pagar', 'pago', 'crédito', 'cuotas'],
      kpis([('53 de 194', 'aceptaron $5.990.000 · 27%'), ('47 de 194', 'aceptaron $4.990.000 tras rechazar el primero · 52% acepta $4.990.000 o más'), ('94 de 194', 'rechazaron ambos'),
            ('50 · 39 · 22', 'de 111 de uso laboral: crédito bancario, cuotas con tarjeta, contado')]),
      F_ENC + ' Escalera de precios descendente, que puede anclar al alza.')
anexo('A13', 'Nombre de cada estrategia', '¿Cómo se llama la estrategia de…?', ['estrategia', 'precio', 'procesos', 'personas', 'segmentación', 'posicionamiento'],
      '<table class="tabla"><tr><th>Decisión</th><th>Estrategia</th></tr>'
      '<tr><td>Genérica</td><td>Diferenciación enfocada (Porter)</td></tr><tr><td>Segmentación</td><td>Concentrada (Lambin)</td></tr>'
      '<tr><td>Posicionamiento</td><td>Por beneficio y ocasión de uso (Kotler y Armstrong)</td></tr><tr><td>Crecimiento</td><td>Desarrollo de producto → penetración → diversificación relacionada (Ansoff)</td></tr>'
      '<tr><td>Precio</td><td>Basado en el valor para el cliente (Nagle y Müller)</td></tr><tr><td>Promoción</td><td>Atracción e impulso (Kotler y Keller)</td></tr>'
      '<tr><td>Procesos</td><td>Estandarización (Shostack)</td></tr><tr><td>Personas</td><td>Formar técnicos dentro; contratar la gestión en el mercado</td></tr></table>',
      'Fuente: Elaboración propia con base en los autores citados.')
anexo('A14', 'Mensaje a taxis y colectivos', '¿Por qué no decir «ahora híbrido» a un colectivero?', ['mensaje', 'D.S. 212', 'taxis', 'colectivos', 'híbrido'],
      kpis([('70 kW', 'exige el D.S. N° 212 de 1992 para inscribir un taxi o colectivo como híbrido o eléctrico: el kit no lo alcanza'),
            ('Dos mensajes', 'particulares: «Tu mismo auto, ahora híbrido»; uso laboral: primero «gasta menos bencina en ciudad» y el ahorro en pesos al mes')]),
      'Fuente: Elaboración propia con base en el Decreto Supremo N° 212 de 1992, Ministerio de Transportes y Telecomunicaciones.')
mes = [(1, 3, 1, '8,4', '−20,8', '−244,6'), (2, 7, 1, '25,3', '−15,8', '−269,1'), (3, 10, 1, '37,9', '−14,9', '−298,0'), (4, 15, 1, '58,9', '−12,7', '−311,0'),
       (5, 15, 1, '58,9', '−13,3', '−346,0'), (6, 20, 2, '82,1', '−7,3', '−379,9'), (7, 30, 3, '126,3', '0,5', '−370,9'), (8, 25, 3, '105,3', '−3,3', '−390,1'),
       (9, 35, 3, '147,4', '4,8', '−387,7'), (10, 30, 4, '126,3', '−0,8', '−412,0'), (11, 40, 4, '168,4', '7,7', '−405,6'), (12, 40, 4, '168,4', '8,0', '−402,4')]
mt = ''.join(f'<tr><td style="padding:5px 12px;font-size:24px">{a}</td><td class="r" style="padding:5px 12px;font-size:24px">{b}</td><td class="r" style="padding:5px 12px;font-size:24px">{c}</td><td class="r" style="padding:5px 12px;font-size:24px">{d}</td><td class="r" style="padding:5px 12px;font-size:24px">{e}</td><td class="r" style="padding:5px 12px;font-size:24px">{f}</td></tr>' for a, b, c, d, e, f in mes)
anexo('A15', 'El primer año, mes a mes', '¿Qué pasa en los primeros meses?', ['primer año', 'mes a mes', 'caja', 'EBITDA', 'arranque'],
      f'<table class="tabla"><tr><th>Mes</th><th class="r">Instalaciones</th><th class="r">Dúos</th><th class="r">Ingresos</th><th class="r">EBITDA</th><th class="r">Caja acumulada</th></tr>{mt}</table>',
      'Fuente: Elaboración propia con el libro de cálculo, primer año (julio de 2028 a junio de 2029), millones de pesos.')

sens_anexo = sb_.replace(' data-f="1"', '')
anexo('A16', 'Sensibilidad de dos variables', '¿Qué pasa si cambian a la vez el kit y la conversión?', ['sensibilidad', 'kit', 'conversión', 'VAN', 'dólar'],
      '<table class="sens" style="width:1300px;border-collapse:collapse"><tr><th style="text-align:right">Kit ↓ · conversión del primer mes →</th><th>10%</th><th>12,5%</th><th>15%</th><th>17,5%</th><th>20%</th></tr>' + sens_anexo + '</table>'
      '<p class="leyenda" style="margin-top:18px;max-width:none;color:var(--gris)">VAN puro en millones de pesos, a Ku = 8,13%. Conversión de régimen de 30% al mes 12.</p>',
      F_INF, fondo='negro')

from anexos_extra import ANEXOS as _EXTRA, GRUPOS, PREGUNTAS_TIPO, CORTO
A.extend(_EXTRA)
A.sort(key=lambda a: int(a['code'][1:]))  # A52 en adelante se escriben antes de las figuras A43 a A51
_por = {a['code']: a for a in A}
assert sorted(c for _, cs in GRUPOS for c in cs) == sorted(_por), 'índice incompleto'

# ---------------------------------------------------------------- índice de anexos (lámina 42)
IDX_TOP, IDX_X0, IDX_W, IDX_GAP, IDX_H, IDX_FILA = 296, 96, 402, 40, 46, 38
idx = ''
cajas = {}
for c, (grupo, codes) in enumerate(GRUPOS):
    x = IDX_X0 + c * (IDX_W + IDX_GAP)
    idx += f'<p class="idx-g" style="left:{x - 96}px;top:0;width:{IDX_W}px">{grupo}</p>'
    for r, code in enumerate(codes):
        y = IDX_H + r * IDX_FILA
        idx += f'<p class="idx-e" style="left:{x - 96}px;top:{y}px;width:{IDX_W}px"><b>{code}</b>{CORTO.get(code, _por[code]["titulo"])}</p>'
        cajas[code] = (x, IDX_TOP + y, IDX_W, IDX_FILA)
INDICE = (cab('Anexos', 'Para las preguntas de la comisión · tecla P para buscar', 'Anexos por área', '') +
          f'<div class="zona" style="top:{IDX_TOP}px;bottom:40px">{idx}</div>')

# ---------------------------------------------------------------- escribir laminas.html
partes = []
for i, s in enumerate(L, 1):
    r = ruta(i) if s['ruta'] else ''
    partes.append(f'<section class="lam {s["fondo"]} {s["clase"]}" data-n="{i}">\n{r}\n{s["cuerpo"]}\n</section>')
partes.append(f'<section class="lam blanco" data-n="{len(L) + 1}">{INDICE}</section>')
for k, a in enumerate(A):
    fig = 'fig-anx' in a['cuerpo']
    encabezado = (f'<p class="ceja">Anexo {a["code"]} <b>{a["titulo"]}</b></p>' if fig else cab(f'Anexo {a["code"]}', a['pregunta'], a['titulo'], ''))
    partes.append(f'<section class="lam {a["fondo"]}" data-n="{len(L) + 2 + k}">' + encabezado +
                  f'<div class="zona" style="top:{196 if fig else (330 if len(a["titulo"]) <= 30 else 384)}px{";bottom:84px" if fig else ""}">{a["cuerpo"]}</div>' + fuente(a['fuente']) + '<p class="cred" style="top:92px;bottom:auto">← Esc vuelve a la lámina</p></section>')
# Láminas de QR a pantalla completa (Diego, 30-11): «qr» abre Habilita y «qr2» la página comercial; Esc vuelve.
QRS = [
    dict(code='QR', atajo='qr', qr='qr-habilita.svg', nombre='Lumine Habilita', url='diegoaam0109-ux.github.io/lumine/habilita',
         texto='Prototipo demostrable de la plataforma con que Lumine forma y valida a sus técnicos.',
         claves=['qr', 'código', 'Habilita', 'demo', 'técnicos', 'formación']),
    dict(code='QR2', atajo='qr2', qr='qr-ventas.svg', nombre='Plataforma comercial', url='diegoaam0109-ux.github.io/lumine/ventas',
         texto='Conoce la propuesta, calcula tu ahorro, verifica si tu auto es compatible y agenda un diagnóstico. Ahorro referencial, no garantizado.',
         claves=['qr', 'código', 'página comercial', 'plataforma', 'demo', 'cotizar']),
]
for j, q in enumerate(QRS):
    partes.append(f'<section class="lam negro qr-full" data-n="{len(L) + 2 + len(A) + j}">'
                  f'<div class="qr-wrap"><div class="qr-placa"><img src="recursos/{q["qr"]}" alt="Código QR a {q["nombre"]}"></div>'
                  f'<div class="qr-txt"><p class="ceja">Código QR <b>Escanéalo con la cámara</b></p><h2 class="tit">{pc(q["nombre"])} <em>pruébala tú mismo</em></h2>'
                  f'<p class="qr-desc">{q["texto"]}</p><p class="qr-url">{q["url"]}</p></div></div>'
                  '<p class="cred" style="top:92px;bottom:auto">← Esc vuelve a la lámina</p></section>')
# Versión de los archivos para que GitHub Pages no sirva copias viejas.
V = hashlib.md5((''.join(partes) + ''.join(open(os.path.join(DEF, 'recursos', f), encoding='utf-8').read() for f in ('defensa.css', 'laminas.js', 'marca.js'))
                 + ''.join(open(os.path.join(DEF, '..', 'engine', f), encoding='utf-8').read() for f in ('deck.js', 'deck.css'))).encode()).hexdigest()[:10]
pagina = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><link rel="icon" href="data:,"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lumine Motors · Defensa final · láminas</title>
<link rel="stylesheet" href="recursos/defensa.css?v={V}"></head>
<body><svg width="0" height="0" style="position:absolute" aria-hidden="true">{RAYADO_DEF}</svg><div id="escenario">
{chr(10).join(partes)}
</div>
<script src="recursos/marca.js?v={V}"></script>
<script>
/* Logo y autos dibujados. */
document.querySelectorAll('[data-logo]').forEach(e => e.innerHTML = LUMINE.logo(+e.dataset.logo || 40));
const A_ = LUMINE.auto();
document.querySelectorAll('[data-auto]').forEach(g => {{
  const m = g.dataset.auto;
  if (m === 'mini') {{ g.innerHTML = A_.carroceria + A_.ruedas + '<rect class="letrero" x="700" y="104" width="76" height="22" rx="3"/>'; return; }}
  g.innerHTML = A_.carroceria + A_.ventanas + A_.lineas + A_.ruedas + A_.motor + A_.cables + A_.control + A_.baterias + A_.electrico +
    (m === 'colectivo' ? '<rect class="letrero" x="690" y="100" width="90" height="26" rx="3"/>' : '');
  g.querySelectorAll('path,circle,rect,line').forEach(e => e.setAttribute('pathLength', '1'));
}});
</script>
<script src="recursos/laminas.js?v={V}"></script>
</body></html>'''
open(os.path.join(DEF, 'laminas.html'), 'w').write(pagina)

# ---------------------------------------------------------------- deck-data.js
def pasos(html_):
    fs = sorted({int(x) for x in re.findall(r'data-f="(\d+)"', html_)} - {0})
    assert fs == list(range(1, len(fs) + 1)), f'pasos con huecos: {fs}'
    return len(fs)
slides = []
for i, s in enumerate(L, 1):
    notas = nombres(''.join(f'<p>{p}</p>' for p in s['notas']))
    e = dict(title=s['titulo'], frame=f'laminas.html?embed&v={V}#lamina-{i}', preview=f'laminas.html?embed&todo&v={V}#lamina-{i}', who=s['who'], sec=s['sec'],
             notes=notas, steps=pasos(s['cuerpo']))
    if s['turnos']: e['turnos'] = s['turnos']
    e['guion'] = s.get('guion', [])
    e.update(s['extra'])
    slides.append(e)
n_idx = len(L) + 1
links = []
for k, a in enumerate(A):
    x, y, w, h = cajas[a['code']]
    links.append({'to': len(L) + 2 + k, 'box': {'x': round(x / 19.2, 2), 'y': round(y / 10.8, 2), 'w': round(w / 19.2, 2), 'h': round(h / 10.8, 2)}})
slides.append(dict(title='Índice de anexos', frame=f'laminas.html?embed&v={V}#lamina-{n_idx}', preview=f'laminas.html?embed&todo&v={V}#lamina-{n_idx}', notes='<p>Índice de anexos: clic en uno para abrirlo, o tecla P para buscar.</p>', links=links))
annex = []
for k, a in enumerate(A):
    n = len(L) + 2 + k
    slides.append(dict(title=f'{a["code"]} {a["titulo"]}', frame=f'laminas.html?embed&v={V}#lamina-{n}', preview=f'laminas.html?embed&todo&v={V}#lamina-{n}',
                       notes=f'<p>Anexo {a["code"]}: {a["pregunta"]}</p>'))
    annex.append(dict(code=a['code'], title=f'{a["code"]} {a["titulo"]}', question=a['pregunta'], keywords=a['claves'], slide=n))
atajos = {}
for j, q in enumerate(QRS):
    n = len(L) + 2 + len(A) + j
    slides.append(dict(title=f'{q["code"]} {q["nombre"]}', frame=f'laminas.html?embed&v={V}#lamina-{n}', preview=f'laminas.html?embed&todo&v={V}#lamina-{n}',
                       notes=f'<p>Código QR a {q["nombre"]}. Esc vuelve a la lámina de origen.</p>'))
    annex.append(dict(code=q['code'], title=f'{q["code"]} {q["nombre"]}', question=f'¿Podemos probar {q["nombre"]}?', keywords=q['claves'], slide=n))
    atajos[q['atajo']] = n
pos = {s_['titulo']: i for i, s_ in enumerate(L, 1)}
recorte = [dict(n=pos[t], title=t, sec=L[pos[t] - 1]['sec'], motivo=m) for t, m in RECORTE]
preguntas = [dict(quien=q, pregunta=pr, respuesta=r, anexo=a) for q, pr, r, a in PREGUNTAS]
tipo = [dict(area=a, n=n, tema=t, anexo=x) for a, n, t, x in PREGUNTAS_TIPO]
deck = dict(title='Lumine Motors · Defensa final', mainSlides=len(L), transition=250, videoNavega=True, atajos=atajos, atajosAyuda='qr + Enter Lumine Habilita · qr2 + Enter plataforma comercial (Esc vuelve)', oradores=['Diego', 'Torres', 'Lukas'], ppm=PPM, slides=slides, annex=annex, recorte=recorte, preguntas=preguntas, tipo=tipo)
js = 'window.DECK = ' + json.dumps(deck, ensure_ascii=False, indent=1) + ';\n'
open(os.path.join(DEF, 'deck-data.js'), 'w').write(js)

# ---------------------------------------------------------------- index.html y descargas.html (sitio publicado)
open(os.path.join(DEF, 'index.html'), 'w').write(f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><link rel="icon" href="data:,">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lumine Motors · Defensa final</title>
<link rel="stylesheet" href="../engine/deck.css?v={V}"></head><body>
<script src="deck-data.js?v={V}"></script><script src="../engine/deck.js?v={V}"></script>
</body></html>
''')
open(os.path.join(DEF, 'descargas.html'), 'w').write(f'''<!doctype html><html lang="es"><meta charset="utf-8"><link rel="icon" href="data:,"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lumine · Defensa final · Archivos</title><link rel="stylesheet" href="../engine/deck.css?v={V}"><body class="home"><main><h1>LUMINE · DEFENSA FINAL</h1><p class="sub">{len(L)} láminas + {len(A)} anexos · Ruta 213 · 19 minutos de exposición</p><a class="card" href="./"><b>ABRIR PRESENTACIÓN</b>Pasos por clic, vista del orador con O y anexos con P</a><a class="card" href="guion.html?v={V}"><b>GUION</b>Quién habla, cuánto dura cada lámina y qué se dice</a><a class="card" href="descargas/Grupo_01_LumineMotors_Defensa.pdf?v={V}"><b>PDF DE RESPALDO</b>Las {len(L)} láminas, el índice y los anexos en su estado final</a><a class="card" href="descargas/Guion_Defensa.pdf?v={V}"><b>GUION EN PDF</b>Para imprimir y ensayar</a><a class="card" href="descargas/Lumine_Defensa_sin_conexion.zip?v={V}"><b>PAQUETE SIN CONEXIÓN</b>Descomprimir y abrir defensa/index.html: funciona sin internet</a></main></body></html>
''')

# ---------------------------------------------------------------- control: titulares y palabras
def palabras(h):
    t = re.sub(r'<svg.*?</svg>', ' ', h, flags=re.S); t = re.sub(r'<p class="(fuente|ceja|cred|provisional)".*?</p>', ' ', t, flags=re.S)
    t = re.sub(r'<h2 class="tit">.*?</h2>', ' ', t, flags=re.S); t = re.sub(r'<[^>]+>', ' ', t)
    return len([w for w in H.unescape(t).split() if re.search(r'\w', w)])
tot = 0
for i, s in enumerate(L, 1):
    tw = len(s['titulo'].replace('Portada: ', '').replace('Cierre: ', '').split()); pw = palabras(s['cuerpo']); tot += s['sec']
    aviso = ('  TITULAR LARGO' if tw > 12 else '') + ('  CUERPO > 30' if pw > 30 else '')
    print(f'{i:2d} {s["who"]:<22} {s["sec"]:>3}s  {tw:2d} pal. tít.  {pw:3d} pal. cuerpo  {s["titulo"]}{aviso}')
print(f'Total: {tot} s = {tot // 60} min {tot % 60} s; {len(L)} láminas + índice + {len(A)} anexos')
