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
import hashlib, html, json, re, subprocess
from pathlib import Path

RAIZ = Path(__file__).parent
IDIOMA = "es"
NOMBRE = "Vibe coding en marcha"
LEMA = "Crear aplicaciones educativas con inteligencia artificial, desde el primer día"
DATOS = json.loads((RAIZ / "datos/consolas.json").read_text(encoding="utf-8"))
PASOS = [
    (1, "Una página en el chat", "Una actividad de una sola página, creada en la web de un chatbot. No se instala nada.", "paso-1.html"),
    (2, "Una aplicación de varias pantallas", "Se crea y se publica en una misma web, como Google AI Studio.", None),
    (3, "Los archivos, en el ordenador", "Una aplicación de escritorio crea y cambia los archivos del proyecto.", None),
    (4, "La IA trabaja en el ordenador", "Desde la consola, la IA crea la aplicación, la prueba y corrige sus errores.", "paso-4.html"),
]
CHATBOTS = [("Gemini", "https://gemini.google.com/"), ("ChatGPT", "https://chatgpt.com/"), ("Claude", "https://claude.ai/")]
e = html.escape


def huella(ruta):
    return hashlib.sha256((RAIZ / ruta).read_bytes()).hexdigest()[:8]


def icono(n):
    s = re.sub(r"<!--.*?-->", "", (RAIZ / f"recursos/iconos/{n}.svg").read_text(encoding="utf-8"), flags=re.S)
    return ('<svg class="icono" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round">' + re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1).strip() + "</svg>")


def pandoc(md):
    h = subprocess.run(["pandoc", "-f", "markdown-auto_identifiers", "-t", "html5", "--wrap=none"], input=md,
                       capture_output=True, text=True, check=True).stdout.strip()
    h = re.sub(r'href="ayuda:([a-z]+)"', r'class="termino" href="ayuda.html#\1" data-ayuda="\1"', h)
    return re.sub(r'<a href="(https?://[^"]+)"', r'<a target="_blank" rel="noopener" href="\1"', h)


def prompt(clave):
    return (RAIZ / f"prompts/{IDIOMA}/{clave}.txt").read_text(encoding="utf-8").strip()


def copiable(texto, clase="prompt", rotulo="Copiar el prompt"):
    return (f'<div class="copiable {clase}"><p class="texto" tabindex="0">{texto}</p>'
            f'<button type="button" class="copiar">{icono("copy")}<span>{rotulo}</span></button></div>')


def formulario(clave):
    t = e(prompt(clave)).replace("{tema}", '<mark data-campo="tema">las fracciones equivalentes</mark>') \
                        .replace("{edad}", '<mark data-campo="edad">11</mark>')
    return ('<div class="campos"><label>Tema que se practica <input data-para="tema" value="las fracciones equivalentes" autocomplete="off"></label>'
            '<label class="corto">Edad <input data-para="edad" value="11" inputmode="numeric" autocomplete="off"></label></div>' + copiable(t))


def variantes(f, clase=""):
    """Una versión del contenido por sistema y consola; el script deja a la vista la elegida."""
    v = []
    for s in DATOS["sistemas"]:
        for c in DATOS["consolas"]:
            r = f(s, DATOS["consolas"][c])
            if r:
                v.append(f'<div data-sistema="{s}" data-consola="{c}">{r}</div>')
    return "".join(v)


def selectores():
    def grupo(nombre, titulo, op):
        return (f'<fieldset class="selector"><legend>{titulo}</legend>' + "".join(
            f'<label><input type="radio" name="{nombre}" value="{k}"{" checked" if i == 0 else ""}><span><b>{e(n)}</b>{f"<small>{e(d)}</small>" if d else ""}</span></label>'
            for i, (k, n, d) in enumerate(op)) + "</fieldset>")
    return ('<div class="selectores">' + grupo("sistema", "Ordenador", [(k, v["nombre"], "") for k, v in DATOS["sistemas"].items()])
            + grupo("consola", "Consola", [(k, v["nombre"], v["coste"]) for k, v in DATOS["consolas"].items()]) + "</div>")


