#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Genera la web de la guía a partir de contenido/, prompts/ y datos/.

Uso: python3 construir.py   (necesita pandoc)

Marcas propias del Markdown:
  ::: paso … :::             una acción numerada, con su título en ###
  ::: plegado Título … :::   un apartado plegado
  [texto](ayuda:clave)       enlace a una ficha de la Ayuda; se abre sin salir de la página
  {{prompt:x}}               el prompt prompts/<idioma>/x.txt, con su botón de copiar
  {{formulario:x}}           igual, con los campos de tema y edad que lo completan
  {{captura:archivo|alt|pie}}  una imagen de imagenes/, que se amplía
  {{chatbots}} {{selectores}} {{terminal}} {{instalar}} {{arrancar}} {{volver}} {{aviso}}
                             salen de datos/consolas.json
"""
import functools
import hashlib, html, json, re, subprocess
from pathlib import Path

RAIZ = Path(__file__).parent
IDIOMA = "es"
IDIOMAS = {"es": "Español", "ca": "Català", "gl": "Galego", "eu": "Euskara", "en": "English"}
USADOS = {}
NOMBRE = "Vibe coding en marcha"
LEMA = "Crear aplicaciones educativas con inteligencia artificial, desde el primer día"
DATOS = json.loads((RAIZ / "datos/consolas.json").read_text(encoding="utf-8"))
PASOS = [
    (1, "Nunca he creado una aplicación", "Se hace una actividad sencilla en un chat de IA. No hay que instalar nada.", "Empezar aquí", "paso-1.html"),
    (2, "Ya he hecho alguna en el chat y quiero algo más completo", "Se crea una aplicación con varias pantallas, también desde el navegador.", "Ir al paso 2", "paso-2.html"),
    (3, "Mis aplicaciones crecen y quiero tenerlas en mi ordenador", "Se instala un programa que crea y cambia los archivos.", "Ir al paso 3", "paso-3.html"),
    (4, "Quiero que la IA también pruebe la aplicación, arregle sus fallos y la publique", "Se trabaja con una consola, escribiendo como en un chat.", "Ir al paso 4", "paso-4.html"),
]
CHATBOTS = [("Gemini", "https://gemini.google.com/"), ("ChatGPT", "https://chatgpt.com/"), ("Claude", "https://claude.ai/")]
e = html.escape
WEB = "https://vibe-coding-educativo.github.io/vibe-en-marcha/"
RESPONSABLE = "https://vibe-coding-educativo.github.io/vibe-responsable/"


def T(s):
    """Texto de la interfaz en el idioma que se construye. El original es el castellano; el resto, en textos/<idioma>.json."""
    if not s: return s
    USADOS[s] = 1
    if IDIOMA == "es": return s
    if s not in TEXTOS: FALTAN.setdefault(IDIOMA, []).append(s); return s
    return TEXTOS[s]


TEXTOS, FALTAN = {}, {}


def huella(ruta):
    return hashlib.sha256((RAIZ / ruta).read_bytes()).hexdigest()[:8]


def icono(n):
    s = re.sub(r"<!--.*?-->", "", (RAIZ / f"recursos/iconos/{n}.svg").read_text(encoding="utf-8"), flags=re.S)
    return ('<svg class="icono" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round">' + re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1).strip() + "</svg>")


@functools.lru_cache(maxsize=None)
def pandoc(md):
    h = subprocess.run(["pandoc", "-f", "markdown-auto_identifiers", "-t", "html5", "--wrap=none"], input=md,
                       capture_output=True, text=True, check=True).stdout.strip()
    h = re.sub(r'<tr class="(?:header|odd|even)">', "<tr>", h)     # las versiones antiguas de pandoc las añaden
    h = re.sub(r'href="ayuda:([a-z]+)"', r'class="termino" href="ayuda.html#\1" data-ayuda="\1"', h)
    return re.sub(r'<a href="(https?://[^"]+)"', r'<a target="_blank" rel="noopener" href="\1"', h)


def prompt(clave):
    return (RAIZ / f"prompts/{IDIOMA}/{clave}.txt").read_text(encoding="utf-8").strip()


def copiable(texto, clase="prompt", rotulo=None):
    rotulo = rotulo or T("Copiar el prompt")
    return (f'<div class="copiable {clase}"><p class="texto" tabindex="0">{texto}</p>'
            f'<button type="button" class="copiar">{icono("copy")}<span>{rotulo}</span></button></div>')


def formulario(clave):
    t = e(prompt(clave)).replace("{tema}", '<mark data-campo="tema">' + T("las fracciones equivalentes") + "</mark>") \
                        .replace("{edad}", '<mark data-campo="edad">11</mark>')
    return (f'<div class="campos"><label>{T("Tema que se practica")} <input data-para="tema" value="{T("las fracciones equivalentes")}" autocomplete="off"></label>'
            f'<label class="corto">{T("Edad")} <input data-para="edad" value="11" inputmode="numeric" autocomplete="off"></label></div>' + copiable(t))


def variantes(f, clase=""):
    """Una versión del contenido por sistema y consola; el script deja a la vista la elegida."""
    v = []
    for s in DATOS["sistemas"]:
        for c in DATOS["consolas"]:
            r = f(s, DATOS["consolas"][c])
            if r:
                v.append(f'<div data-sistema="{s}" data-consola="{c}">{r}</div>')
    return "".join(v)


def selectores(solo=None):
    def grupo(nombre, titulo, op):
        return (f'<fieldset class="selector"><legend>{titulo}</legend>' + "".join(
            f'<label><input type="radio" name="{nombre}" value="{k}"{" checked" if i == 0 else ""}><span><b>{e(n)}</b>{f"<small>{e(d)}</small>" if d else ""}</span></label>'
            for i, (k, n, d) in enumerate(op)) + "</fieldset>")
    if solo:
        return '<div class="selectores">' + grupo("consola", T("Programa"), [(k, v["nombre"], T(v["coste"])) for k, v in DATOS[solo].items()]) + "</div>"
    return ('<div class="selectores">' + grupo("sistema", T("Ordenador"), [(k, v["nombre"], "") for k, v in DATOS["sistemas"].items()])
            + grupo("consola", T("Consola"), [(k, v["nombre"], T(v["coste"])) for k, v in DATOS["consolas"].items()]) + "</div>")


def orden(s, c, que):
    a = "copiable orden"
    if que == "instalar":
        t = c["windows"] if s == "windows" else c["unix"]
    elif que == "arrancar":
        t = f'mkdir {T("mi-primera-app")}; cd {T("mi-primera-app")}; {c["orden"]}'
    else:
        t = f'cd {T("mi-primera-app")}; {c["orden"]}'
    return copiable(e(t), "orden", T("Copiar la orden"))


def bloque(m):
    n, _, arg = m.group(1).partition(":")
    if n == "prompt": return copiable(e(prompt(arg)))
    if n == "formulario": return formulario(arg)
    if n == "captura":
        f, alt, pie = arg.split("|")
        an, al = subprocess.run(["identify", "-format", "%w %h", str(RAIZ / "imagenes" / f)], capture_output=True, text=True, check=True).stdout.split()
        return (f'<figure><button type="button" class="ampliar" aria-label="{T("Ampliar la imagen:")} {e(alt)}"><img src="../imagenes/{f}?v={huella("imagenes/" + f)}" alt="{e(alt)}" width="{an}" height="{al}"></button>'
                f"<figcaption>{e(pie)}</figcaption></figure>")
    if n == "chatbots":
        return '<p class="botones">' + "".join(f'<a class="boton" target="_blank" rel="noopener" href="{u}">{T("Abrir")} {t}</a>' for t, u in CHATBOTS) + "</p>"
    if n == "selectores": return selectores()
    if n == "selector-escritorio": return selectores("escritorio")
    if n == "boton":
        t, u = arg.split("|"); return f'<p><a class="boton" {"target=_blank rel=noopener " if u.startswith("http") else ""}href="{u}">{e(t)}</a></p>'
    if n == "descargar": return "".join(f'<p data-consola="{k}"><a class="boton" target="_blank" rel="noopener" href="{v["descarga"]}">{T("Descargar")} {e(v["nombre"].split(" (")[0])}</a></p>' for k, v in DATOS["escritorio"].items())
    if n == "abrir-carpeta": return "".join(f'<p data-consola="{k}">{T(v["carpeta"])}</p>' for k, v in DATOS["escritorio"].items())
    if n == "ciclo": return ciclo()
    if n == "sistemas": return sistemas()
    if n == "niveles": return niveles()
    if n == "declaracion": return declaracion()
    if n == "ideas": return ideas()
    if n == "ejemplo-iteracion": return ejemplo_iteracion()
    if n == "terminal": return "".join(f'<p data-sistema="{k}">{T(v["terminal"])}</p>' for k, v in DATOS["sistemas"].items())
    if n in ("instalar", "arrancar", "volver"): return variantes(lambda s, c: orden(s, c, n))
    if n == "aviso": return "".join(f'<p class="aviso" data-consola="{k}">{e(T(v["aviso"]))}</p>' for k, v in DATOS["consolas"].items() if v["aviso"])
    raise SystemExit(f"Marca desconocida: {n}")


def capturas_al_lado(m):
    """En cada paso, las capturas van juntas en su columna; en el móvil quedan debajo del texto."""
    li, fig = m.group(0), re.findall(r"<figure>.*?</figure>", m.group(0), re.S)
    if not fig: return li
    for f in fig: li = li.replace(f, "")
    ini = li.index(">") + 1
    return f'{li[:ini]}<div class="con-capturas"><div>{li[ini:-5]}</div><div class="capturas">{"".join(fig)}</div></div></li>'


def ciclo():
    return ('<ol class="ciclo">' + "".join(f"<li><b>{T(a)}</b><span>{T(d)}</span></li>" for a, d in [
        ("Probar", "como lo haría el alumnado"), ("Anotar", "qué falla y qué se esperaba"),
        ("Pedir", "un solo cambio"), ("Guardar", "la versión que funciona")])
        + f'</ol><p class="vuelta">{T("Y otra vez desde el principio, hasta que sirva para la clase.")}</p>')


NIVELES = [("Trabajo completamente humano", "No se utiliza IA en ninguna etapa."),
           ("Asistencia técnica por IA", "La IA corrige, traduce o reformula material de la persona, sin aportar ideas."),
           ("Planificación y estructuración asistida por IA", "La IA ayuda a planificar; la persona desarrolla el contenido."),
           ("Asistencia parcial de IA", "La IA hace un borrador y la persona lo reconstruye en gran parte."),
           ("Colaboración avanzada humano-IA (cocreación)", "La persona y la IA desarrollan el resultado en un diálogo continuo."),
           ("Supervisión humana de IA autónoma", "La IA genera el producto final y la persona lo revisa y lo valida.")]


def niveles():
    return '<ol class="niveles" start="0">' + "".join(
        f'<li><a target="_blank" rel="noopener" href="https://jjdeharo.github.io/miae/{IDIOMA}/?nivel={n}"><b>{T("Nivel")} {n}. {T(a)}</b></a><span>{T(d)}</span></li>'
        for n, (a, d) in enumerate(NIVELES)) + "</ol>"


def declaracion():
    """La declaración se compone con el nivel, la IA y lo comprobado; el script la actualiza."""
    op = "".join(f'<option value="{n}" data-nombre="{e(T(a))}"{" selected" if n == 4 else ""}>{T("Nivel")} {n}. {e(T(a))}</option>' for n, (a, _) in enumerate(NIVELES))
    m = lambda c, v: f'<mark data-campo="{c}">{e(v)}</mark>'
    frase = e(T("Creada con ayuda de {ia}: {nivel} del MIAE. La persona responsable ha comprobado {comprobado}."))
    frase = (frase.replace("{ia}", m("ia", T("[nombre de la IA]"))).replace("{comprobado}", m("comprobado", T("los contenidos y el funcionamiento")))
             .replace("{nivel}", f'<mark data-campo="nivel" data-plantilla="{e(T("nivel {n} ({nombre})"))}">{e(T("nivel {n} ({nombre})").replace("{n}", "4").replace("{nombre}", T(NIVELES[4][0])))}</mark>'))
    return (f'<div class="campos declarar"><label>{T("Nivel")} <select data-nivel>{op}</select></label>'
            f'<label>{T("IA utilizada")} <input data-para="ia" autocomplete="off" placeholder="{e(T("[nombre de la IA]"))}"></label>'
            f'<label>{T("Qué se ha comprobado")} <input data-para="comprobado" value="{e(T("los contenidos y el funcionamiento"))}" autocomplete="off"></label></div>'
            + copiable(frase, rotulo=T("Copiar la declaración")))


TIPOS = [("chat", "Chatbots", "Para una página o una actividad sencilla."), ("web", "Webs para crear aplicaciones", "Para varias pantallas, sin instalar nada."),
         ("escritorio", "Aplicaciones de escritorio y consolas", "Para trabajar con los archivos del ordenador."), ("editor", "Editores de código", "Para ver el código mientras la IA lo cambia.")]


def sistemas():
    d = json.loads((RAIZ / "datos/sistemas.json").read_text(encoding="utf-8"))
    a, m, dia = d["comprobado"].split("-")
    sal = []
    for k, tit, para in TIPOS:
        filas = "".join(
            f'<tr><td data-t=""><a target="_blank" rel="noopener" href="{s["url"]}"><b>{e(s["nombre"])}</b></a><small>{e(s["empresa"])}</small></td>'
            f'<td data-t="{T("Gratis")}">{e(T(s["gratis"]))}</td><td data-t="{T("Edad mínima")}">{e(T(s["edad"] or "No consta"))}</td>'
            f'<td data-t="{T("Sacar los archivos")}">{e(T(s["exporta"] or "No consta"))}</td><td data-t="{T("Datos")}">{e(T(s["datos"] or "No consta"))}</td></tr>'
            for s in d["sistemas"] if s["tipo"] == k)
        sal.append(f'<h2>{T(tit)}</h2><p>{T(para)} {T("Comprobado el")} {int(dia)}/{int(m)}/{a}.</p><table class="sistemas"><thead><tr><th>{T("Sistema")}</th><th>{T("Gratis")}</th><th>{T("Edad mínima")}</th><th>{T("Sacar los archivos")}</th><th>{T("Datos")}</th></tr></thead><tbody>{filas}</tbody></table>')
    return "".join(sal)


def ideas():
    d = json.loads((RAIZ / f"prompts/{IDIOMA}/ideas.json").read_text(encoding="utf-8"))
    def una(i):
        f = f'idea-{i["id"]}.webp'
        fig = bloque(re.match(r"(.*)", f'captura:{f}|{i["titulo"]}|{i["pie"]}')) if (RAIZ / "imagenes" / f).exists() else ""
        return (f'<details id="{i["id"]}"><summary><b>{e(i["titulo"])}</b><small>{e(i["materia"])} · {e(i["edad"])}</small></summary><div><p>{e(i["que"])}</p>'
                + copiable(e(i["prompt"] + " " + d["final"])) + fig
                + f'<p><a class="boton" target="_blank" rel="noopener" href="../aplicaciones/es/{i["id"]}.html">{T("Abrir la aplicación")}</a></p></div></details>')
    return '<div class="ideas">' + "".join(map(una, d["ideas"])) + "</div>"


def ejemplo_iteracion():
    return cuerpo((RAIZ / f"contenido/{IDIOMA}/ejemplo-iteracion.md").read_text(encoding="utf-8"))


def cuerpo(md):
    """Convierte por partes para que las marcas no pasen por pandoc."""
    guardado = []
    for k, v in {"vcer-md": f"{RESPONSABLE}{IDIOMA}/evaluacion-vibe-responsable.md", "vcer": f"{RESPONSABLE}{IDIOMA}/vcer.html", "miae": f"https://jjdeharo.github.io/miae/{IDIOMA}/"}.items():
        md = md.replace("{{" + k + "}}", v)
    md = re.sub(r"\{\{incluir:(.+?)\}\}", lambda m: (RAIZ / f"contenido/{IDIOMA}/{m.group(1)}.md").read_text(encoding="utf-8"), md)
    def aparta(m):
        guardado.append(bloque(m)); return f"\n\nBLOQUE{len(guardado) - 1}FIN\n\n"
    md = re.sub(r"\{\{(.+?)\}\}", aparta, md)
    sal, abierto = [], False
    for t in re.split(r"(^:::.*?^:::$)", md, flags=re.M | re.S):
        if t.startswith("::: paso"):
            if not abierto: sal.append('<ol class="pasos">'); abierto = True
            cab, _, r = t[8:-3].partition("\n")
            ancla = re.search(r"\{#(.+?)\}", cab)
            sal.append(f"<li{f' id={ancla[1]}' if ancla else ''}>" + pandoc(r) + "</li>")
        elif t.startswith("::: plegado"):
            tit, _, r = t[11:-3].partition("\n")
            tit, _, ancla = tit.strip().partition(" {#")
            sal.append(f"<details{f' id={ancla[:-1]}' if ancla else ''}><summary>{e(tit)}</summary><div>{pandoc(r)}</div></details>")
        elif t.strip():
            if abierto: sal.append("</ol>"); abierto = False
            sal.append(pandoc(t))
    if abierto: sal.append("</ol>")
    h = "\n".join(sal)
    h = re.sub(r"(?:<p>)?BLOQUE(\d+)FIN(?:</p>)?", lambda m: guardado[int(m.group(1))], h)
    return re.sub(r"<li(?: id=\w+)?><h3>.*?</li>(?=\s*(?:<li|</ol>))", capturas_al_lado, h, flags=re.S)


def fichas():
    md = (RAIZ / f"contenido/{IDIOMA}/ayuda.md").read_text(encoding="utf-8")
    return [(k.strip(), t.strip(), pandoc(c)) for k, t, c in re.findall(r"^## (\S+) \| (.+?)\n(.*?)(?=^## |\Z)", md, re.M | re.S)]


def marco(archivo, titulo, contenido, paso=0):
    nav = ([(u, f'<span class="pal{" una" if n == 1 else ""}">{T("Paso")} </span>{n}') for n, *_, u in PASOS]
           + [(u, T(n)) for u, n in (("ideas.html", "Ideas"), ("sistemas.html", "Sistemas"), ("evaluar.html", "Evaluar"), ("publicar.html", "Publicar"), ("buenas-practicas.html", "Buenas prácticas"), ("si-algo-falla.html", "Si algo falla"))])
    enl = "".join(f'<a href="{a}"{" aria-current=page" if a == archivo or (a, archivo) == ("publicar.html", "github.html") else ""}>{n}</a>' if a else f'<span title="{T("En preparación")}">{n}</span>' for a, n in nav)
    ay = "".join(f'<details data-ficha="{k}"><summary>{e(t)}</summary><div>{c}</div></details>' for k, t, c in fichas())
    f = "" if archivo == "index.html" else archivo
    alternos = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{WEB}{k}/{f}">' for k in LISTOS)
    idiomas = (f'<details class="idiomas"><summary aria-label="{T("Idioma")}: {IDIOMAS[IDIOMA]}">{icono("languages")}<span>{IDIOMA}</span></summary><div>'
               + "".join(f'<a href="../{k}/{f}" lang="{k}" hreflang="{k}"{" aria-current=true" if k == IDIOMA else ""}>{IDIOMAS[k]}</a>' for k in LISTOS) + "</div></details>") if len(LISTOS) > 1 else ""
    pag = f"""<!DOCTYPE html>
