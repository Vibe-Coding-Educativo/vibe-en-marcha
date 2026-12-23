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
  {{info:x}}                 una infografía con texto: camino, github, reparto, conversacion, agente, oficio, memoria o equipo
  {{etapas}}                 las cuatro páginas del paso 5
  {{chatbots}} {{selectores}} {{terminal}} {{instalar}} {{arrancar}} {{volver}} {{aviso}}
                             salen de datos/consolas.json
"""
import functools
import hashlib, html, json, re, subprocess
from pathlib import Path

RAIZ = Path(__file__).parent
IDIOMA = "es"
PAGINA = ""
IDIOMAS = {"es": "Español", "ca": "Català", "gl": "Galego", "eu": "Euskara", "en": "English"}
USADOS = {}
NOMBRE = "Vibe coding en marcha"
LEMA = "Crear aplicaciones educativas con inteligencia artificial, desde el primer día"
DATOS = json.loads((RAIZ / "datos/consolas.json").read_text(encoding="utf-8"))
PASOS = [
    (1, "Nunca he creado una aplicación", "Se hace una actividad sencilla en un chat de IA. No hay que instalar nada.", "Empezar aquí", "paso-1.html"),
    (2, "Ya he hecho alguna en el chat y quiero algo más completo", "Se crea una aplicación con varias pantallas, también desde el navegador.", "Ir al paso 2", "paso-2.html"),
    (3, "Mis aplicaciones crecen y quiero tenerlas en mi ordenador", "Se instala un programa que crea y cambia los archivos.", "Ir al paso 3", "paso-3.html"),
    (4, "Quiero trabajar con la IA desde la terminal", "Se trabaja con una consola, escribiendo como en un chat.", "Ir al paso 4", "paso-4.html"),
    (5, "Quiero que la IA trabaje sola y me entregue el resultado", "Se le encarga un trabajo, aprende de lo ya hecho y puede formar un equipo.", "Ir al paso 5", "paso-5.html"),
]
CHATBOTS = [("Gemini", "https://gemini.google.com/"), ("ChatGPT", "https://chatgpt.com/"), ("Claude", "https://claude.ai/")]
e = html.escape
WEB = "https://vibe-coding-educativo.github.io/vibe-en-marcha/"
GRUPO = "https://t.me/vceduca"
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


def dibujo(n):
    """Ilustración propia de recursos/dibujos: va dentro de la página y no aporta texto."""
    s = (RAIZ / f"recursos/dibujos/{n}.svg").read_text(encoding="utf-8").strip()
    return s.replace("<svg ", '<svg class="dibujo" aria-hidden="true" ', 1)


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


# Prompts del paso 5 con un hueco: su campo, el rótulo y un ejemplo
HUECOS = {"agente-crear": ("trabajo", "Qué se quiere conseguir", "revisar cada semana los enlaces de mis materiales y avisarme de los que no funcionan"),
          "agente-corregir": ("correccion", "Qué no sirve y por qué", "el informe es largo y lo importante no está al principio"),
          "agente-modelo": ("modelo", "Trabajo que sirve de modelo", "el agente que revisa los enlaces de mis materiales"),
          "agente-equipo": ("error", "Qué error se ha colado", "un enlace que funciona aparecía como roto")}


def formulario(clave):
    if clave in HUECOS:
        campo, rotulo, v = HUECOS[clave]
        v = T(v)
        return (f'<div class="campos"><label class="largo">{T(rotulo)} <input data-para="{campo}" value="{e(v)}" autocomplete="off"></label></div>'
                + copiable(e(prompt(clave)).replace("{" + campo + "}", f'<mark data-campo="{campo}">{e(v)}</mark>')))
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
        t, u = arg.split("|"); return f'<p><a class="boton" {"target=_blank rel=noopener " if u.startswith(("http", "../aplicaciones")) else ""}href="{u}">{e(t)}</a></p>'
    if n == "descargar": return "".join(f'<p data-consola="{k}"><a class="boton" target="_blank" rel="noopener" href="{v["descarga"]}">{T("Descargar")} {e(v["nombre"].split(" (")[0])}</a></p>' for k, v in DATOS["escritorio"].items())
    if n == "abrir-carpeta": return "".join(f'<p data-consola="{k}">{T(v["carpeta"])}</p>' for k, v in DATOS["escritorio"].items())
    if n == "ciclo": return ciclo()
    if n == "dialogo": return dialogo()
    if n == "info": return {"camino": camino, "github": en_github, "reparto": reparto, "agente": un_agente, "conversacion": la_conversacion, "oficio": el_oficio, "memoria": la_memoria, "equipo": un_equipo}[arg]()
    if n == "etapas": return etapas()
    if n == "programar": return "".join(f'<p data-consola="{k}">{T(v["programar"])}</p>' for k, v in DATOS["escritorio"].items())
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


def dialogo():
    """Una conversación real, abreviada: cada línea de contenido/<idioma>/dialogo.md empieza por «P:» (la persona) o «IA:»."""
    lineas = (RAIZ / f"contenido/{IDIOMA}/dialogo.md").read_text(encoding="utf-8").strip().splitlines()
    quien = {"P": ("persona", T("Docente")), "IA": ("ia", T("IA"))}
    return '<ol class="dialogo">' + "".join('<li class="{}"><b>{}</b><p>{}</p></li>'.format(*quien[q], e(x)) for q, _, x in (l.partition(": ") for l in lineas)) + "</ol>"


def ciclo():
    """El ciclo de mejora, dibujado como una vuelta: 1 arriba a la izquierda y las demás en el sentido del reloj."""
    f = f'<i class="flecha">{icono("arrow-right")}</i>'
    return ('<ol class="ciclo">' + "".join(f"<li><b>{T(a)}</b><span>{T(d)}</span>{f}</li>" for a, d in [
        ("Probar", "como lo haría el alumnado"), ("Anotar", "qué falla y qué se esperaba"),
        ("Hablar", "con la IA, de un solo cambio"), ("Guardar", "la versión que funciona")])
        + f'</ol><p class="vuelta">{T("Y otra vez desde el principio, hasta que sirva para la clase.")}</p>')


def flujo(partes, clase=""):
    """Infografía de un recorrido: cada parada con su dibujo, unidas por flechas."""
    return f'<ol class="flujo {clase}">'.replace(' ">', '">') + "".join(
        f'<li>{dibujo(d)}<b>{T(a)}</b><span>{T(b)}</span>{f"""<i class="flecha">{icono("arrow-right")}</i>""" if i < len(partes) - 1 else ""}</li>'
        for i, (d, a, b) in enumerate(partes)) + "</ol>"


def tarjetas(partes, clase=""):
    """Las piezas de algo, sin orden: cada una con su icono."""
    return f'<ul class="tarjetas {clase}">' + "".join(f"<li>{icono(i)}<b>{T(a)}</b><span>{T(b)}</span></li>" for i, a, b in partes) + "</ul>"


def la_conversacion():
    return tarjetas([("messages-square", "Contar qué se quiere", "La IA propone cómo hacerlo."), ("lightbulb", "Mirar una prueba", "La IA prepara lo necesario y hace el trabajo una vez."),
                     ("notebook-pen", "Decir qué no sirve", "La IA lo corrige y lo apunta."), ("clock", "Dejarlo solo", "La IA pone el horario y avisa si algo falla.")], "cuatro")


def un_agente():
    return tarjetas([("id-card", "Un oficio", "Qué trabajo hace y para quién."), ("scroll-text", "Unas normas", "Los pasos, cómo comprueba el resultado y qué no puede hacer."),
                     ("folder", "Una carpeta", "Los archivos con los que trabaja y donde deja lo que hace."), ("clock", "Un horario", "Cuándo empieza, sin que nadie se lo pida."),
                     ("bell", "Un aviso", "Qué ha hecho, qué ha fallado y qué hay que decidir.")], "cinco")


def el_oficio():
    return tarjetas([("scroll-text", "Instrucciones", "Lo que ese agente debe hacer siempre. Las lee al abrir su carpeta (AGENTS.md o CLAUDE.md)."),
                     ("puzzle", "«Skill»", "Una forma de hacer algo que sirve en varios proyectos. La utiliza cuando hace falta."),
                     ("notebook-pen", "Memoria", "Lo que ha aprendido trabajando. La escribe él y cambia con el tiempo.")], "tres")


def la_memoria():
    return tarjetas([("id-card", "Perfil", "Cómo quiere las cosas la persona, para no tener que repetirlo."), ("notebook-pen", "Notas", "Soluciones que ya funcionaron y fallos que no hay que repetir."),
                     ("book-open", "Wiki de los proyectos", "Cómo se hizo cada proyecto y por qué, para tomarlo como modelo."), ("messages-square", "Conversaciones", "Qué se habló y qué se corrigió, para buscarlo cuando haga falta.")], "cuatro")


def un_equipo():
    return flujo([("agente-redaccion", "Redacción", "Escribe el artículo con lo que se habló el día anterior."), ("agente-fuentes", "Revisión", "Abre cada fuente y quita lo que no puede confirmar."),
                  ("agente-ilustracion", "Ilustración", "Dibuja lo que explica el artículo."), ("agente-dibujos", "Revisión de dibujos", "Mira cada dibujo y decide si se entiende."),
                  ("agente-traduccion", "Traducción", "Lo pasa a otras cuatro lenguas."), ("publicar", "Publicación", "Un programa sin IA lo publica a las 7:00.")], "equipo")


ETAPAS = [("paso-5", "Pedir un trabajo"), ("agentes-memoria", "Que aprendan"), ("agentes-equipo", "Formar un equipo"), ("agentes-cuidados", "Mantenerlos en marcha")]


def etapas():
    return (f'<nav class="etapas" aria-label="{T("Páginas de este paso")}"><ol>'
            + "".join(f'<li><a href="{u}.html"{" aria-current=page" if u == PAGINA else ""}>{T(t)}</a></li>' for u, t in ETAPAS) + "</ol></nav>")


def camino():
    return flujo([("paso-1", "Se cuenta la idea", "Un prompt para empezar, o palabras propias."), ("ideas", "La IA crea una versión", "Entrega una página lista para abrir."),
                  ("buenas", "Se prueba y se habla", "Se decide con la IA qué cambiar, hasta que quede bien."), ("movil", "Se comparte", "El alumnado la abre con un enlace.")])


def en_github():
    return flujo([("paso-3", "En el ordenador", "La aplicación es una carpeta con archivos."), ("github", "En GitHub", "La IA sube una copia y se guarda cada versión."),
                  ("publicar", "En la web", "GitHub la publica con su propia dirección."), ("movil", "En clase", "El alumnado abre el enlace, sin cuenta.")])


REPARTO = [("Escribir el código", "IA", "IA", "IA", "IA", "IA"), ("Guardar los archivos", "Persona", "La web", "IA", "IA", "IA"),
           ("Buscar fallos", "Persona", "Persona", "IA y persona", "IA y persona", "IA y persona"), ("Publicar", "Persona", "Persona", "IA", "IA", "IA"),
           ("Empezar el trabajo", "Persona", "Persona", "Persona", "Persona", "IA"),
           ("Decidir y dar el visto bueno", "Persona", "Persona", "Persona", "Persona", "Persona")]


def reparto():
    """Quién hace cada cosa en cada paso: se ve que la IA va asumiendo tareas y que decidir no cambia de manos."""
    clase = {"IA": "ia", "Persona": "pe", "La web": "we", "IA y persona": "am"}
    cab = "".join(f'<th scope="col" class="p{n}"><span class="pal">{T("Paso")} </span>{n}</th>' for n in range(1, 6))
    fil = "".join(f'<tr><th scope="row">{T(q)}</th>' + "".join(f'<td class="{clase[v]}"><span>{T(v)}</span></td>' for v in vs) + "</tr>" for q, *vs in REPARTO)
    return f'<table class="reparto"><thead><tr><td></td>{cab}</tr></thead><tbody>{fil}</tbody></table>'


NIVELES = [("Trabajo completamente humano", "No se utiliza IA en ninguna etapa."),
           ("Asistencia técnica por IA", "La IA corrige, traduce o reformula material de la persona, sin aportar ideas."),
           ("Planificación y estructuración asistida por IA", "La IA ayuda a planificar; la persona desarrolla el contenido."),
           ("Asistencia parcial de IA", "La IA hace un borrador y la persona lo reconstruye en gran parte."),
           ("Colaboración avanzada humano-IA (cocreación)", "La persona y la IA desarrollan el resultado en un diálogo continuo."),
           ("Supervisión humana de IA autónoma", "La IA genera el producto final y la persona lo revisa y lo valida.")]


def niveles():
    return '<ol class="niveles" start="0">' + "".join(
        f'<li><i class="escala" style="--n:{n}" aria-hidden="true"></i><a target="_blank" rel="noopener" href="https://jjdeharo.github.io/miae/{IDIOMA}/?nivel={n}"><b>{T("Nivel")} {n}. {T(a)}</b></a><span>{T(d)}</span></li>'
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


def las_ideas():
    return json.loads((RAIZ / f"prompts/{IDIOMA}/ideas.json").read_text(encoding="utf-8"))


def mini(i, alt=""):
    f = f'imagenes/idea-{i["id"]}.webp'
    return f'<img src="../{f}?v={huella(f)}" alt="{e(alt)}" width="900" height="760" loading="lazy">'


def ideas():
    """Galería: cada idea enseña su aplicación y, al abrirse, el prompt con el que se creó."""
    d = las_ideas()
    def una(i):
        fig = bloque(re.match(r"(.*)", f'captura:idea-{i["id"]}.webp|{i["titulo"]}|{i["pie"]}'))
        return (f'<details id="{i["id"]}" style="view-transition-name:idea-{i["id"]}"><summary><span class="mini">{mini(i)}</span><b>{e(i["titulo"])}</b><small>{e(i["materia"])}<br>{e(i["edad"])}</small></summary>'
                f'<div class="idea"><div><p>{e(i["que"])}</p>' + copiable(e(i["prompt"] + " " + d["final"]))
                + f'<p><a class="boton" target="_blank" rel="noopener" href="../aplicaciones/es/{i["id"]}.html">{T("Abrir la aplicación")}</a></p></div>{fig}</div></details>')
    return '<div class="ideas">' + "".join(map(una, d["ideas"])) + "</div>"


MUESTRA = ("ritmo", "balanza", "grupos", "color", "calentamiento")


def muestra():
    """La portada enseña lo que se consigue: el principio de un prompt y la aplicación que salió de él."""
    todas = {i["id"]: i for i in las_ideas()["ideas"]}
    op = [todas[k] for k in MUESTRA]
    frase = lambda i: re.match(r".+?[.!?](?= |$)", i["prompt"]).group(0)
    minis = "".join(f'<button type="button" aria-pressed="{"true" if n == 0 else "false"}" aria-label="{e(i["titulo"])}" title="{e(i["titulo"])}" data-prompt="{e(frase(i))}" data-app="../aplicaciones/es/{i["id"]}.html">{mini(i)}</button>' for n, i in enumerate(op))
    grande = mini(op[0], op[0]["titulo"]).replace(' loading="lazy"', "")
    return (f'<div class="muestra"><p class="globo">{e(frase(op[0]))}</p><a class="obra" target="_blank" rel="noopener" href="../aplicaciones/es/{op[0]["id"]}.html">{grande}'
            f'<span>{T("Abrir la aplicación")}</span></a><div class="minis" role="group" aria-label="{T("Ver otra aplicación")}">{minis}</div></div>')


def grupo():
    """La comunidad, al pie de todas las páginas: con dudas o con una aplicación hecha, se sigue allí."""
    f = "recursos/vibe-coding-educativo.webp"
    return (f'<section class="grupo"><div class="ancho"><img src="../{f}?v={huella(f)}" alt="" width="240" height="240" loading="lazy"><div><h2>{T("El grupo de Telegram")}</h2>'
            f'<p>{T("Vibe Coding Educativo reúne a docentes que crean aplicaciones con IA. En su grupo de Telegram se resuelven dudas, se enseñan aplicaciones y se comentan las novedades. Está abierto a cualquier docente, también sin experiencia.")}</p>'
            f'<p class="botones"><a class="boton telegram" target="_blank" rel="noopener" href="{GRUPO}">{icono("send")}{T("Entrar en el grupo")}</a>'
            f'<a class="boton claro" target="_blank" rel="noopener" href="https://vibe-coding-educativo.github.io/">{T("Ver la web de la comunidad")}</a></p></div></div></section>')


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
            if abierto: sal.append("</ol>"); abierto = False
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


def version():
    """Versión y fecha: las de la última novedad o, si aún no hay ninguna, las de partida."""
    d = json.loads((RAIZ / "datos/novedades.json").read_text(encoding="utf-8"))
    u = (d["novedades"] or [d])[0]
    return u["version"], fecha(u["fecha"]), d["novedades"]


def fecha(iso):
    a, m, d = iso.split("-")
    return f"{int(d)}/{int(m)}/{a}"


def sello():
    """La versión, en la cabecera de todas las páginas; con novedades, lleva a ellas."""
    v, f, hay = version()
    t = f'{T("Versión {v}").replace("{v}", v)}<span> · {f}</span>'
    return f'<a class="version" href="novedades.html" title="{T("Novedades")}">{t}</a>' if hay else f'<span class="version">{t}</span>'


def novedades():
    """La página aparece con el primer cambio; antes no hay nada que contar."""
    tit, ent = T("Novedades"), T("Qué ha cambiado en la guía, de lo más reciente a lo más antiguo.")
    hay, f = version()[2], RAIZ / IDIOMA / "novedades.html"
    if not hay: f.unlink(missing_ok=True); return
    def titulo(u):
        if u == "index.html": return NOMBRE
        if u in ("ayuda.html",): return T("Ayuda")
        return re.search(r"^titulo: (.+)$", (RAIZ / f"contenido/{IDIOMA}/{u[:-5]}.md").read_text(encoding="utf-8"), re.M).group(1)
    lista = "".join(f'<section><h2>{T("Versión {v}").replace("{v}", n["version"])} <small>{fecha(n["fecha"])}</small></h2><ul>'
                    + "".join(f'<li>{e(c[IDIOMA])} <a href="{c["pagina"]}">{e(titulo(c["pagina"]))}</a></li>' for c in n["cambios"]) + "</ul></section>" for n in hay)
    marco("novedades.html", tit, f'<div class="franja"><div class="ancho"><div><h1>{tit}</h1><p class="entrada">{ent}</p></div>{dibujo("buenas")}</div></div><article class="ancho novedades">{lista}</article>')


MENU = [("ideas", "lightbulb", "Ideas"), ("sistemas", "layout-grid", "Sistemas"), ("evaluar", "clipboard-check", "Evaluar"),
        ("publicar", "globe", "Publicar"), ("buenas-practicas", "thumbs-up", "Buenas prácticas"), ("si-algo-falla", "wrench", "Si algo falla")]


def marco(archivo, titulo, contenido, paso=0):
    # El archivo de evaluación se descarga: abierto como texto en el navegador, no se sabe cómo adjuntarlo
    contenido = re.sub(r'<a (?:target="_blank" rel="noopener" )?(href="[^"]*evaluacion-vibe-responsable\.md")', r'<a download \1', contenido)
    aqui = lambda u: " aria-current=page" if u == archivo or (u, archivo) == ("publicar.html", "github.html") or (u == "paso-5.html" and archivo.startswith("agentes-")) else ""
    pasos = "".join(f'<li><a class="p{n}" href="{u}"{aqui(u)}><span class="oculto">{T("Paso")} </span>{n}</a></li>' for n, *_, u in PASOS)
    secciones = "".join(f'<li><a href="{u}.html"{aqui(u + ".html")}>{icono(i)}{T(n)}</a></li>' for u, i, n in MENU)
    enl = f'<ul class="n-pasos"><li aria-hidden="true">{T("Paso")}</li>{pasos}</ul><ul class="n-mas">{secciones}</ul>'
    ay = "".join(f'<details data-ficha="{k}"><summary>{e(t)}</summary><div>{c}</div></details>' for k, t, c in fichas())
    f = "" if archivo == "index.html" else archivo
    alternos = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{WEB}{k}/{f}">' for k in LISTOS)
    idiomas = (f'<details class="idiomas"><summary aria-label="{T("Idioma")}: {IDIOMAS[IDIOMA]}">{icono("languages")}<span>{IDIOMA}</span></summary><div>'
               + "".join(f'<a href="../{k}/{f}" lang="{k}" hreflang="{k}"{" aria-current=true" if k == IDIOMA else ""}>{IDIOMAS[k]}</a>' for k in LISTOS) + "</div></details>") if len(LISTOS) > 1 else ""
    pag = f"""<!DOCTYPE html>