def orden(s, c, que):
    a = "copiable orden"
    if que == "instalar":
        t = c["windows"] if s == "windows" else c["unix"]
    elif que == "arrancar":
        t = f'mkdir mi-primera-app; cd mi-primera-app; {c["orden"]}'
    else:
        t = f'cd mi-primera-app; {c["orden"]}'
    return copiable(e(t), "orden", "Copiar la orden")


def bloque(m):
    n, _, arg = m.group(1).partition(":")
    if n == "prompt": return copiable(e(prompt(arg)))
    if n == "formulario": return formulario(arg)
    if n == "captura":
        f, alt, pie = arg.split("|")
        an, al = subprocess.run(["identify", "-format", "%w %h", str(RAIZ / "imagenes" / f)], capture_output=True, text=True, check=True).stdout.split()
        return (f'<figure><button type="button" class="ampliar" aria-label="Ampliar la imagen: {e(alt)}"><img src="../imagenes/{f}?v={huella("imagenes/" + f)}" alt="{e(alt)}" width="{an}" height="{al}"></button>'
                f"<figcaption>{e(pie)}</figcaption></figure>")
    if n == "chatbots":
        return '<p class="botones">' + "".join(f'<a class="boton" target="_blank" rel="noopener" href="{u}">Abrir {t}</a>' for t, u in CHATBOTS) + "</p>"
    if n == "selectores": return selectores()
    if n == "terminal": return "".join(f'<p data-sistema="{k}">{v["terminal"]}</p>' for k, v in DATOS["sistemas"].items())
    if n in ("instalar", "arrancar", "volver"): return variantes(lambda s, c: orden(s, c, n))
    if n == "aviso": return "".join(f'<p class="aviso" data-consola="{k}">{e(v["aviso"])}</p>' for k, v in DATOS["consolas"].items() if v["aviso"])
    raise SystemExit(f"Marca desconocida: {n}")


def capturas_al_lado(m):
    """En cada paso, las capturas van juntas en su columna; en el móvil quedan debajo del texto."""
    li, fig = m.group(0), re.findall(r"<figure>.*?</figure>", m.group(0), re.S)
    if not fig: return li
    for f in fig: li = li.replace(f, "")
    return f'<li><div class="con-capturas"><div>{li[4:-5]}</div><div class="capturas">{"".join(fig)}</div></div></li>'


def cuerpo(md):
    """Convierte por partes para que las marcas no pasen por pandoc."""
    guardado = []
    def aparta(m):
        guardado.append(bloque(m)); return f"\n\nBLOQUE{len(guardado) - 1}FIN\n\n"
    md = re.sub(r"\{\{(.+?)\}\}", aparta, md)
    sal, abierto = [], False
    for t in re.split(r"(^:::.*?^:::$)", md, flags=re.M | re.S):
        if t.startswith("::: paso"):
            if not abierto: sal.append('<ol class="pasos">'); abierto = True
            sal.append("<li>" + pandoc(t[8:-3]) + "</li>")
        elif t.startswith("::: plegado"):
            tit, _, r = t[11:-3].partition("\n")
            sal.append(f"<details><summary>{e(tit.strip())}</summary><div>{pandoc(r)}</div></details>")
        elif t.strip():
            if abierto: sal.append("</ol>"); abierto = False
            sal.append(pandoc(t))
    if abierto: sal.append("</ol>")
    h = "\n".join(sal)
    h = re.sub(r"(?:<p>)?BLOQUE(\d+)FIN(?:</p>)?", lambda m: guardado[int(m.group(1))], h)
    return re.sub(r"<li><h3>.*?</li>", capturas_al_lado, h, flags=re.S)


def fichas():
    md = (RAIZ / f"contenido/{IDIOMA}/ayuda.md").read_text(encoding="utf-8")
    return [(k.strip(), t.strip(), pandoc(c)) for k, t, c in re.findall(r"^## (\S+) \| (.+?)\n(.*?)(?=^## |\Z)", md, re.M | re.S)]


