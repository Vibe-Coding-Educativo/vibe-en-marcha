#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Genera la web de la guía a partir de contenido/, prompts/ y datos/.

Uso: python3 construir.py   (necesita pandoc)

Marcas propias del Markdown:
  ::: paso … :::             una acción numerada, con su título en ###
  ::: plegado Título … :::   un apartado plegado
  [texto](ayuda:clave)       enlace a una ficha del Glosario; se abre sin salir de la página
  {{prompt:x}}               el prompt prompts/<idioma>/x.txt, con su botón de copiar
  {{formulario:x}}           igual, con los campos de tema y edad que lo completan
  {{captura:archivo|alt|pie}}  una imagen de imagenes/, que se amplía
  {{info:x}}                 una infografía con texto: camino, github, reparto, conversacion, agente, oficio, memoria o equipo
  {{formas}}                 el camino con las cinco formas de crear
  {{esquema:x}}              un esquema de datos/esquemas.json: un recorrido (flujo) o las piezas de algo (tarjetas)
  {{chatbots}} {{selectores}} {{terminal}} {{instalar}} {{arrancar}} {{volver}} {{aviso}}
                             salen de datos/consolas.json
"""
import functools
import hashlib, html, json, re, subprocess, unicodedata
from pathlib import Path

RAIZ = Path(__file__).parent
IDIOMA = "es"
PAGINA = ""
IDIOMAS = {"es": "Español", "ca": "Català", "gl": "Galego", "eu": "Euskara", "en": "English"}
USADOS = {}
NOMBRE = "Vibe coding en marcha"
LEMA = "Crear recursos educativos con inteligencia artificial, desde el primer día"
DATOS = json.loads((RAIZ / "datos/consolas.json").read_text(encoding="utf-8"))
PASOS = [
    (1, "En el chat", "Nunca he creado un recurso con IA", "Sin instalar nada. Para una sola página es suficiente.", "Ver cómo", "paso-1.html"),
    (2, "En una web", "Quiero varias pantallas sin instalar nada", "Con Google AI Studio u otra parecida.", "Ver cómo", "paso-2.html"),
    (3, "En el ordenador", "Quiero tener los archivos en mi ordenador", "Con un programa de ventanas y botones, sin terminal.", "Ver cómo", "paso-3.html"),
    (4, "En la terminal", "Me gusta trabajar con la terminal", "Además, puede ponerse en marcha sola, hacer un trabajo y cerrarse.", "Ver cómo", "paso-4.html"),
    (5, "Con agentes", "Quiero que la IA haga sola un trabajo", "Una IA con un encargo fijo: decide los pasos, lo hace y lo comprueba.", "Ver cómo", "paso-5.html"),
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
    h = re.sub(r"<table>.*?</table>", lambda m: rotular(m[0]), h, flags=re.S)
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
    if n == "formas": return formas()
    if n == "info": return {"camino": camino, "github": en_github, "reparto": reparto, "agente": un_agente, "conversacion": la_conversacion, "oficio": el_oficio, "memoria": la_memoria, "equipo": un_equipo}[arg]()
    if n == "esquema": return esquema(arg)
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


def esquema(clave):
    """Un esquema escrito como datos, para añadirlo sin tocar este programa (ADR 5): {"forma": "flujo" o "tarjetas",
    "partes": [[dibujo o icono, título, texto]]}. Los textos son claves de textos/<idioma>.json."""
    d = json.loads((RAIZ / "datos/esquemas.json").read_text(encoding="utf-8")).get(clave)
    if not d: raise SystemExit(f"No existe el esquema {clave}")
    formas = {"flujo": (flujo, "dibujos", {3: "tres", 4: "", 6: "equipo"}), "tarjetas": (tarjetas, "iconos", {3: "tres", 4: "cuatro", 5: "cinco"})}
    if d.get("forma") not in formas: raise SystemExit(f"Esquema {clave}: la forma es flujo o tarjetas")
    hacer, carpeta, clases = formas[d["forma"]]
    if len(d["partes"]) not in clases: raise SystemExit(f"Esquema {clave}: tiene que tener {', '.join(map(str, clases))} partes")
    for i, a, b in d["partes"]:
        if not re.fullmatch(r"[\w-]+", i) or not (RAIZ / f"recursos/{carpeta}/{i}.svg").exists(): raise SystemExit(f"Esquema {clave}: no existe {i} en recursos/{carpeta}")
        if len(a.split()) > 6 or len(b.split()) > 20: raise SystemExit(f"Esquema {clave}: «{a}» es demasiado largo (6 palabras el título y 20 el texto)")
        if "<" in a + b: raise SystemExit(f"Esquema {clave}: solo texto")
    return hacer([tuple(p) for p in d["partes"]], clases[len(d["partes"])])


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


def camino():
    return flujo([("paso-1", "Se cuenta la idea", "Un prompt para empezar, o palabras propias."), ("ideas", "La IA crea una versión", "Entrega una página lista para abrir."),
                  ("buenas", "Se prueba y se habla", "Se decide con la IA qué cambiar, hasta que quede bien."), ("movil", "Se comparte", "El alumnado la abre con un enlace.")])


def en_github():
    return flujo([("paso-3", "En el ordenador", "La aplicación es una carpeta con archivos."), ("github", "En GitHub", "La IA sube una copia y se guarda cada versión."),
                  ("publicar", "En la web", "GitHub la publica con su propia dirección."), ("movil", "En clase", "El alumnado abre el enlace, sin cuenta.")])


REPARTO = [("Escribir el código", "IA", "IA", "IA", "IA", "IA"), ("Guardar los archivos", "Persona", "La web", "IA", "IA", "IA"),
           ("Buscar fallos", "Persona", "Persona", "IA y persona", "IA y persona", "IA y persona"), ("Publicar", "Persona", "Persona", "IA", "IA", "IA"),
           ("Empezar el trabajo", "Persona", "Persona", "Persona", "Persona u otro programa", "IA"),
           ("Decidir y dar el visto bueno", "Persona", "Persona", "Persona", "Persona", "Persona")]


def reparto():
    """Quién hace cada cosa según dónde se crea: se ve que la IA va asumiendo tareas y que decidir no cambia de manos."""
    clase = {"IA": "ia", "Persona": "pe", "La web": "we", "Persona u otro programa": "we", "IA y persona": "am"}
    cab = "".join(f'<th scope="col" class="p{n}"><span>{n}</span> {T(c)}</th>' for n, c in enumerate(("Chat", "Web", "Ordenador", "Terminal", "Agentes"), 1))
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


TIPOS = [("chat", "Chatbots", "Para una página o una actividad sencilla.", "chat-resultado", "ChatGPT: la respuesta incluye la actividad y el botón para descargarla."),
         ("web", "Webs para crear aplicaciones", "Para varias pantallas, sin instalar nada.", "web-resultado", "Google AI Studio: la aplicación se ve en el navegador mientras se crea."),
         ("escritorio", "Aplicaciones de escritorio", "Tienen ventanas y botones, y trabajan con los archivos del ordenador.", "sistema-escritorio", "OpenCode: ha leído la aplicación que hay en la carpeta y propone dos cambios."),
         ("consola", "Consolas", "Se utilizan escribiendo en la terminal, y también trabajan con los archivos del ordenador.", "consola-trabajando", "Antigravity CLI: se escribe el encargo y la IA muestra lo que va haciendo."),
         ("editor", "Editores de código", "Muestran el código mientras la IA lo cambia. Trabajan con los archivos del ordenador.", "sistema-editor", "Visual Studio Code: los archivos a la izquierda, el código en el centro y la conversación con la IA a la derecha.")]
GUIAS = {"escritorio": "paso-3", "consola": "paso-4"}       # dónde se explica cómo se instalan y se utilizan


def sistemas():
    """Una tabla por tipo, con una captura de ejemplo. Un dato igual en todas las filas lo dice la frase del tipo y no ocupa columna."""
    d = json.loads((RAIZ / "datos/sistemas.json").read_text(encoding="utf-8"))
    a, m, dia = d["comprobado"].split("-")
    sal = []
    for k, tit, para, img, pie in TIPOS:
        de = [s for s in d["sistemas"] if s["tipo"] == k]
        cols = [(c, r) for c, r in (("gratis", "Gratis"), ("edad", "Edad mínima"), ("exporta", "Sacar los archivos"), ("datos", "Datos")) if c != "exporta" or len({s[c] for s in de}) > 1]
        filas = "".join(f'<tr id="sis-{s["id"]}"><td data-t=""><a target="_blank" rel="noopener" href="{s["url"]}"><b>{e(T(s["nombre"]) if "(" in s["nombre"] else s["nombre"])}</b></a><small>{e(s["empresa"])}</small></td>'
                        + "".join(f'<td data-t="{T(r)}">{e(T(s[c] or "No consta"))}</td>' for c, r in cols) + "</tr>" for s in de)
        guia = f' <a href="{GUIAS[k]}.html">{T("Cómo se instalan y se utilizan")}</a>.' if k in GUIAS else ""
        antes = '<span id="aplicaciones-de-escritorio-y-consolas"></span>' if k == "escritorio" else ""     # la dirección de cuando iban juntas
        sal.append(f'{antes}<h2>{T(tit)}</h2><p>{T(para)}{guia}</p>{bloque(re.match(r"(.*)", f"captura:{img}.webp|{T(pie)}|{T(pie)}"))}<table class="sistemas"><caption>{T("Comprobado el")} {int(dia)}/{int(m)}/{a}.</caption><thead><tr><th>{T("Sistema")}</th>'
                   + "".join(f"<th>{T(r)}</th>" for _, r in cols) + f"</tr></thead><tbody>{filas}</tbody></table>")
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


def grupo(breve=False):
    """La comunidad, al pie de todas las páginas: con dudas o con una aplicación hecha, se sigue allí. En la portada, en una línea."""
    f = "recursos/vibe-coding-educativo.webp"
    if breve:
        return (f'<section class="grupo breve"><div class="ancho"><img src="../{f}?v={huella(f)}" alt="" width="240" height="240" loading="lazy"><p>{T("¿Alguna duda? En el grupo de Telegram Vibe Coding Educativo se puede preguntar y compartir recursos.")}</p>'
                f'<a class="boton telegram" target="_blank" rel="noopener" href="{GRUPO}">{icono("send")}{T("Entrar en el grupo")}</a></div></section>')
    return (f'<section class="grupo"><div class="ancho"><img src="../{f}?v={huella(f)}" alt="" width="240" height="240" loading="lazy"><div><h2>{T("Dudas y consultas")}</h2>'
            f'<p>{T("El grupo de Telegram Vibe Coding Educativo está abierto a cualquier docente, también sin experiencia. Es un buen lugar para preguntar dudas sobre esta guía o sobre un recurso, enseñar lo que se ha creado y comentar las novedades.")}</p>'
            f'<p class="botones"><a class="boton telegram" target="_blank" rel="noopener" href="{GRUPO}">{icono("send")}{T("Entrar en el grupo")}</a>'
            f'<a class="boton claro" target="_blank" rel="noopener" href="https://vibe-coding-educativo.github.io/">{T("Ver la web de la comunidad")}</a></p></div></div></section>')


def ejemplo_iteracion():
    return cuerpo((RAIZ / f"contenido/{IDIOMA}/ejemplo-iteracion.md").read_text(encoding="utf-8"))


def rotular(tabla):
    """En el móvil no se ve la cabecera: cada celda, desde la tercera, lleva el rótulo de su columna."""
    cab = [re.sub(r"<.*?>", "", x).strip() for x in re.findall(r"<th\b.*?>(.*?)</th>", tabla, re.S)]
    def fila(m):
        n = iter(range(len(cab)))
        return re.sub(r"<td\b", lambda _: f'<td data-t="{cab[i]}"' if (i := next(n)) > 1 else "<td", m[0])
    return re.sub(r"<tr\b.*?</tr>", fila, tabla, flags=re.S)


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


DE_QUE = {"ayuda": "Las palabras técnicas que aparecen en la guía, en pocas líneas.", "novedades": "Qué ha cambiado en la guía, de lo más reciente a lo más antiguo."}
def seccion(sec):
    """La página de cada sección: de qué trata y qué hay en cada una de sus páginas, con la entrada que ya llevan."""
    a, tit, trata = "seccion-" + sec["id"], T(sec["nombre"]), T(sec["trata"])
    def entrada(p):
        if p in DE_QUE: return e(T(DE_QUE[p]))
        return pandoc(re.search(r"^entrada: (.+)$", (RAIZ / f"contenido/{IDIOMA}/{p}.md").read_text(encoding="utf-8"), re.M)[1])[3:-4]
    fichas_ = "".join(f'<li>{dibujo(DIBUJOS.get(p, p))}<div><h2>{en_indice(p)}</h2><p>{entrada(p)}</p>' + ("<ul>" + "".join(f"<li>{en_indice(h)}</li>" for h in hs) + "</ul>" if hs else "") + "</div></li>" for p, hs in map(hijas, sec["paginas"]))
    marco(a + ".html", tit, f'{franja(a, tit, e(trata), dib=sec["dibujo"])}<ul class="contenidos">{fichas_}</ul>')
    INDICE.append({"p": a + ".html", "a": "", "n": tit, "t": trata, "g": tit, "s": tit})


def novedades():
    """La página aparece con el primer cambio; antes no hay nada que contar."""
    tit, ent = T("Novedades"), T("Qué ha cambiado en la guía, de lo más reciente a lo más antiguo. Las actualizaciones automáticas las escribe y las publica la IA, sin que antes las revise una persona.")
    hay, f = version()[2], RAIZ / IDIOMA / "novedades.html"
    if not hay: f.unlink(missing_ok=True); return
    def titulo(u):
        if u == "index.html": return NOMBRE
        if u.startswith("seccion-"): return nombre(u[:-5])
        if u == "ayuda.html": return T("Glosario")
        if u[:-5] in MUDADOS and u[:-5] not in PAGINAS: u = next(iter(MUDADOS[u[:-5]])) + ".html"      # una página que se juntó con otra o se retiró
        return re.search(r"^titulo: (.+)$", (RAIZ / f"contenido/{IDIOMA}/{u[:-5]}.md").read_text(encoding="utf-8"), re.M).group(1)
    lista = "".join(f'<section><h2>{T("Versión {v}").replace("{v}", n["version"])} <small>{fecha(n["fecha"])}{" · " + T("Actualización automática de la IA") if n.get("ia") else ""}</small></h2><ul>'
                    + "".join(f'<li>{e(c[IDIOMA])} <a href="{c["pagina"]}">{e(titulo(c["pagina"]))}</a></li>' for c in n["cambios"]) + "</ul></section>" for n in hay)
    marco("novedades.html", tit, f'{franja("novedades", tit, ent)}<article class="novedades">{lista}</article>')


SUGERENCIAS = ("la página sale en blanco", "enviar la aplicación a mis alumnos", "qué puedo usar gratis", "volver atrás", "datos del alumnado")


INDICE_GUIA = json.loads((RAIZ / "datos/indice.json").read_text(encoding="utf-8"))
MUDADOS = json.loads((RAIZ / "datos/mudados.json").read_text(encoding="utf-8"))
CORTOS = {u[:-5]: s for _, s, *_, u in PASOS} | {"agentes-memoria": "Que aprendan", "agentes-equipo": "Formar un equipo", "agentes-cuidados": "Mantenerlos en marcha", "novedades": "Novedades", "ayuda": "Glosario"}


def hijas(p):
    """Una página del índice y las que cuelgan de ella."""
    return (p, []) if isinstance(p, str) else p


def donde(a):
    """La sección de una página y, si cuelga de otra, esa otra."""
    for sec in INDICE_GUIA:
        if a == "seccion-" + sec["id"]: return sec, None
        for p, hs in map(hijas, sec["paginas"]):
            if a == p: return sec, None
            if a in hs: return sec, p
    raise SystemExit(f"{a} no está en datos/indice.json")


def nombre(a):
    """Cómo se llama una página en el índice: los pasos, por la forma de crear; las demás, por su título."""
    if a.startswith("seccion-"): return T(donde(a)[0]["nombre"])
    if a in CORTOS: return T(CORTOS[a])
    return re.search(r"^titulo: (.+)$", (RAIZ / f"contenido/{IDIOMA}/{a}.md").read_text(encoding="utf-8"), re.M).group(1)


def en_indice(a, actual=""):
    n = re.fullmatch(r"paso-(\d)", a)
    clase = f' class="p{n[1]}"' if n else ""
    return (f'<a href="{a}.html"{" aria-current=page" if a == actual else ""}{clase}>'
            + (f'<i aria-hidden="true">{n[1]}</i>' if n else "") + f"<span>{e(nombre(a))}</span></a>")


def paginas_de(sec, actual=""):
    return "<ul>" + "".join(f"<li>{en_indice(p, actual)}" + ("<ul>" + "".join(f"<li>{en_indice(h, actual)}</li>" for h in hs) + "</ul>" if hs else "") + "</li>"
                            for p, hs in map(hijas, sec["paginas"])) + "</ul>"


def indice_lateral(actual):
    """El índice, a la izquierda en todas las páginas menos la portada: su sección, abierta, y la página, marcada (ADR 12)."""
    aqui = donde(actual)[0]
    secciones = "".join(f'<section><a class="a-seccion" href="seccion-{s["id"]}.html"{" aria-current=page" if actual == "seccion-" + s["id"] else ""}>{icono(s["icono"])}<span>{T(s["nombre"])}</span></a><details name="indice"{" open" if s is aqui else ""}><summary><span class="oculto">{T("Mostrar las páginas de esta sección:")} {T(s["nombre"])}</span></summary>{paginas_de(s, actual)}</details></section>' for s in INDICE_GUIA)
    return (f'<nav class="indice" aria-label="{T("Índice de la guía")}"><details class="plegable" open><summary>{icono("layout-grid")}<span>{T("Índice de la guía")}</span></summary><div>{secciones}</div></details>'
            '<script>if(!matchMedia("(min-width: 62rem)").matches)document.currentScript.previousElementSibling.open=false</script></nav>')


def laminas():
    """El índice de la portada: cada sección, con su dibujo y sus páginas principales; las que cuelgan de otra están en el índice."""
    return (f'<nav class="laminas" aria-label="{T("Índice de la guía")}">'
            + "".join(f'<section class="lamina">{dibujo(s["dibujo"])}<div><h2><a href="seccion-{s["id"]}.html">{T(s["nombre"])}</a></h2><ul>' + "".join(f"<li>{en_indice(p)}</li>" for p, _ in map(hijas, s["paginas"])) + "</ul></div></section>" for s in INDICE_GUIA) + "</nav>")


def autonomia(n):
    """Cuánto hace la IA por su cuenta en cada forma de crear: es lo que indica su número (ADR 12)."""
    return (f'<p class="autonomia"><a href="por-donde-empezar.html#quien-hace-cada-cosa">{T("Autonomía de la IA:")} <b>{n} {T("de 5")}</b></a><span aria-hidden="true">' + "".join(f'<i{" class=si" if k <= n else ""}></i>' for k in range(1, 6)) + "</span></p>") if n else ""


def compartir(a):
    """Copiar el enlace, con un solo clic, y enviarlo donde el dispositivo sabe hacerlo. La dirección no lleva idioma (ADR 13)."""
    return (f'<p class="compartir" data-enlace="{WEB}{a}.html"><button type="button" class="copia-enlace">{icono("link")}<span>{T("Copiar enlace")}</span></button>'
            f'<button type="button" class="envia" hidden>{icono("share-2")}<span>{T("Enviar")}</span></button></p>')


def sin_idioma(f):
    """La dirección que se comparte: abre la página en el idioma de cada persona y conserva el apartado (ADR 13)."""
    h = f.read_text(encoding="utf-8"); t = re.search(r"<title>(.*?)</title>", h)[1]; og = re.search(r'<meta property="og:title" content="(.*?)">', h)
    (RAIZ / f.name).write_text(f'<!DOCTYPE html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{t}</title><link rel="canonical" href="{WEB}es/{f.name}">'
        f'<meta name="description" content="{LEMA}."><meta property="og:type" content="website"><meta property="og:title" content="{og[1] if og else NOMBRE}"><meta property="og:description" content="{LEMA}."><meta property="og:url" content="{WEB}{f.name}"><meta property="og:site_name" content="{NOMBRE}">'
        f'<meta property="og:image" content="{WEB}recursos/redes/es.jpg?v={huella("recursos/redes/es.jpg")}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
        f'<script>{ELIGE};location.replace((n||"en")+"/{f.name}"+location.hash)</script><noscript><meta http-equiv="refresh" content="0; url=es/{f.name}"></noscript></head><body><a href="es/{f.name}">{t}</a></body></html>\n', encoding="utf-8")


def franja(a, titulo, entrada="", paso=0, dib=None):
    """La cabeza de la página: en qué sección está, cómo se llama y de qué trata."""
    sec, madre = donde(a)
    if a.startswith("seccion-"): migas, madre = T("Sección"), None
    else: migas = f'<a href="seccion-{sec["id"]}.html">{T(sec["nombre"])}</a>' + (f' <span aria-hidden="true">›</span> <a href="{madre}.html">{e(nombre(madre))}</a>' if madre else f' <span aria-hidden="true">›</span> {e(nombre(a))}' if paso else "")
    return (f'<div class="franja"><div><p class="migas">{migas}</p><h1>{e(titulo)}</h1>' + (f'<p class="entrada">{entrada}</p>' if entrada else "") + (autonomia(paso) if a.startswith("paso-") else "") + compartir(a) + f"</div>{dibujo(dib or DIBUJOS.get(a, a))}</div>")


def apartados(h):
    """Los apartados de la página, para saber qué hay y saltar a cada uno."""
    hay = [(i, t) for i, t in re.findall(r'<h2 id="?([\w-]+)"?>(.*?)</h2>', h, re.S)]
    return f'<nav class="aqui" aria-label="{T("En esta página")}"><b>{T("En esta página")}</b><ul>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in hay) + "</ul></nav>" if len(hay) > 1 else ""


def vecinas(a):
    """En el móvil, al acabar, las demás páginas de la sección: el índice queda lejos, arriba."""
    if a.startswith("seccion-"): return ""
    sec = donde(a)[0]
    todas = [x for p, hs in map(hijas, sec["paginas"]) for x in (p, *hs) if x != a]
    return f'<nav class="vecinas" aria-label="{T(sec["nombre"])}"><b><a href="seccion-{sec["id"]}.html">{T(sec["nombre"])}</a></b><ul>' + "".join(f"<li>{en_indice(x)}</li>" for x in todas) + "</ul></nav>"


def desvio(a):
    """Los apartados que han cambiado de página siguen abriéndose con su dirección antigua (ADR 12)."""
    m = {i: p for p, ids in MUDADOS.get(a, {}).items() for i in ids}
    return f"<script>(function(){{var m={json.dumps(m)},h=location.hash.slice(1).split('~')[0];if(m[h])location.replace(m[h]+'.html'+location.hash)}})()</script>\n" if m else ""


def marco(archivo, titulo, contenido, paso=0):
    # El archivo de evaluación se descarga: abierto como texto en el navegador, no se sabe cómo adjuntarlo
    contenido = re.sub(r'<a (?:target="_blank" rel="noopener" )?(href="[^"]*evaluacion-vibe-responsable\.md")', r'<a download \1', contenido)
    a, portada = archivo[:-5], archivo == "index.html"
    ay = "".join(f'<details data-ficha="{k}"><summary>{e(t)}</summary><div>{c}</div></details>' for k, t, c in fichas())
    f = "" if archivo == "index.html" else archivo
    alternos = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{WEB}{k}/{f}">' for k in LISTOS)
    idiomas = (f'<details class="idiomas"><summary>{icono("languages")}<span>{IDIOMA}</span><span class="oculto"> · {T("Idioma")}: {IDIOMAS[IDIOMA]}</span></summary><div>'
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
<meta property="og:image:alt" content="{NOMBRE}. {e(T("Crear recursos educativos hablando con la IA"))}">
<meta name="twitter:card" content="summary_large_image">
<link rel="license" href="https://creativecommons.org/licenses/by-sa/4.0/deed.{IDIOMA}">
<link rel="icon" href="../recursos/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="../recursos/estilos.css?v={huella("recursos/estilos.css")}">
<script src="../recursos/guia.js?v={huella("recursos/guia.js")}"></script>
{desvio(a)}</head>
<body data-copiado="{T("Copiado")}">
<p class="oculto aviso-copiado" role="status"></p>
<a class="saltar" href="#contenido">{T("Saltar al contenido")}</a>
<header><div class="ancho">
<div class="marca"><a class="sitio" href="./"><img src="../recursos/logo.svg" alt="" width="30" height="30"><span>{NOMBRE}</span></a>{sello()}</div>
<div class="utiles"><a class="al-grupo" target="_blank" rel="noopener" href="{GRUPO}" title="{T("El grupo de Telegram")}">{icono("send")}<span>{T("Grupo")}</span></a>{idiomas}<a class="abre-ayuda" href="ayuda.html" title="{T("Glosario")}">{icono("circle-help")}<span>{T("Glosario")}</span></a>
<button type="button" class="abre-buscar" title="{T("Buscar en la guía")}" aria-keyshortcuts="Control+K /">{icono("search")}<span>{T("Buscar")}</span></button>
<button type="button" class="tema" aria-label="{T("Cambiar entre tema claro y oscuro")}" title="{T("Cambiar entre tema claro y oscuro")}">{icono("moon")}{icono("sun")}</button></div>
</div></header>
{f'<main id="contenido">{contenido}</main>' if portada else f'<div class="ancho libro">{indice_lateral(a)}<main id="contenido">{contenido}{vecinas(a)}</main></div>'}
{grupo(portada)}
<footer><div class="ancho"><p>{T("Creada y coordinada por {autor}. La IA la escribe y la actualiza de forma automática.").replace("{autor}", '<a href="https://jjdeharo.github.io/">Juan José de Haro</a>')} © 2026, {T("contenidos bajo")} <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.{IDIOMA}">CC BY-SA 4.0</a>. <a href="como-funciona.html">{T("Cómo funciona esta guía")}</a> · <a href="creditos.html">{T("Créditos y privacidad")}</a></p></div></footer>
<dialog id="ayuda" aria-labelledby="ayuda-t"><div class="cab"><h2 id="ayuda-t">{T("Glosario")}</h2><button type="button" class="cerrar" aria-label="{T("Cerrar el glosario")}">{icono("x")}</button></div><div class="fichas">{ay}</div></dialog>
<dialog id="buscar" aria-label="{T("Buscar en la guía")}" data-indice="indice.js?v=" data-motor="../recursos/buscador.js?v={huella("recursos/buscador.js")}"><form class="cab" role="search">{icono("search")}<input type="search" autocomplete="off" spellcheck="false" enterkeyhint="search" aria-label="{T("Buscar en la guía")}" placeholder="{T("¿Qué se necesita?")}"><button type="button" class="cerrar" aria-label="{T("Cerrar el buscador")}">{icono("x")}</button></form>
<div class="hallazgos"><div class="sugerencias"><p>{T("Por ejemplo:")}</p>{"".join(f'<button type="button">{T(x)}</button>' for x in SUGERENCIAS)}</div><p class="parecido" hidden>{T("No hay nada exacto. Lo más parecido:")}</p><p class="nada" hidden>{T("No se ha encontrado nada. Se puede probar con otras palabras o preguntar en el grupo:")} <a target="_blank" rel="noopener" href="{GRUPO}">Vibe Coding Educativo</a></p><ol></ol></div><p class="oculto cuantos" role="status" data-uno="{T("1 resultado")}" data-varios="{T("{n} resultados")}"></p></dialog>
<dialog id="visor" aria-label="{T("Imagen ampliada")}"><button type="button" class="cerrar" aria-label="{T("Cerrar la imagen")}">{icono("x")}</button><img alt=""></dialog>
</body>
</html>
"""
    (RAIZ / IDIOMA).mkdir(exist_ok=True)
    (RAIZ / IDIOMA / archivo).write_text(pag, encoding="utf-8")