<html lang="{IDIOMA}" data-paso="{paso}" data-pagina="{archivo[:-5]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}{"" if archivo == "index.html" else " | " + NOMBRE}</title>
<meta name="description" content="{e(T(LEMA))}.">
<meta name="author" content="Juan José de Haro">
{alternos}
<link rel="canonical" href="https://vibe-coding-educativo.github.io/vibe-en-marcha/{IDIOMA}/{"" if archivo == "index.html" else archivo}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(T(LEMA))}.">
<meta property="og:url" content="https://vibe-coding-educativo.github.io/vibe-en-marcha/{IDIOMA}/{"" if archivo == "index.html" else archivo}">
<meta property="og:site_name" content="{NOMBRE}">
<meta property="og:image" content="{WEB}recursos/redes/{IDIOMA}.jpg?v={huella(f"recursos/redes/{IDIOMA}.jpg")}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NOMBRE}. {e(T("Crear una aplicación educativa hablando con la IA"))}">
<meta name="twitter:card" content="summary_large_image">
<link rel="license" href="https://creativecommons.org/licenses/by-sa/4.0/deed.{IDIOMA}">
<link rel="icon" href="../recursos/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="../recursos/estilos.css?v={huella("recursos/estilos.css")}">
<script src="../recursos/guia.js?v={huella("recursos/guia.js")}"></script>
</head>
<body data-copiado="{T("Copiado")}">
<a class="saltar" href="#contenido">{T("Saltar al contenido")}</a>
<header><div class="ancho">
<div class="marca"><a class="sitio" href="./"><img src="../recursos/logo.svg" alt="" width="30" height="30"><span>{NOMBRE}</span></a>{sello()}</div>
<div class="utiles"><a class="al-grupo" target="_blank" rel="noopener" href="{GRUPO}" title="{T("El grupo de Telegram")}">{icono("send")}<span>{T("Grupo")}</span></a>{idiomas}<a class="abre-ayuda" href="ayuda.html" title="{T("Ayuda")}">{icono("circle-help")}<span>{T("Ayuda")}</span></a>
<button type="button" class="tema" aria-label="{T("Cambiar entre tema claro y oscuro")}" title="{T("Cambiar entre tema claro y oscuro")}">{icono("moon")}{icono("sun")}</button></div>
</div><nav aria-label="{T("Secciones")}"><div class="ancho">{enl}</div></nav></header>
<main id="contenido">
{contenido}
{grupo()}
</main>
<footer><div class="ancho"><p>© 2026 <a href="https://jjdeharo.github.io/">Juan José de Haro</a>. {T("Contenidos bajo")} <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.{IDIOMA}">CC BY-SA 4.0</a>. {T("Creado con ayuda de IA.")} <a target="_blank" rel="noopener" href="{GRUPO}">{T("El grupo de Telegram")}</a></p>{sello()}</div></footer>
<dialog id="ayuda" aria-labelledby="ayuda-t"><div class="cab"><h2 id="ayuda-t">{T("Ayuda")}</h2><button type="button" class="cerrar" aria-label="{T("Cerrar la ayuda")}">{icono("x")}</button></div><div class="fichas">{ay}</div></dialog>
<dialog id="visor" aria-label="{T("Imagen ampliada")}"><button type="button" class="cerrar" aria-label="{T("Cerrar la imagen")}">{icono("x")}</button><img alt=""></dialog>
</body>
</html>
"""
    (RAIZ / IDIOMA).mkdir(exist_ok=True)
    (RAIZ / IDIOMA / archivo).write_text(pag, encoding="utf-8")


SECCIONES = [("ideas", "Ideas", "Doce aplicaciones con su prompt, para probarlas y adaptarlas."), ("sistemas", "Sistemas", "Los programas más usados, comparados."),
             ("evaluar", "Evaluar", "Si la aplicación es adecuada para el aula y cuánto ha hecho la IA."), ("publicar", "Publicar", "Dónde ponerla para que se abra con un enlace."),
             ("buenas-practicas", "Buenas prácticas", "Cómo conversar con la IA y otras costumbres útiles."), ("si-algo-falla", "Si algo falla", "Qué decirle a la IA en cada caso.")]
DIBUJOS = {"buenas-practicas": "buenas", "si-algo-falla": "fallos"}


def portada():
    p = "".join(f'<li class="p{n}"><a href="{u}"><span class="dice"><span class="num">{T("Paso")} {n}</span><b>{T("«")}{e(T(t))}{T("»")}</b></span><span class="parada">{dibujo(f"parada-{n}")}</span><span class="cuenta"><span class="desc">{e(T(d))}</span>'
                f'<span class="ir">{T(r)}{icono("arrow-right")}</span></span></a></li>' for n, t, d, r, u in PASOS)
    s = "".join(f'<li><a href="{a}.html">{dibujo(DIBUJOS.get(a, a))}<span><b>{T(t)}</b>{T(d)}</span></a></li>' for a, t, d in SECCIONES)
    marco("index.html", NOMBRE, f"""<section class="portada"><div class="ancho"><div>