<html lang="{IDIOMA}" data-paso="{paso}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}{"" if archivo == "index.html" else " | " + NOMBRE}</title>
<meta name="description" content="{e(T(LEMA))}.">
<meta name="author" content="Juan José de Haro">
<meta name="robots" content="noindex">
{alternos}
<link rel="canonical" href="https://vibe-coding-educativo.github.io/vibe-en-marcha/{IDIOMA}/{"" if archivo == "index.html" else archivo}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(T(LEMA))}.">
<meta property="og:url" content="https://vibe-coding-educativo.github.io/vibe-en-marcha/{IDIOMA}/{"" if archivo == "index.html" else archivo}">
<link rel="license" href="https://creativecommons.org/licenses/by-sa/4.0/deed.{IDIOMA}">
<link rel="icon" href="../recursos/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="../recursos/estilos.css?v={huella("recursos/estilos.css")}">
<script src="../recursos/guia.js?v={huella("recursos/guia.js")}"></script>
</head>
<body data-copiado="{T("Copiado")}">
<a class="saltar" href="#contenido">{T("Saltar al contenido")}</a>
<header><div class="ancho">
<a class="sitio" href="./"><img src="../recursos/logo.svg" alt="" width="30" height="30"><span>{NOMBRE}</span></a>
<nav aria-label="{T("Secciones")}">{enl}</nav>
<div class="utiles">{idiomas}<a class="abre-ayuda" href="ayuda.html">{T("Ayuda")}</a>
<button type="button" class="tema" aria-label="{T("Cambiar entre tema claro y oscuro")}" title="{T("Cambiar entre tema claro y oscuro")}">{icono("moon")}{icono("sun")}</button></div>
</div></header>
<main id="contenido">
{contenido}
</main>
<footer><div class="ancho"><p>© 2026 <a href="https://jjdeharo.github.io/">Juan José de Haro</a>. {T("Contenidos bajo")} <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.{IDIOMA}">CC BY-SA 4.0</a>. {T("Creado con ayuda de IA.")}</p></div></footer>
<dialog id="ayuda" aria-labelledby="ayuda-t"><div class="cab"><h2 id="ayuda-t">{T("Ayuda")}</h2><button type="button" class="cerrar" aria-label="{T("Cerrar la ayuda")}">{icono("x")}</button></div><div class="fichas">{ay}</div></dialog>
<dialog id="visor" aria-label="{T("Imagen ampliada")}"><button type="button" class="cerrar" aria-label="{T("Cerrar la imagen")}">{icono("x")}</button><img alt=""></dialog>
</body>
</html>
"""
    (RAIZ / IDIOMA).mkdir(exist_ok=True)
    (RAIZ / IDIOMA / archivo).write_text(pag, encoding="utf-8")


def portada():
    p = "".join(
        f'<li class="p{n}">' + (f'<a href="{u}">' if u else '<div class="pendiente">') +
        f'<span class="num">{T("Paso")} {n}</span><b>{T("«")}{e(T(t))}{T("»")}</b><span class="desc">{e(T(d))}</span>'
        f'<span class="ir">{T(r) + icono("arrow-right") if u else T("En preparación")}</span>' + ("</a>" if u else "</div>") + "</li>"
        for n, t, d, r, u in PASOS)
    marco("index.html", NOMBRE, f"""<section class="portada ancho">
