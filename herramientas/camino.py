#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Dibuja las cinco paradas del camino de la portada (recursos/dibujos/parada-N.svg).

Cada parada mide 300 x 236 y su suelo empieza donde acaba el de la anterior: juntas son una sola montaña, y en el
móvil cada una va entre su frase y su explicación. El suelo toma el color del paso (var(--t)); lo demás es fijo.
"""
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "recursos/dibujos"
I, W, Y, K, G, B, V = "#17323f", "#fff", "#f8c63d", "#ea6a5a", "#2f9e6e", "#3d86cf", "#8a63d2"
PIEL = ["#f3c9a5", "#8d5a3b", "#e0a878", "#c98d5e"]


def rr(x, y, w, h, f=W, r=6, s=3): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"' + (f' stroke="{I}" stroke-width="{s}"/>' if s else "/>")
def cc(x, y, r, f=W, s=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"' + (f' stroke="{I}" stroke-width="{s}"/>' if s else "/>")
def ll(d, c=I, s=3, f="none"): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round"/>'
def fig(d, f, s=3): return f'<path d="{d}" fill="{f}" stroke="{I}" stroke-width="{s}" stroke-linejoin="round" stroke-linecap="round"/>'
def miembro(d, c, a): return ll(d, I, a + 5) + ll(d, c, a)


def pelo(x, y, tipo, c):
    """x, y: centro de la cabeza; la cara mira a la derecha."""
    base = f"M{x - 14} {y + 3}C{x - 17} {y - 20} {x + 14} {y - 22} {x + 13} {y - 5}C{x + 4} {y - 4} {x - 2} {y - 7} {x - 5} {y - 9}C{x - 5} {y - 3} {x - 8} {y + 2} {x - 14} {y + 3}z"
    if tipo == "corto": return "", fig(base, c, 2.5)
    if tipo == "melena": return fig(f"M{x + 2} {y - 14}C{x - 20} {y - 18} {x - 20} {y + 8} {x - 19} {y + 20}C{x - 10} {y + 24} {x - 4} {y + 20} {x - 2} {y + 10}z", c, 2.5), fig(base, c, 2.5)
    if tipo == "mono": return cc(x - 13, y - 13, 7, c, 2.5), fig(base, c, 2.5)
    if tipo == "gorro": return "", fig(f"M{x - 14} {y - 3}C{x - 15} {y - 22} {x + 14} {y - 22} {x + 14} {y - 5}z", c, 2.5) + cc(x, y - 19, 4, W, 2.5) + ll(f"M{x - 15} {y - 3}L{x + 15} {y - 5}", I, 7) + ll(f"M{x - 15} {y - 3}L{x + 15} {y - 5}", W, 3)


def cabeza(x, y, piel, tipo, c):
    a, b = pelo(x, y, tipo, c)
    return a + cc(x, y, 13, piel) + b + cc(x + 6, y - 1, 1.7, I, 0) + ll(f"M{x + 3} {y + 6}q4 3 7 0", I, 2)


def sentada(x, y, ropa, pant, piel, tipo, c, mano):
    return (miembro(f"M{x} {y - 34}H{x + 24}V{y - 4}", pant, 10) + ll(f"M{x + 22} {y - 2}h11", I, 8)
            + miembro(f"M{x} {y - 40}L{x + 2} {y - 66}", ropa, 21) + cabeza(x + 5, y - 92, piel, tipo, c)
            + miembro(f"M{x + 3} {y - 66}L{x + 11} {y - 49}L{x + mano[0]} {y - mano[1]}", ropa, 7) + cc(x + mano[0], y - mano[1], 4.5, piel, 2.5))


def de_pie(x, y, ropa, pant, piel, tipo, c, brazos, paso=8, mochila=None):
    s = miembro(f"M{x} {y - 40}L{x - paso} {y - 4}", pant, 9) + miembro(f"M{x} {y - 40}L{x + paso} {y - 4}", pant, 9)
    s += ll(f"M{x - paso - 1} {y - 2}h8M{x + paso - 1} {y - 2}h8", I, 7)
    if mochila: s += rr(x - 25, y - 80, 18, 34, mochila, 7)
    s += miembro(f"M{x} {y - 44}L{x + 1} {y - 72}", ropa, 20) + cabeza(x + 4, y - 98, piel, tipo, c)
    for (ax, ay, bx, by) in brazos: s += miembro(f"M{x + 2} {y - 72}L{x + ax} {y - ay}L{x + bx} {y - by}", ropa, 7) + cc(x + bx, y - by, 4.5, piel, 2.5)
    return s


def pino(x, y, h, c="#2b8a62"):
    a = h * .33
    return (rr(x - 3, y - h * .16, 6, h * .18, "#8a5a3c", 1, 2.5) + fig(f"M{x} {y - h}L{x + a * .72} {y - h * .55}H{x + a * .42}L{x + a} {y - h * .14}H{x - a}L{x - a * .42} {y - h * .55}H{x - a * .72}z", c))


def arbol(x, y, h, c="#4fae77"):
    return rr(x - 3.5, y - h * .45, 7, h * .47, "#8a5a3c", 1, 2.5) + fig(f"M{x - h * .3} {y - h * .4}C{x - h * .5} {y - h * .62} {x - h * .3} {y - h * .95} {x} {y - h * .95}C{x + h * .34} {y - h * .98} {x + h * .46} {y - h * .6} {x + h * .27} {y - h * .4}z", c)


def hierba(*xy): return "".join(ll(f"M{x - 5} {y}l-3-8M{x} {y}v-11M{x + 5} {y}l4-7", G, 2.5) for x, y in xy)
def flor(x, y, c): return ll(f"M{x} {y}v-13", G, 2.5) + cc(x, y - 16, 4.5, c, 2) + cc(x, y - 16, 1.4, W, 0)
def cartel(x, y, n): return rr(x - 3, y - 40, 6, 41, "#a8734a", 1, 2.5) + fig(f"M{x - 18} {y - 58}h32l11 12-11 12h-32z", W) + f'<text x="{x - 2}" y="{y - 39}" text-anchor="middle" font-size="20" font-weight="700" fill="{I}">{n}</text>'
def ventana(x, y, w, h, c): return rr(x, y, w, h, W, 5) + fig(f"M{x} {y + 11}V{y + 5}a5 5 0 0 1 5-5h{w - 10}a5 5 0 0 1 5 5v6z", c)


SUELO = {1: "M0 311C20 306 34 304 60 304H215C250 304 268 303 300 298", 2: "M0 298C30 294 44 292 78 292H232C262 292 274 290 300 286",
         3: "M0 286C28 282 42 280 74 280H246C268 280 280 278 300 274", 4: "M0 274C30 270 50 268 84 268H222C250 268 268 268 300 264",
         5: "M0 264C28 260 46 258 78 258H246C268 258 282 260 300 266"}
# Los dibujos se hicieron para una cuesta mayor: se bajan hasta su suelo
BAJA = {1: 0, 2: 38, 3: 80, 4: 128, 5: 0}


# En pantallas anchas y bajas el camino no ocupa todo el ancho: el suelo sigue por los dos lados
ANTES, DESPUES = {1: "M-1800 314C-500 314 -50 319 0 311"}, {5: "C345 273 420 276 2100 276"}


def suelo(n):
    d = ANTES[n] + SUELO[n].removeprefix("M0 311") if n in ANTES else SUELO[n] + DESPUES.get(n, "")
    x = d[1:].split()[0]
    senda = d.replace("M0", "M-4", 1)
    return (f'<path d="{d}V361H{x}z" style="fill:var(--t)"/>' + ll(d, I, 4)
            + f'<path d="{senda}" transform="translate(0 15)" fill="none" stroke="{W}" stroke-opacity=".6" stroke-width="7" stroke-dasharray="15 12"/>')


# 1. En un banco, con el móvil: del mensaje sale una página
p1 = (arbol(14, 310, 84) + pino(272, 298, 74) + suelo(1) + cartel(66, 303, 1)
      + rr(108, 268, 74, 8, "#c58a5a", 3) + ll("M118 276v26M172 276v26", I, 5) + rr(108, 240, 9, 32, "#c58a5a", 3)
      + sentada(140, 304, K, "#35627a", PIEL[1], "mono", "#2a1c17", (34, 62)) + f'<g transform="rotate(12 180 238)">{rr(173, 226, 13, 24, I, 3, 0)}{rr(175, 229, 9, 17, "#a9d5ff", 1, 0)}</g>'
      + fig("M176 158h66a8 8 0 0 1 8 8v32a8 8 0 0 1-8 8h-50l-14 15 2-15h-4a8 8 0 0 1-8-8v-32a8 8 0 0 1 8-8z", G) + ll("M182 174h52M182 188h32", W, 5)
      + '<g transform="translate(8 -76)">' + ventana(222, 188, 58, 44, Y) + rr(231, 206, 10, 9, K, 1, 2) + rr(241, 206, 10, 9, K, 1, 2) + rr(251, 206, 10, 9, W, 1, 2) + rr(261, 206, 10, 9, W, 1, 2) + rr(231, 219, 20, 8, K, 1, 2) + rr(251, 219, 20, 8, W, 1, 2) + "</g>"
      + hierba((22, 312), (236, 302), (92, 303)) + flor(212, 303, Y))
# 2. En una mesa de campo, con el portátil: varias pantallas enlazadas
p2 = (pino(28, 272, 104) + pino(58, 260, 66, "#3a9c70") + suelo(2) + cartel(92, 253, 2)
      + ll("M126 252l10-30M150 252l-8-30", I, 5) + rr(120, 216, 38, 8, "#c58a5a", 3)
      + sentada(138, 254, B, "#7a4b8c", PIEL[0], "melena", "#a8562c", (36, 62))
      + ll("M184 252l8-52M246 252l-8-52", I, 6) + rr(172, 192, 86, 9, "#d69c68", 3)
      + fig("M178 191h34l0-2h-34z", I) + fig("M208 190l10-32h34l-9 32z", "#cfe0ea") + ll("M178 190h36", I, 5)
      + '<g transform="translate(0 19)">' + ventana(140, 62, 48, 36, B) + ventana(212, 46, 48, 36, Y) + ventana(228, 104, 48, 36, K) + ll("M192 76l14-6M206 70l-7-3M206 70l-4 6M242 86l5 12M247 98l-7-4M247 98l2-8", I, 3)
      + ll("M149 80h28M149 88h16", "#c4d2da", 4) + cc(236, 67, 7, K, 2.5) + ll("M241 122l7 7 13-14", G, 4.5) + "</g>"
      + hierba((270, 250), (110, 253)) + flor(284, 243, K) + flor(18, 278, W))
# 3. Un taller: los archivos en estanterías y el ordenador en la mesa
p3 = (arbol(280, 194, 78, "#5fb884") + suelo(3) + cartel(44, 213, 3)
      + rr(82, 88, 158, 112, "#fbe7bf", 3) + fig("M70 90L161 40l91 50z", K) + ll("M100 81h122M124 67h74", "#c44c3e", 3)
      + rr(92, 112, 30, 5, "#a8734a", 1, 2.5) + rr(98, 97, 14, 15, "#dff5e8", 1, 2.5)
      + rr(92, 146, 44, 5, "#a8734a", 1, 2.5) + "".join(rr(x, 146 - h, 9, h, c, 1, 2.5) for x, h, c in ((95, 20, B), (104, 17, Y), (113, 21, G), (124, 16, V)))
      + sentada(150, 200, Y, "#3d5a68", PIEL[2], "corto", "#4a4a4a", (32, 56)) + rr(134, 168, 30, 6, "#a8734a", 2, 2.5) + ll("M140 174v24M158 174v24", I, 4)
      + rr(174, 152, 60, 7, "#d69c68", 2) + ll("M182 159v40M228 159v40", I, 5) + rr(192, 116, 40, 28, I, 4, 0) + rr(196, 120, 32, 20, "#a9d5ff", 2, 0) + ll("M212 144v7M203 151h18", I, 4) + ll("M200 127h14M200 133h20", W, 3)
      + hierba((262, 199), (64, 203)) + flor(20, 222, K) + flor(256, 200, V))
# 4. La aplicación ya está en línea
p4 = (pino(16, 172, 60) + suelo(4) + cartel(58, 151, 4)
      + '<g transform="translate(20 1)">' + ll("M212 138L226 40L240 138M216 112h20M219 88h14M222 64h8", I, 4) + cc(226, 34, 6, K) + "".join(ll(d, c, 4) for d, c in (("M210 22q-8 12 0 24M242 22q8 12 0 24", B), ("M254 14q14 20 0 40", B))) + "</g>"
      + fig("M104 138c2-18 14-24 26-22 14-2 22 8 24 22z", "#b9c7cf") + fig("M108 117l-9-25h32l8 25z", "#cfe0ea") + ll("M108 117h34", I, 5) + ll("M112 104l4 5 9-10", G, 4)
      + de_pie(176, 140, G, "#54407a", PIEL[3], "gorro", V, [(-17, 92, -17, 120), (20, 92, 24, 120)])
      + ventana(153, -20, 54, 37, K) + ll("M180 12v-13M173 6l7-7 7 7", G, 4.5) + hierba((196, 139), (262, 145)) + flor(282, 158, Y))


def agente(x, y, c, util="", brazo=(16, 20), otro=(-15, 12)):
    """Un agente: un robot de mesa, con su color y la herramienta de su oficio. x, y: centro de los pies."""
    s = ll(f"M{x - 7} {y - 2}v-8M{x + 7} {y - 2}v-8", I, 5) + ll(f"M{x - 11} {y - 2}h8M{x + 3} {y - 2}h8", I, 5)
    s += ll(f"M{x - 12} {y - 28}L{x + otro[0] - 4} {y - 28 + otro[1]}", I, 6) + rr(x - 13, y - 36, 26, 27, c, 6)
    s += cc(x, y - 23, 3.5, W, 2) + ll(f"M{x} {y - 60}v-8", I, 3) + cc(x, y - 71, 3.5, Y, 2.5) + rr(x - 17, y - 61, 34, 25, W, 8)
    s += cc(x - 6, y - 50, 2.6, I, 0) + cc(x + 8, y - 50, 2.6, I, 0) + ll(f"M{x - 4} {y - 43}q5 4 10 0", I, 2.5)
    return s + util + ll(f"M{x + 12} {y - 28}L{x + 6 + brazo[0]} {y - 28 - brazo[1] + 12}", I, 6)


# 5. La cima: un equipo de agentes trabaja mientras la persona descansa y decide
def lupa(x, y): return ll(f"M{x - 5} {y + 8}l-6 9", I, 5) + cc(x, y, 9, "#cfe9ff", 3)
def lapiz(x, y): return fig(f"M{x - 3} {y + 13}l4-24 7 1-4 24-5 5z", Y, 2.5)
def pincel(x, y): return ll(f"M{x} {y + 14}l5-20", "#8a5a3c", 4) + fig(f"M{x + 2} {y - 6}q1-10 8-13 2 9-2 14z", K, 2.5)
C5 = "#3fb3bd"
p5 = (suelo(5) + cartel(24, 260, 5)
      + rr(48, 216, 160, 8, "#d69c68", 3) + ll("M60 226v31M196 226v31", I, 5)
      + agente(72, 214, C5, lapiz(95, 176)) + agente(126, 214, V, lupa(154, 179)) + agente(180, 214, Y, pincel(201, 174))
      + cc(126, 118, 16, W, 3.5) + ll("M126 109v9l7 5", I, 3.5)
      + '<g transform="translate(507 0) scale(-1 1)">' + rr(234, 224, 8, 34, "#c58a5a", 3) + rr(234, 222, 34, 8, "#c58a5a", 3) + ll("M264 230v26", I, 5)
      + sentada(248, 258, K, "#35627a", PIEL[1], "mono", "#2a1c17", (28, 58)) + rr(273, 188, 12, 13, W, 2, 2.5) + ll("M285 191q6 3 0 7", I, 2.5) + "</g>"
      + hierba((222, 257), (8, 263)) + flor(292, 262, K))
# Entre paradas, gente que sube
sube = lambda x, y, *a: de_pie(x, y, *a)
p1 += sube(252, 301, W, "#6a4a3a", PIEL[2], "gorro", K, [(12, 58, 22, 62)], 9, B) + ll("M276 246v52", "#8a5a3c", 4)
for n, p in enumerate((p1, p2, p3, p4, p5), 1):
    detras, delante = (f'<g transform="translate(0 {BAJA[n]})">{x}</g>' for x in p.split(suelo(n)))
    (R / f"parada-{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 96 300 236">{detras}{suelo(n)}{delante}</svg>\n', encoding="utf-8")

# Los agentes de la sección, para sus cabeceras e infografías (recursos/dibujos/agente-*.svg, paso-5.svg…)
def guarda(n, caja, s): (R / f"{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{caja}">{s}</svg>\n', encoding="utf-8")


def papel(x, y): return rr(x - 8, y - 10, 16, 20, W, 2, 2.5) + ll(f"M{x - 4} {y - 4}h8M{x - 4} {y + 1}h8", I, 2)
def ojo_dibujo(x, y): return rr(x - 9, y - 9, 20, 18, "#a9d5ff", 2, 2.5) + ll(f"M{x - 5} {y + 1}l4 4 7-9", G, 3)
def bocadillo(x, y): return fig(f"M{x - 9} {y - 9}h18a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3h-10l-5 5v-5h-3a3 3 0 0 1-3-3v-9a3 3 0 0 1 3-3z", G, 2.5)


OFICIOS = {"redaccion": (C5, lapiz(63, 42)), "fuentes": (V, lupa(68, 45)), "ilustracion": (Y, pincel(61, 40)), "dibujos": (B, ojo_dibujo(68, 45)),
           "traduccion": (G, bocadillo(70, 43)), "columna": (K, papel(68, 44))}
for n, (c, u) in OFICIOS.items(): guarda(f"agente-{n}", "0 0 96 84", agente(40, 80, c, u))
guarda("paso-5", "0 0 240 180", rr(14, 146, 212, 9, "#d69c68", 3) + ll("M34 158v18M206 158v18", I, 5)
       + f'<g transform="translate(-22 -36) scale(1.55)">{agente(52, 116, C5, lapiz(75, 78))}</g><g transform="translate(62 -36) scale(1.55)">{agente(52, 116, V, lupa(79, 82))}</g>'
       + cc(208, 34, 22, W, 4) + ll("M208 21v13l9 6", I, 4))
guarda("agentes-memoria", "0 0 240 180", f'<g transform="translate(-20 -20) scale(1.75)">{agente(52, 112, C5)}</g>'
       + fig("M124 60c18-10 34-8 48 2 14-10 30-12 48-2v84c-18-9-34-8-48 2-14-10-30-11-48-2z", W, 4) + ll("M172 62v84", I, 4)
       + ll("M136 82c8-3 16-3 24 0M136 100c8-3 16-3 24 0M136 118c8-3 16-3 24 0M184 82c8-3 16-3 24 0M184 100c8-3 16-3 24 0", I, 4) + fig("M196 50h14v30l-7-6-7 6z", K, 3))
guarda("agentes-equipo", "0 0 240 180", "".join(f'<g transform="translate({x} {y}) scale(1.2)">{agente(40, 80, c, u)}</g>' for x, y, c, u in
       ((66, 0, C5, lapiz(63, 42)), (6, 76, V, lupa(68, 45)), (126, 76, Y, pincel(61, 40)))))
guarda("agentes-cuidados", "0 0 240 180", f'<g transform="translate(-14 -20) scale(1.75)">{agente(52, 112, G)}</g>'
       + fig("M172 40l50 16v36c0 30-20 48-50 60-30-12-50-30-50-60V56z", "#a9d5ff", 5) + ll("M150 96l16 17 30-34", G, 10))