<h1>{T("Crear una aplicación educativa hablando con la IA")}</h1>
<p class="entrada">{T("Para docentes que quieren hacer sus propias actividades interactivas sin saber programar. Se cuenta la idea, se prueba y se habla hasta que sirva.")}</p>
<p class="botones"><a class="boton" href="paso-1.html">{T("Crear la primera")}{icono("arrow-right")}</a><a class="boton claro" href="ideas.html">{T("Ver las doce ideas")}</a></p></div>
{muestra()}</div></section>
<section class="eleccion"><div class="ancho"><h2>{T("Elegir por dónde empezar")}</h2>
<p class="entrada">{T("La primera vez, por el paso 1. Con alguna aplicación ya hecha, basta con elegir la frase que mejor describa la situación de cada persona.")}</p>
<p class="atajos">{T("Con una aplicación ya hecha:")} <a href="ideas.html#adaptar">{T("Adaptarla")}</a> <a href="publicar.html#enlace">{T("Compartirla")}</a> <a href="si-algo-falla.html">{T("Arreglar un fallo")}</a></p>
</div><i class="astro" aria-hidden="true"></i><ol class="camino">{p}</ol></section>
<section class="ancho momentos"><h2>{T("Para cada momento")}</h2><ul class="secciones">{s}</ul></section>""")


def pagina(a):
    global PAGINA
    PAGINA = a
    cab, _, md = (RAIZ / f"contenido/{IDIOMA}/{a}.md").read_text(encoding="utf-8").partition("\n\n")
    d = dict(l.split(": ", 1) for l in cab.splitlines())
    n = int(d["paso"])
    num = f'<p class="num">{T("Paso")} {n}</p>' if n else ""
    marco(a + ".html", d["titulo"], f'<div class="franja"><div class="ancho"><div>{num}<h1>{e(d["titulo"])}</h1><p class="entrada">{pandoc(d["entrada"])[3:-4]}</p></div>{dibujo(DIBUJOS.get(a, a))}</div></div>'
          f'<article class="ancho">{cuerpo(md)}</article>', n)


PAGINAS = ("paso-1", "paso-2", "paso-3", "paso-4", "paso-5", "agentes-memoria", "agentes-equipo", "agentes-cuidados", "publicar", "github", "ideas", "sistemas", "evaluar", "buenas-practicas", "si-algo-falla")
LISTOS = [k for k in IDIOMAS if k == "es" or (RAIZ / f"textos/{k}.json").exists()]


def main():
    global IDIOMA, TEXTOS
    for IDIOMA in LISTOS:
        TEXTOS = {} if IDIOMA == "es" else json.loads((RAIZ / f"textos/{IDIOMA}.json").read_text(encoding="utf-8"))
        portada()
        for a in PAGINAS: pagina(a)
        marco("ayuda.html", T("Ayuda"), f'<div class="franja"><div class="ancho"><div><h1>{T("Ayuda")}</h1></div>{dibujo("ayuda")}</div></div><article class="ancho">'
              + "".join(f'<section id="{k}"><h2>{e(t)}</h2>{c}</section>' for k, t, c in fichas()) + "</article>")
        novedades()
    (RAIZ / "textos").mkdir(exist_ok=True)
    (RAIZ / "textos/fuente.json").write_text(json.dumps(list(USADOS), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (RAIZ / "index.html").write_text(f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>{NOMBRE}</title><meta name="description" content="{LEMA}."><meta property="og:type" content="website"><meta property="og:title" content="{NOMBRE}"><meta property="og:description" content="{LEMA}."><meta property="og:url" content="{WEB}"><meta property="og:image" content="{WEB}recursos/redes/es.jpg?v={huella("recursos/redes/es.jpg")}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><script>var l={json.dumps(LISTOS)},n=(navigator.languages||[navigator.language]).map(function(x){{return x.slice(0,2)}}).find(function(x){{return l.includes(x)}});location.replace((n||"en")+"/")</script><noscript><meta http-equiv="refresh" content="0; url=es/"></noscript><a href="es/">{NOMBRE}</a></html>\n', encoding="utf-8")
    if FALTAN: raise SystemExit("Textos sin traducir: " + json.dumps(FALTAN, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