DIBUJOS = {"buenas-practicas": "buenas", "si-algo-falla": "fallos", "creditos": "evaluar", "como-funciona": "agentes-equipo", "novedades": "buenas", "preguntar-a-documentos": "buscar-y-preguntar", "busqueda": "agente-fuentes"}


APARTADO = re.compile("|".join((
    r'<h2(?: id="?([\w-]+)"?)?>(.*?)</h2>',
    r'<li(?: id="?([\w-]+)"?)?>\s*(?:<div class="con-capturas"><div>)?\s*<h3[^>]*>(.*?)</h3>',
    r'<details(?: id="?([\w-]+)"?)?(?: style="[^"]*")?><summary>(.*?)</summary>',
    r'<h3(?: id="?([\w-]+)"?)?>(.*?)</h3>',
    r'<tr id="?([\w-]+)"?><td data-t=""><a [^>]*>(.*?)</a>')), re.S)
DIRECCIONES, INDICE = {}, []


def limpio(h):
    """El texto de un trozo de página, sin botones ni dibujos."""
    h = re.sub(r"<(button|svg|script|label|legend)\b.*?</\1>", " ", h, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


def con_direccion(a, h):
    """Cada apartado, paso y plegado tiene su dirección, la misma en los cinco idiomas: la que sale de su título en castellano."""
    puestas, n = set(re.findall(r'\bid="?([\w-]+)', h)), -1
    def pon(m):
        nonlocal n
        n += 1
        if any(m[i] for i in (1, 3, 5, 7, 9)): return m[0]
        k = DIRECCIONES.get((a, n)) if IDIOMA != "es" else None
        if not k or k in puestas:
            t = unicodedata.normalize("NFD", limpio(m[2] or m[4] or m[6] or m[8]).lower()); t = re.sub(r"[^a-z0-9]+", "-", re.sub(r"[\u0300-\u036f]", "", t)).strip("-")[:48].strip("-")
            k = t if t not in puestas else f"{t}-{n}"
        puestas.add(k)
        if IDIOMA == "es": DIRECCIONES[(a, n)] = k
        return re.sub(r"^<(h2|li|details|h3)", rf'<\1 id="{k}"', m[0], count=1)
    return APARTADO.sub(pon, h)


def indexar(archivo, titulo, entrada, h):
    """Lo que encuentra el buscador: un elemento por apartado, con su página, su título y su texto."""
    seccion = T(donde(archivo[:-5])[0]["nombre"]); ms = list(APARTADO.finditer(h)); INDICE.append({"p": archivo, "a": "", "n": titulo, "t": limpio(pandoc(entrada) + (h[:ms[0].start()] if ms else h)), "g": titulo, "s": seccion})
    for m, sig in zip(ms, [x.start() for x in ms[1:]] + [len(h)]):
        t, n = h[m.end():sig], m[2] or m[4] or m[6] or m[8] or m[10]; idea = re.search(r"<b>(.*?)</b><small>(.*?)</small>", n)
        if idea: n, t = idea[1], idea[2].replace("<br>", " · ") + ". " + t
        if not limpio(t) or any(x["n"] == limpio(n) and x["t"] == limpio(t) for x in INDICE): continue      # rótulos sin texto y lo que se repite en varias páginas
        INDICE.append({"p": archivo, "a": m[1] or m[3] or m[5] or m[7] or m[9], "n": limpio(n), "t": limpio(t), "g": titulo, "s": seccion})


def formas():
    """El camino: las cinco formas de crear, cada una con su dibujo y lo que diría quien la necesita."""
    una = lambda n, s, t, d, r, u: (f'<li class="p{n}"><a href="{u}"><span class="dice"><span class="num">{T(s)}</span><b>{T("«")}{e(T(t))}{T("»")}</b></span><span class="parada">{dibujo(f"parada-{n}")}</span><span class="cuenta"><span class="desc">{e(T(d))}</span>'
                f'<span class="ir">{T(r)}{icono("arrow-right")}</span></span></a></li>')
    return f"""<div class="eleccion"><i class="astro" aria-hidden="true"></i><div class="camino libre">
<div class="grupo-1"><h3 id="la-primera-vez">{T("Si es la primera vez")}</h3><p>{T("Lo más fácil es el chat.")}</p></div><ul>{una(*PASOS[0])}</ul>
<div class="grupo-2"><h3 id="despues-solo-si-hace-falta">{T("Si ya se ha probado el chat, o se busca otra cosa")}</h3><p>{T("Se elige lo que interese, sin seguir un orden. Para los agentes, conviene conocer antes la terminal.")}</p></div><ul>{"".join(una(*p) for p in PASOS[1:])}</ul></div></div>"""


def portada():
    marco("index.html", NOMBRE, f"""<div class="portada"><div class="ancho"><div class="presenta">
<h1>{T("Crear recursos educativos hablando con la IA")}</h1>
<p class="entrada">{T("Para docentes, sin saber programar.")}</p>
<p class="viva"><b>{T("Una guía viva:")}</b> {T("se actualiza a sí misma con agentes de IA para estar siempre al día.")}</p>
<a class="escena" href="por-donde-empezar.html"><span class="paradas">{"".join(f'<span class="p{n}">{dibujo(f"parada-{n}")}</span>' for n in range(1, 6))}</span><b>{e(nombre("por-donde-empezar"))}{icono("arrow-right")}</b></a></div>{laminas()}</div></div>""")


def pagina(a):
    global PAGINA
    PAGINA = a
    cab, _, md = (RAIZ / f"contenido/{IDIOMA}/{a}.md").read_text(encoding="utf-8").partition("\n\n")
    d = dict(l.split(": ", 1) for l in cab.splitlines())
    n, texto = int(d["paso"]), con_direccion(a, cuerpo(md))
    marco(a + ".html", d["titulo"], f'{franja(a, d["titulo"], pandoc(d["entrada"])[3:-4], n)}{apartados(texto)}<article>{texto}</article>', n)
    indexar(a + ".html", d["titulo"], d["entrada"], texto)


PAGINAS = [x for s in INDICE_GUIA for p, hs in map(hijas, s["paginas"]) for x in (p, *hs) if x not in ("ayuda", "novedades")]
LISTOS = [k for k in IDIOMAS if k == "es" or (RAIZ / f"textos/{k}.json").exists()]
ELIGE = f"var l={json.dumps(LISTOS)},n=(navigator.languages||[navigator.language]).map(function(x){{return x.slice(0,2)}}).find(function(x){{return l.includes(x)}})"


def main():
    global IDIOMA, TEXTOS
    for IDIOMA in LISTOS:
        TEXTOS = {} if IDIOMA == "es" else json.loads((RAIZ / f"textos/{IDIOMA}.json").read_text(encoding="utf-8"))
        portada()
        INDICE.clear()
        for a in PAGINAS: pagina(a)
        for s in INDICE_GUIA: seccion(s)
        for k, t, x in fichas(): INDICE.append({"p": "ayuda.html", "a": k, "n": t, "t": limpio(x), "g": T("Glosario"), "s": T("Ayuda")})
        d = json.loads((RAIZ / "datos/busqueda.json").read_text(encoding="utf-8")); hay = {f'{x["p"][:-5]}#{x["a"]}' for x in INDICE}
        if set(d["preguntas"]) - hay: raise SystemExit("datos/busqueda.json habla de apartados que no existen: " + ", ".join(sorted(set(d["preguntas"]) - hay)))
        for x in INDICE:
            b = d["preguntas"].get(f'{x["p"][:-5]}#{x["a"]}', {}); b = b.get(IDIOMA) or b.get("es", "")
            if b: x["b"] = b
        texto = ("window.INDICE=" + json.dumps(INDICE, ensure_ascii=False, separators=(",", ":")) + ";\nwindow.IGUALES=" + json.dumps(d["iguales"], ensure_ascii=False) + ";\n")
        (RAIZ / IDIOMA / "indice.js").write_text(texto, encoding="utf-8"); indice = hashlib.sha256(texto.encode()).hexdigest()[:8]
        marco("ayuda.html", T("Glosario"), franja("ayuda", T("Glosario"), T("Las palabras técnicas que aparecen en la guía, en pocas líneas.")) + "<article>"
              + "".join(f'<section id="{k}"><h2>{e(t)}</h2>{c}</section>' for k, t, c in fichas()) + "</article>")
        novedades()
        for a in MUDADOS:       # una página que ya no existe lleva a donde está ahora su contenido
            if a not in PAGINAS:
                p = next(iter(MUDADOS[a]))
                (RAIZ / IDIOMA / f"{a}.html").write_text(f'<!DOCTYPE html>\n<html lang="{IDIOMA}"><head><meta charset="utf-8"><title>{NOMBRE}</title><meta name="robots" content="noindex"><link rel="canonical" href="{WEB}{IDIOMA}/{p}.html">\n{desvio(a)}<noscript><meta http-equiv="refresh" content="0; url={p}.html"></noscript></head><body><a href="{p}.html">{e(nombre(p))}</a></body></html>\n', encoding="utf-8")
        for f in (RAIZ / IDIOMA).glob("*.html"): f.write_text(f.read_text(encoding="utf-8").replace('"indice.js?v="', f'"indice.js?v={indice}"'), encoding="utf-8")      # así el navegador no guarda uno viejo
    (RAIZ / "textos").mkdir(exist_ok=True)
    (RAIZ / "textos/fuente.json").write_text(json.dumps(list(USADOS), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (RAIZ / "index.html").write_text(f'<!DOCTYPE html><html lang="es"><meta charset="utf-8"><title>{NOMBRE}</title><meta name="description" content="{LEMA}."><meta property="og:type" content="website"><meta property="og:title" content="{NOMBRE}"><meta property="og:description" content="{LEMA}."><meta property="og:url" content="{WEB}"><meta property="og:image" content="{WEB}recursos/redes/es.jpg?v={huella("recursos/redes/es.jpg")}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><script>{ELIGE};location.replace((n||"en")+"/")</script><noscript><meta http-equiv="refresh" content="0; url=es/"></noscript><a href="es/">{NOMBRE}</a></html>\n', encoding="utf-8")
    for f in (RAIZ / "es").glob("*.html"):
        if f.name != "index.html": sin_idioma(f)
    if FALTAN: raise SystemExit("Textos sin traducir: " + json.dumps(FALTAN, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