def marco(archivo, titulo, contenido, paso=0):
    nav = [("paso-1.html", "Chat"), ("paso-4.html", "Consola"), ("github.html", "GitHub")]
    enl = "".join(f'<a href="{a}"{" aria-current=page" if a == archivo else ""}>{n}</a>' for a, n in nav)
    ay = "".join(f'<details data-ficha="{k}"><summary>{e(t)}</summary><div>{c}</div></details>' for k, t, c in fichas())
    pag = f"""<!DOCTYPE html>
<html lang="{IDIOMA}" data-paso="{paso}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}{"" if archivo == "index.html" else " | " + NOMBRE}</title>
<meta name="description" content="{e(LEMA)}.">
<meta name="author" content="Juan José de Haro">
<link rel="license" href="https://creativecommons.org/licenses/by-sa/4.0/deed.es">
<link rel="icon" href="../recursos/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="../recursos/estilos.css?v={huella("recursos/estilos.css")}">
<script src="../recursos/guia.js?v={huella("recursos/guia.js")}"></script>
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header><div class="ancho">
<a class="sitio" href="./"><img src="../recursos/logo.svg" alt="" width="30" height="30"><span>{NOMBRE}</span></a>
<nav aria-label="Secciones">{enl}</nav>
<div class="utiles"><a class="abre-ayuda" href="ayuda.html">Ayuda</a>
<button type="button" class="tema" aria-label="Cambiar entre tema claro y oscuro" title="Cambiar entre tema claro y oscuro">{icono("moon")}{icono("sun")}</button></div>
</div></header>
<main id="contenido">
{contenido}
</main>
<footer><div class="ancho"><p>© 2026 <a href="https://jjdeharo.github.io/">Juan José de Haro</a>. Contenidos bajo <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.es">CC BY-SA 4.0</a>. Creado con ayuda de IA. Muestra de trabajo.</p></div></footer>
<dialog id="ayuda" aria-labelledby="ayuda-t"><div class="cab"><h2 id="ayuda-t">Ayuda</h2><button type="button" class="cerrar" aria-label="Cerrar la ayuda">{icono("x")}</button></div><div class="fichas">{ay}</div></dialog>
<dialog id="visor" aria-label="Imagen ampliada"><button type="button" class="cerrar" aria-label="Cerrar la imagen">{icono("x")}</button><img alt=""></dialog>
</body>
</html>
"""
    (RAIZ / IDIOMA).mkdir(exist_ok=True)
    (RAIZ / IDIOMA / archivo).write_text(pag, encoding="utf-8")


def portada():
    p = "".join(
        f'<li class="p{n}">' + (f'<a href="{u}">' if u else '<div class="pendiente">') +
        f'<span class="num">Paso {n}</span><b>{e(t)}</b><span class="desc">{e(d)}</span>'
        f'<span class="ir">{"Crear la primera aplicación" + icono("arrow-right") if u else "En preparación"}</span>' + ("</a>" if u else "</div>") + "</li>"
        for n, t, d, u in PASOS)
    marco("index.html", NOMBRE, f"""<section class="portada ancho">
<h1>Crear una aplicación educativa hablando con la IA</h1>
<p class="entrada">Esta guía es para docentes que quieren hacer sus propias actividades interactivas sin saber programar. Se puede empezar por cualquiera de los cuatro pasos, y en todos se crea una aplicación desde el principio.</p>
<ol class="escalera">{p}</ol>
<p class="tras">Si la aplicación ya está hecha, se puede <a href="github.html">publicar en internet con GitHub</a>.</p>
</section>""")


def main():
    portada()
    for a in ("paso-1", "paso-4", "github"):
        cab, _, md = (RAIZ / f"contenido/{IDIOMA}/{a}.md").read_text(encoding="utf-8").partition("\n\n")
        d = dict(l.split(": ", 1) for l in cab.splitlines())
        n = int(d["paso"])
        marco(a + ".html", d["titulo"], f'<div class="franja"><div class="ancho">{f"<p class=num>Paso {n}</p>" if n else ""}<h1>{e(d["titulo"])}</h1><p class="entrada">{e(d["entrada"])}</p></div></div>'
              f'<article class="ancho">{cuerpo(md)}</article>', n)
    marco("ayuda.html", "Ayuda", '<div class="franja"><div class="ancho"><h1>Ayuda</h1></div></div><article class="ancho">'
          + "".join(f'<section id="{k}"><h2>{e(t)}</h2>{c}</section>' for k, t, c in fichas()) + "</article>")
    (RAIZ / "index.html").write_text(f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>{NOMBRE}</title><meta http-equiv="refresh" content="0; url=es/"><a href="es/">{NOMBRE}</a></html>\n', encoding="utf-8")


if __name__ == "__main__":
    main()