<h1>{T("Crear una aplicación educativa hablando con la IA")}</h1>
<p class="entrada">{T("Esta guía es para docentes que quieren hacer sus propias actividades interactivas sin saber programar. <strong>La primera vez, se empieza por el paso 1.</strong> Con alguna aplicación ya hecha, basta con elegir la frase que mejor describa la situación de cada persona. En todos los pasos se trabaja igual: se pide, se prueba y se corrige las veces que haga falta.")}</p>
<ol class="escalera">{p}</ol>
<p class="tras">{T('Si falta una idea, hay <a href="ideas.html">doce para empezar</a>. Para comparar programas, están los <a href="sistemas.html">sistemas más usados</a>. Con la aplicación ya hecha, conviene <a href="evaluar.html">evaluarla</a> y ver <a href="publicar.html">dónde publicarla</a>. Las <a href="buenas-practicas.html">buenas prácticas</a> ayudan a que salga mejor, y si no funciona, se puede consultar <a href="si-algo-falla.html">qué hacer cuando algo falla</a>.')}</p>
</section>""")


def pagina(a):
    cab, _, md = (RAIZ / f"contenido/{IDIOMA}/{a}.md").read_text(encoding="utf-8").partition("\n\n")
    d = dict(l.split(": ", 1) for l in cab.splitlines())
    n = int(d["paso"])
    num = f'<p class="num">{T("Paso")} {n}</p>' if n else ""
    marco(a + ".html", d["titulo"], f'<div class="franja"><div class="ancho">{num}<h1>{e(d["titulo"])}</h1><p class="entrada">{pandoc(d["entrada"])[3:-4]}</p></div></div>'
          f'<article class="ancho">{cuerpo(md)}</article>', n)


PAGINAS = ("paso-1", "paso-2", "paso-3", "paso-4", "publicar", "github", "ideas", "sistemas", "evaluar", "buenas-practicas", "si-algo-falla")
LISTOS = [k for k in IDIOMAS if k == "es" or (RAIZ / f"textos/{k}.json").exists()]


def main():
    global IDIOMA, TEXTOS
    for IDIOMA in LISTOS:
        TEXTOS = {} if IDIOMA == "es" else json.loads((RAIZ / f"textos/{IDIOMA}.json").read_text(encoding="utf-8"))
        portada()
        for a in PAGINAS: pagina(a)
        marco("ayuda.html", T("Ayuda"), f'<div class="franja"><div class="ancho"><h1>{T("Ayuda")}</h1></div></div><article class="ancho">'
              + "".join(f'<section id="{k}"><h2>{e(t)}</h2>{c}</section>' for k, t, c in fichas()) + "</article>")
    (RAIZ / "textos").mkdir(exist_ok=True)
    (RAIZ / "textos/fuente.json").write_text(json.dumps(list(USADOS), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (RAIZ / "index.html").write_text(f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>{NOMBRE}</title><script>var l={json.dumps(LISTOS)},n=(navigator.languages||[navigator.language]).map(function(x){{return x.slice(0,2)}}).find(function(x){{return l.includes(x)}});location.replace((n||"en")+"/")</script><noscript><meta http-equiv="refresh" content="0; url=es/"></noscript><a href="es/">{NOMBRE}</a></html>\n', encoding="utf-8")
    if FALTAN: raise SystemExit("Textos sin traducir: " + json.dumps(FALTAN, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
