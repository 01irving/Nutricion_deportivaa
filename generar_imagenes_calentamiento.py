# -*- coding: utf-8 -*-
"""Dibuja las ilustraciones del calentamiento (assets/rutinas/calentamiento).

Cada tarjeta trae el ejercicio en 2 o 3 fases: muñecos propios, flechas de
movimiento, claves numeradas y la fuente que respalda la ejecución. Solo
necesita Pillow (la app no lee SVG).

    python generar_imagenes_calentamiento.py                  # escribe en assets
    python generar_imagenes_calentamiento.py --dir DIR        # vista previa
    python generar_imagenes_calentamiento.py --hoja HOJA.jpg  # hoja resumen
    python generar_imagenes_calentamiento.py --solo 04_gato_camello 07_walkout

Los ángulos de las posturas (P) se miden desde la vertical, positivos hacia
delante: el tronco desde arriba y las extremidades desde abajo. Todo se
define mirando a la derecha y se espeja con flip=True.
"""
import argparse
import json
import math
import os
import sys
import time

from PIL import Image, ImageDraw, ImageFont

# ----------------------------------------------------------------------
# Lienzo y paleta (el naranja y el gris oscuro son los de la app)
# ----------------------------------------------------------------------
ANCHO, ALTO = 1280, 1067      # tamaño de diseño; se guarda al doble
SS = 4                        # sobremuestreo para bordes suaves
MARGEN = 46
S_MAX = 600                   # px de diseño por unidad de estatura, como mucho

TINTA = (46, 55, 68)           # muñeco cercano
TINTA_LEJOS = (168, 177, 189)  # muñeco del lado lejano
ACENTO = (255, 109, 0)         # flechas y extremidad que se mueve
ACENTO_LEJOS = (255, 178, 126)
GRIS_TEXTO = (105, 114, 124)
GRIS_SUAVE = (228, 231, 235)
GRIS_LINEA = (184, 191, 200)
BLANCO = (255, 255, 255)
EQUIPO = (84, 96, 112)
EQUIPO_CLARO = (203, 210, 218)
BANDA = (0, 131, 118)
BANDA_CLARA = (154, 199, 194)

F_TITULO, F_ZONA, F_CLAVE, F_FUENTE, F_ROTULO = 58, 26, 36, 27, 26
ALTO_LINEA = 54

# Proporciones del muñeco (1 = estatura de pie)
CABEZA_R, CUELLO, TRONCO = 0.074, 0.036, 0.29
MUSLO, CANA, PIE = 0.245, 0.235, 0.135
BRAZO, ANTEBRAZO = 0.175, 0.165
W = dict(tronco=0.172, hombros=0.14, cintura=0.14, cuello=0.078,
         brazo=0.076, pierna=0.098, pie=0.06)


# ----------------------------------------------------------------------
# Tipografías y geometría de base
# ----------------------------------------------------------------------
_FUENTES = {}


def fuente(nombre, tam):
    clave = (nombre, tam)
    if clave not in _FUENTES:
        ruta = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", nombre)
        _FUENTES[clave] = ImageFont.truetype(ruta, max(8, int(round(tam * SS))))
    return _FUENTES[clave]


def negrita(tam):
    return fuente("segoeuib.ttf", tam)


def normal(tam):
    return fuente("segoeui.ttf", tam)


def _arr(g):
    """Dirección del tronco (ángulo desde la vertical hacia arriba)."""
    r = math.radians(g)
    return (math.sin(r), -math.cos(r))


def _dir(g):
    """Dirección de una extremidad (ángulo desde la vertical hacia abajo)."""
    r = math.radians(g)
    return (math.sin(r), math.cos(r))


def _suma(a, d, k=1.0):
    return (a[0] + d[0] * k, a[1] + d[1] * k)


def bezier(p0, p1, p2, tramos=24):
    """Curva cuadrática p0-p2 con control p1."""
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1])
            for t in (i / tramos for i in range(tramos + 1))]


def _punto(x0, y0, x1, y1, pos, largo):
    k = pos / largo if largo else 0.0
    return (x0 + (x1 - x0) * k, y0 + (y1 - y0) * k)


def _guiones(pts, trazo, hueco):
    """Parte una polilínea en trazos cortos (para las flechas de vuelta)."""
    tramos, encendido, falta = [], True, trazo
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        pos, largo = 0.0, math.hypot(x1 - x0, y1 - y0)
        while pos < largo - 1e-9:
            fin = min(largo, pos + falta)
            a = _punto(x0, y0, x1, y1, pos, largo)
            b = _punto(x0, y0, x1, y1, fin, largo)
            if encendido:
                if tramos and math.dist(tramos[-1][-1], a) < 1e-6:
                    tramos[-1][-1] = b
                else:
                    tramos.append([a, b])
            falta -= fin - pos
            pos = fin
            if falta <= 1e-9:
                encendido = not encendido
                falta = trazo if encendido else hueco
    return tramos


def _contorno(pts, ancho):
    """Lado izquierdo y lado derecho de una polilínea gruesa."""
    r, izq, der = ancho / 2, [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        largo = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / largo * r, dx / largo * r
        izq.append((x + nx, y + ny))
        der.append((x - nx, y - ny))
    return izq + der[::-1]


def _recortar(pts, distancia):
    """Quita del FINAL de la polilínea `distancia` px (deja sitio a la
    punta de flecha). Devuelve (resto, base)."""
    resto, acum = [pts[-1]], 0.0
    for i in range(len(pts) - 1, 0, -1):
        fin, ini = pts[i], pts[i - 1]
        trozo = math.hypot(fin[0] - ini[0], fin[1] - ini[1])
        if acum + trozo >= distancia:
            k = (distancia - acum) / trozo if trozo else 0.0
            base = (fin[0] + (ini[0] - fin[0]) * k, fin[1] + (ini[1] - fin[1]) * k)
            return pts[:i] + [base], base
        acum += trozo
        resto.append(ini)
    return [pts[0]], pts[0]


def _envolver(texto, tipografia, ancho_max):
    palabras = texto.split()
    lineas, actual = [], ""
    for palabra in palabras:
        prueba = (actual + " " + palabra).strip()
        if not actual or tipografia.getlength(prueba) / SS <= ancho_max:
            actual = prueba
        else:
            lineas.append(actual)
            actual = palabra
    if actual:
        lineas.append(actual)
    return lineas


# ----------------------------------------------------------------------
# Primitivas de dibujo (coordenadas de diseño, escaladas por SS)
# ----------------------------------------------------------------------
class Lienzo:
    def __init__(self, imagen):
        self.d = ImageDraw.Draw(imagen)

    @staticmethod
    def _s(pts):
        return [(x * SS, y * SS) for x, y in pts]

    def _polilinea(self, pts, ancho, color):
        """Trazo grueso con extremos redondeados, rellenado de una sola vez
        (las líneas de Pillow dejan costuras entre tramos)."""
        if len(pts) == 2:
            self.d.line(self._s(pts), fill=color, width=max(1, int(round(ancho * SS))))
        elif len(pts) > 2:
            self.d.polygon(self._s(_contorno(pts, ancho)), fill=color)
            r = ancho / 2
            for x, y in pts[1:-1]:
                self.disco((x, y), r, color)
        r = ancho / 2
        for x, y in (pts[0], pts[-1]):
            self.disco((x, y), r, color)

    def linea(self, pts, ancho, color, punteada=False):
        if punteada:
            for tramo in _guiones(pts, 22, 14):
                self._polilinea(tramo, ancho, color)
        elif len(pts) >= 2:
            self._polilinea(pts, ancho, color)

    def disco(self, c, r, color):
        self.d.ellipse([(c[0] - r) * SS, (c[1] - r) * SS,
                        (c[0] + r) * SS, (c[1] + r) * SS], fill=color)

    def anillo(self, c, r, color, grosor):
        self.d.ellipse([(c[0] - r) * SS, (c[1] - r) * SS,
                        (c[0] + r) * SS, (c[1] + r) * SS],
                       outline=color, width=int(grosor * SS))

    def poligono(self, pts, color):
        self.d.polygon(self._s(pts), fill=color)

    def rect(self, x0, y0, x1, y1, color, radio=0.0, borde=None, grosor=0):
        radio = max(0.0, min(radio, abs(x1 - x0) / 2, abs(y1 - y0) / 2))
        self.d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS],
                                 radius=radio * SS, fill=color, outline=borde,
                                 width=int(grosor * SS))

    def texto(self, xy, texto, tipografia, color, ancla="la"):
        self.d.text((xy[0] * SS, xy[1] * SS), texto, font=tipografia, fill=color,
                    anchor=ancla)

    def largo(self, texto, tipografia):
        return tipografia.getlength(texto) / SS


def flecha(li, pts, color=ACENTO, ancho=10, punteada=False, cabeza=34):
    """Flecha con trazo de línea y punta triangular rellena."""
    if len(pts) < 2:
        return
    resto, base = _recortar(pts, cabeza * 0.9)
    if len(resto) >= 2:
        li.linea(resto, ancho, color, punteada)
    punta = pts[-1]
    largo = math.dist(base, punta) or 1.0
    ux, uy = (punta[0] - base[0]) / largo, (punta[1] - base[1]) / largo
    medio = ancho * 1.75
    li.poligono([punta,
                 (base[0] - uy * medio, base[1] + ux * medio),
                 (base[0] + uy * medio, base[1] - ux * medio)], color)


# Especificaciones de flecha: se resuelven cuando ya están colocadas las fases
def _arco(p0, p1, curva=0.0, **opciones):
    """Curva suave de p0 a p1; `curva` es el abombamiento en px (positivo
    = hacia arriba en una flecha que va de izquierda a derecha)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    largo = math.hypot(dx, dy) or 1.0
    control = ((p0[0] + p1[0]) / 2 + dy / largo * curva,
               (p0[1] + p1[1]) / 2 - dx / largo * curva)
    return dict(pts=bezier(p0, control, p1), **opciones)


def _recta(p0, p1, **opciones):
    return dict(pts=[p0, p1], **opciones)


def _circulo(centro, radio, a0, a1, **opciones):
    """Arco de circunferencia (grados de pantalla: 0 a la derecha, 90 abajo)."""
    pasos = max(6, int(abs(a1 - a0) / 10))
    pts = [(centro[0] + radio * math.cos(math.radians(a0 + (a1 - a0) * i / pasos)),
            centro[1] + radio * math.sin(math.radians(a0 + (a1 - a0) * i / pasos)))
           for i in range(pasos + 1)]
    return dict(pts=pts, **opciones)


# ----------------------------------------------------------------------
# El muñeco: postura por ángulos y dibujo por capas
# ----------------------------------------------------------------------
def P(t=0, cabeza=0, n=(0, 0, 90), f=(0, 0, 90), an=(8, 8), af=(8, 8), **extra):
    """Postura: tronco (t), cabeza, pierna cercana (n) y lejana (f) como
    (muslo, caña, pie); brazo cercano (an) y lejano (af) como (hombro,
    antebrazo). esc acorta segmentos (escorzos); hl resalta extremidades;
    suelo levanta el apoyo (un cajón) y aire deja el muñeco en el aire."""
    p = dict(t=t, cabeza=cabeza, n=tuple(n), f=tuple(f), an=tuple(an), af=tuple(af),
             view="side", curva=0.0, aire=0.0, flip=False, hl=(), suelo=0.0, esc={})
    p.update(extra)
    return p


def _extremos(p):
    """Articulaciones (unidades, cadera en el origen) y segmentos por capas,
    de atrás hacia delante. Cada segmento es ("trazo", puntos, ancho, lado)
    o ("disco", centro, radio, lado); lado vale "N", "F" o None (tronco y
    cabeza)."""
    e = p["esc"]
    frente = p["view"] == "front"
    td = _arr(p["t"])
    fr = (-td[1], td[0])                      # perpendicular del tronco, hacia delante
    cuello = _suma((0.0, 0.0), td, TRONCO * e.get("tronco", 1.0))
    medio = _suma((cuello[0] / 2, cuello[1] / 2), fr, p["curva"])
    sh, sc = (0.105, 0.084) if frente else (0.016, 0.010)
    hombro = {"N": _suma(cuello, fr, sh), "F": _suma(cuello, fr, -sh)}
    cadera = {"N": _suma((0.0, 0.0), fr, sc), "F": _suma((0.0, 0.0), fr, -sc)}
    cara = _suma(cuello, _arr(p["t"] + p["cabeza"]), CUELLO + CABEZA_R)
    art = {"cadera": (0.0, 0.0), "cuello": cuello, "cara": cara,
           "hombroN": hombro["N"], "hombroF": hombro["F"],
           "caderaN": cadera["N"], "caderaF": cadera["F"]}

    def pierna(lado, angulos):
        muslo, cana, pie = angulos
        rodilla = _suma(cadera[lado], _dir(muslo), MUSLO * e.get("muslo" + lado, 1.0))
        tobillo = _suma(rodilla, _dir(cana), CANA * e.get("cana" + lado, 1.0))
        punta = _suma(tobillo, _dir(pie), PIE * e.get("pie" + lado, 1.0))
        art.update({"rodilla" + lado: rodilla, "tobillo" + lado: tobillo,
                    "punta" + lado: punta})
        return [("trazo", [cadera[lado], rodilla], W["pierna"], lado),
                ("trazo", [rodilla, tobillo], W["pierna"], lado),
                ("trazo", [tobillo, punta], W["pie"], lado)]

    def brazo(lado, angulos):
        hombro_a, antebrazo = angulos
        codo = _suma(hombro[lado], _dir(hombro_a), BRAZO * e.get("brazo" + lado, 1.0))
        mano = _suma(codo, _dir(antebrazo), ANTEBRAZO * e.get("antebrazo" + lado, 1.0))
        art.update({"codo" + lado: codo, "mano" + lado: mano})
        return [("trazo", [hombro[lado], codo], W["brazo"], "a" + lado),
                ("trazo", [codo, mano], W["brazo"], "a" + lado)]

    cuello_capa = [("trazo", [cuello, cara], W["cuello"], None)]
    cabeza_capa = [("disco", cara, CABEZA_R, None)]
    if frente:
        tronco = [("trazo", [hombro["F"], hombro["N"]], W["hombros"], None),
                  ("trazo", [cadera["F"], cadera["N"]], W["cintura"], None),
                  ("trazo", [cuello, (0.0, 0.0)], W["tronco"], None)]
        capas = [pierna("F", p["f"]), pierna("N", p["n"]), tronco, cuello_capa,
                 cabeza_capa, brazo("F", p["af"]), brazo("N", p["an"])]
    else:
        tronco = [("trazo", bezier((0.0, 0.0), medio, cuello, 16), W["tronco"], None),
                  ("disco", _suma(cuello, td, -0.05), W["tronco"] * 0.46, None)]
        capas = [brazo("F", p["af"]), pierna("F", p["f"]), tronco, cuello_capa,
                 cabeza_capa, pierna("N", p["n"]), brazo("N", p["an"])]
    return art, capas


def _caja(capas):
    """Rectángulo que ocupan los segmentos, con el grosor de cada trazo."""
    x0 = y0 = math.inf
    x1 = y1 = -math.inf
    for capa in capas:
        for tipo, *r in capa:
            if tipo == "trazo":
                puntos, ancho = r[0], r[1]
            else:
                puntos, ancho = [r[0]], 2 * r[1]
            for x, y in puntos:
                x0, y0 = min(x0, x - ancho / 2), min(y0, y - ancho / 2)
                x1, y1 = max(x1, x + ancho / 2), max(y1, y + ancho / 2)
    return x0, y0, x1, y1


def _trazar(li, capas, a, p, fantasma=False):
    """Dibuja el muñeco sobre su ancla: el lado lejano más fino y claro, y
    en naranja las extremidades resaltadas (hl: n, f, an, af). Con
    fantasma=True todo sale en claro (postura de partida)."""
    frente = p["view"] == "front"
    resaltadas = set(p["hl"])
    for capa in capas:
        for tipo, *r in capa:
            lado = r[-1]
            if fantasma:
                color, factor = TINTA_LEJOS, 0.92
            elif lado is None:
                color, factor = TINTA, 1.0
            else:
                cercano = frente or lado in ("N", "aN")
                color = _color(cercano, _RESALTE[lado] in resaltadas)
                factor = 1.0 if cercano else 0.84
            if tipo == "trazo":
                li.linea([a.u(q) for q in r[0]], a.s * r[1] * factor, color)
            else:
                li.disco(a.u(r[0]), a.s * r[1] * factor, color)


_RESALTE = {"N": "n", "F": "f", "aN": "an", "aF": "af"}


def _color(cercano, resaltada):
    if cercano:
        return ACENTO if resaltada else TINTA
    return ACENTO_LEJOS if resaltada else TINTA_LEJOS


class Ancla:
    """Una fase ya colocada: raíz (cadera) en px, línea de suelo, escala y
    sentido (+1 mira a la derecha). pt() convierte unidades medidas desde el
    suelo bajo la raíz; u() pasa una articulación de unidades a px."""

    def __init__(self, raiz, suelo_y, s, sign, art):
        self.raiz, self.g, self.s, self.sign, self.art_u = raiz, suelo_y, s, sign, art
        self.art = {k: self.u(v) for k, v in art.items()}

    def u(self, q):
        return (self.raiz[0] + self.sign * self.s * q[0], self.raiz[1] + self.s * q[1])

    def pt(self, ux, uy):
        return (self.raiz[0] + self.sign * self.s * ux, self.g - self.s * uy)

    def unidades(self, px):
        """Inverso de pt(): una posición en px, en unidades desde el suelo
        bajo la raíz (positivo, hacia delante y hacia arriba)."""
        return ((px[0] - self.raiz[0]) * self.sign / self.s, (self.g - px[1]) / self.s)


# ----------------------------------------------------------------------
# Aparatos y marcas que acompañan a una fase
# ----------------------------------------------------------------------
def _pared(li, a, ux, alto=1.0):
    x = a.pt(ux, 0)[0]
    li.rect(x - 16, a.g - a.s * alto, x, a.g, EQUIPO_CLARO, radio=4)
    li.linea([(x, a.g - a.s * alto), (x, a.g)], 6, EQUIPO)


def _poste(li, a, ux, alto=1.15):
    x = a.pt(ux, 0)[0]
    li.rect(x - 7, a.g - a.s * alto, x + 7, a.g, EQUIPO, radio=6)
    li.rect(x - 34, a.g - 7, x + 34, a.g + 5, EQUIPO, radio=4)


def _estera(li, a):
    li.rect(a.x0 - 36, a.g - 3, a.x1 + 36, a.g + 9, EQUIPO_CLARO, radio=6)


def _cajon(li, a, ux0, ux1, alto):
    x0, x1 = sorted((a.pt(ux0, 0)[0], a.pt(ux1, 0)[0]))
    li.rect(x0, a.g - a.s * alto, x1, a.g, EQUIPO_CLARO, radio=6, borde=EQUIPO, grosor=4)


def _banco_plano(li, a, ux0, ux1, alto):
    """Banco plano (tablero y dos pies) cuyo tablero queda a `alto` del suelo."""
    x0, x1 = sorted((a.pt(ux0, 0)[0], a.pt(ux1, 0)[0]))
    tablero = a.g - a.s * alto
    for x in (x0 + a.s * 0.07, x1 - a.s * 0.07):
        li.rect(x - 6, tablero, x + 6, a.g, EQUIPO)
    li.rect(x0, tablero, x1, tablero + a.s * 0.055, EQUIPO_CLARO, radio=6,
            borde=EQUIPO, grosor=4)


def _banda(li, a, ux, uy, manos, ancho=9, color=BANDA, articulaciones=None):
    anclaje = a.pt(ux, uy)
    for mano in manos:
        li.linea([anclaje, (articulaciones or a.art)[mano]], ancho, color)
    li.disco(anclaje, 13, EQUIPO)


def _disco(li, a, articulacion, radio=0.11, color=EQUIPO):
    """Disco de la barra visto de perfil, centrado en una articulación."""
    c = a.art[articulacion]
    li.disco(c, a.s * radio, color)
    li.anillo(c, a.s * radio * 0.72, EQUIPO_CLARO if color == EQUIPO else EQUIPO, 3)


def _desp(px, dx):
    return (px[0] + dx, px[1])


def _marca(li, a, articulacion, radio=17):
    """Aro naranja que señala una articulación (p. ej. el talón apoyado)."""
    li.anillo(a.art[articulacion], radio, ACENTO, 5)


# ----------------------------------------------------------------------
# La tarjeta
# ----------------------------------------------------------------------
def _preparar(escena):
    preparadas = []
    for pl in escena["paneles"]:
        art, capas = _extremos(pl["p"])
        d = dict(pl=pl, art=art, capas=capas, caja=_caja(capas))
        if pl.get("fantasma"):
            # postura de partida, dibujada en claro debajo de la de llegada
            d["fant_art"], d["fant_capas"] = _extremos(pl["fantasma"])
            x0, y0, x1, y1 = _caja(d["fant_capas"])
            cx0, cy0, cx1, cy1 = d["caja"]
            d["caja"] = (min(x0, cx0), min(y0, cy0), max(x1, cx1), max(y1, cy1))
        preparadas.append(d)
    return preparadas


def _lineas_claves(escena):
    """Renglones de las claves: (número de clave o None si es continuación, texto)."""
    lineas = []
    for i, clave in enumerate(escena["claves"]):
        for j, texto in enumerate(_envolver(clave, negrita(F_CLAVE), ANCHO - 2 * MARGEN - 66)):
            lineas.append((i + 1 if j == 0 else None, texto))
    return lineas


def zona_dibujo(escena):
    """Franja vertical (en px de diseño) que ocupa el dibujo de una tarjeta:
    de debajo del título hasta antes de las claves. La app la usa para la
    vista previa, que en pantallas bajas muestra solo esta parte."""
    return 120, ALTO - 76 - len(_lineas_claves(escena)) * ALTO_LINEA - 10


def dibujar_tarjeta(escena):
    img = Image.new("RGB", (ANCHO * SS, ALTO * SS), BLANCO)
    li = Lienzo(img)
    li.rect(0.5, 0.5, ANCHO - 0.5, ALTO - 0.5, BLANCO, radio=26, borde=GRIS_SUAVE, grosor=2)

    # --- título con el número del ejercicio y la zona ---
    li.disco((MARGEN + 27, 64), 27, TINTA)
    li.texto((MARGEN + 27, 64), escena["num"], negrita(27), BLANCO, ancla="mm")
    zona = escena["zona"]
    chip = li.largo(zona, negrita(F_ZONA)) + 30
    li.rect(ANCHO - MARGEN - chip, 44, ANCHO - MARGEN, 84, BLANCO, radio=20,
            borde=ACENTO, grosor=3)
    li.texto((ANCHO - MARGEN - chip / 2, 64), zona, negrita(F_ZONA), ACENTO, ancla="mm")
    tam = F_TITULO
    while tam > 34 and li.largo(escena["titulo"], negrita(tam)) > ANCHO - chip - 2 * MARGEN - 94:
        tam -= 3
    li.texto((MARGEN + 70, 64), escena["titulo"], negrita(tam), TINTA, ancla="lm")
    li.linea([(MARGEN, 112), (ANCHO - MARGEN, 112)], 2, GRIS_SUAVE)

    # --- claves numeradas, ancladas abajo (y la fuente debajo) ---
    lineas = _lineas_claves(escena)
    if len(lineas) > 4:
        print("AVISO %s: %d renglones de claves" % (escena["clave"], len(lineas)))
    tope_claves = ALTO - 76 - len(lineas) * ALTO_LINEA
    for k, (numero, texto) in enumerate(lineas):
        cy = tope_claves + k * ALTO_LINEA + ALTO_LINEA / 2
        if numero is not None:
            li.disco((MARGEN + 21, cy), 20, ACENTO)
            li.texto((MARGEN + 21, cy), str(numero), negrita(25), BLANCO, ancla="mm")
        li.texto((MARGEN + 54, cy), texto, negrita(F_CLAVE), TINTA, ancla="lm")
    li.texto((MARGEN, ALTO - 36), escena["fuente"], normal(F_FUENTE), GRIS_TEXTO, ancla="lm")

    # --- fases del ejercicio ---
    paneles = _preparar(escena)
    anclas, marcas = _colocar(escena, paneles, li, 126, tope_claves - 16)
    anclas_px = [a for a in anclas]

    for funcion in escena["flechas"]:
        f = funcion(anclas_px)
        flecha(li, **f)

    numerar = escena.get("numerar", True)
    for i, (a, pl) in enumerate(zip(anclas_px, escena["paneles"])):
        bx, by = marcas[i]
        numero = pl.get("numero", i + 1)   # la clave a la que corresponde la fase
        if numerar and numero:
            li.disco((bx, by), 23, ACENTO)
            li.texto((bx, by), str(numero), negrita(28), BLANCO, ancla="mm")
    return img


def _alto(fase):
    """Alto de una fase en unidades: del punto más alto al suelo, contando
    el apoyo elevado (suelo) y el vuelo (aire)."""
    p = fase["pl"]["p"]
    return fase["caja"][3] - fase["caja"][1] + p["suelo"] + p["aire"]


def _colocar(escena, paneles, li, y0, y1):
    """Coloca las fases: lado a lado o apiladas (ejercicios en el suelo).
    Dibuja suelo, aparatos y muñecos, y devuelve las anclas y dónde iría el
    numerillo de cada fase."""
    n = len(paneles)
    rotulos = any(pl["pl"].get("rotulo") for pl in paneles)
    alto_rotulo = 40 if rotulos else 0
    util = ANCHO - 2 * MARGEN
    apilado = escena.get("apilado", False)
    if apilado:
        disp_h, disp_w = (y1 - y0) / n - 70, util - 190
    else:
        disp_h, disp_w = y1 - 18 - alto_rotulo - y0 - 58, util / n - 30
    s = min([S_MAX] + [min(disp_w / (d["caja"][2] - d["caja"][0]),
                         disp_h / _alto(d)) for d in paneles])

    anclas, marcas = [], []
    for i, d in enumerate(paneles):
        pl, p = d["pl"], d["pl"]["p"]
        x0, y0c, x1, y1c = d["caja"]
        sign = -1 if p["flip"] else 1
        if apilado:
            alto_fase = (y1 - y0) / n
            suelo_y = y0 + alto_fase * (i + 1) - 18 - alto_rotulo
            centro = ANCHO / 2 - 80 + pl.get("mover", 0)
            marca = (MARGEN + 26, y0 + alto_fase * i + 28)
            if pl.get("rotulo"):
                li.texto((ANCHO - MARGEN, marca[1]), pl["rotulo"], negrita(F_ROTULO),
                         GRIS_TEXTO, ancla="rm")
        else:
            ancho_fase = util / n
            suelo_y = y1 - 18 - alto_rotulo
            centro = MARGEN + ancho_fase * (i + 0.5) + pl.get("mover", 0)
            marca = (centro - ancho_fase / 2 + 24, y0 + 26)
            if pl.get("rotulo"):
                li.texto((centro, suelo_y + 22), pl["rotulo"], negrita(F_ROTULO),
                         GRIS_TEXTO, ancla="mm")
        raiz = (centro - sign * s * (x0 + x1) / 2,
                suelo_y - s * (y1c + p["suelo"] + p["aire"]))
        a = Ancla(raiz, suelo_y, s, sign, d["art"])
        a.x0, a.x1 = raiz[0] + sign * s * x0, raiz[0] + sign * s * x1
        a.x0, a.x1 = min(a.x0, a.x1), max(a.x0, a.x1)
        a.fantasma = {k: a.u(v) for k, v in d.get("fant_art", {}).items()}
        if pl.get("estera"):
            _estera(li, a)
        if apilado:
            li.linea([(a.x0 - 46, suelo_y), (a.x1 + 46, suelo_y)], 3, GRIS_LINEA)
        elif i == 0:
            li.linea([(MARGEN, suelo_y), (ANCHO - MARGEN, suelo_y)], 3, GRIS_LINEA)
        if pl.get("detras"):
            pl["detras"](li, a)
        if "fant_art" in d:
            _trazar(li, d["fant_capas"], a, d["pl"]["fantasma"], fantasma=True)
        _trazar(li, d["capas"], a, p)
        if pl.get("delante"):
            pl["delante"](li, a)
        anclas.append(a)
        marcas.append(marca)
    return anclas, marcas


def _manos(*lados):
    return ["mano" + lado for lado in lados]


# ----------------------------------------------------------------------
# Las 27 tarjetas
# ----------------------------------------------------------------------
_ESC = []


def _e(**k):
    _ESC.append(k)


# --- 01 Movilidad de tobillo contra la pared -------------------------
def _ux(a, articulacion):
    """Posición adelantada (unidades) de una articulación respecto a la raíz."""
    return (a.art[articulacion][0] - a.raiz[0]) / (a.sign * a.s)


_pared_tobillo = lambda li, a: _pared(li, a, _ux(a, "puntaN") + 0.08)


def _flecha_tobillo(L):
    """Flecha sobre la rodilla: va de donde estaba en la fase 1 hasta la
    pared en la fase 2 (las dos fases se alinean por la punta del pie)."""
    a0, a1 = L[0], L[1]
    dedo0, dedo1 = a0.unidades(a0.art["puntaN"]), a1.unidades(a1.art["puntaN"])
    rodilla0, rodilla1 = a0.unidades(a0.art["rodillaN"]), a1.unidades(a1.art["rodillaN"])
    alto = rodilla1[1] + 0.1
    inicio = a1.pt(rodilla0[0] + dedo1[0] - dedo0[0], alto)
    fin = a1.pt(_ux(a1, "puntaN") + 0.09, alto)
    return _recta(inicio, fin)


_e(clave="01_tobillo", num="01", titulo="Movilidad de tobillo contra la pared", zona="MOVILIDAD",
   paneles=[
       dict(p=P(flip=True, t=3, n=(83, -3, 90), f=(-15, -90, -84), an=(55, 75), af=(-10, -5)),
            detras=_pared_tobillo, delante=lambda li, a: _marca(li, a, "tobilloN")),
       dict(p=P(flip=True, t=14, n=(75, -45, 90), f=(-32, -90, -84), an=(58, 78), af=(-12, -6)),
            detras=_pared_tobillo, delante=lambda li, a: _marca(li, a, "tobilloN")),
   ],
   flechas=[_flecha_tobillo],
   claves=["Media rodilla: pie a 10 cm de la pared, talón apoyado.",
           "Lleva la rodilla a la pared sin despegar el talón.",
           "Sostén 1 s y vuelve. 8 a 10 veces por lado."],
   fuente="Kim et al., 2015 (J Hum Kinet) · Dill et al., 2014 (J Athl Train)")

# --- 02 Círculos de cadera caminando ---------------------------------
# El archivo viejo cal_02_circulos_cadera.jpeg está marcado como solo lectura,
# así que esta lámina se guarda aparte y el catálogo apunta al nombre nuevo.
_mano_cadera_front = dict(an=(18, -38), af=(-18, 38))
_pies_cortos = dict(pieN=0.6, pieF=0.6)
_e(clave="02_circulos_cadera_caminando", num="02",
   titulo="Círculos de cadera caminando", zona="MOVILIDAD",
   paneles=[
       dict(p=P(view="front", n=(28, -2, 95), f=(0, 0, 95), hl=("n",),
                esc=dict(_pies_cortos, musloN=0.62), **_mano_cadera_front)),
       dict(p=P(view="front", n=(72, 8, 95), f=(0, 0, 95), hl=("n",), esc=_pies_cortos,
                **_mano_cadera_front), rotulo="CADERA FUERA"),
       dict(p=P(view="front", n=(72, 8, 95), f=(0, 0, 95), hl=("n",), esc=_pies_cortos,
                **_mano_cadera_front), numero=3),
       dict(p=P(view="front", n=(20, -2, 95), f=(0, 0, 95), hl=("n",),
                esc=dict(_pies_cortos, musloN=0.62), **_mano_cadera_front),
            rotulo="CADERA DENTRO", numero=3),
   ],
   flechas=[lambda L: _arco(L[0].art["rodillaN"], L[1].art["rodillaN"], -46),
            lambda L: _arco(L[2].art["rodillaN"], L[3].art["rodillaN"], 46)],
   claves=["Levanta una rodilla hacia delante, tronco quieto.",
           "Cadera fuera: gira la rodilla hacia fuera y apoya.",
           "Cadera dentro: rodilla de lado y gírala hacia delante.",
           "Pelvis quieta. 2 pasadas de cada una."],
   fuente="Manual FIFA 11+ (F-MARC), ejercicios 2 y 3 · Soligard et al., 2008 (BMJ)")

# --- 03 Zancada lateral ------------------------------------------------
def _alto_cadera(a):
    """Altura de la cadera (unidades) sobre el suelo."""
    return (a.g - a.raiz[1]) / a.s


_e(clave="03_zancada_lateral", num="03", titulo="Zancada lateral con movilidad", zona="MOVILIDAD",
   paneles=[
       dict(p=P(view="front", n=(24, 2, 90), f=(-24, -2, 90), esc=_pies_cortos),
            rotulo="PIES MUY SEPARADOS"),
       dict(p=P(view="front", t=-4, n=(55, -5, 90), f=(-41, -41, 90), an=(14, 18), af=(-14, -18),
                esc=_pies_cortos), rotulo="CADERA ATRÁS Y ABAJO"),
   ],
   # la cadera baja de la altura de pie a la de la zancada, junto a la pierna estirada
   flechas=[lambda L: _recta(L[1].pt(-0.42, _alto_cadera(L[0]) + 0.10),
                             L[1].pt(-0.42, _alto_cadera(L[1]) - 0.14), ancho=12),
            lambda L: _recta(L[1].pt(-0.5, _alto_cadera(L[1]) - 0.14),
                             L[1].pt(-0.5, _alto_cadera(L[0]) + 0.10), punteada=True, ancho=12)],
   claves=["De pie, pies muy separados y punta hacia fuera.",
           "Flexiona una rodilla llevando la cadera atrás y abajo.",
           "Pierna contraria estirada; vuelve y cambia de lado.",
           "Rodilla en línea con la punta. 6 a 8 por lado."],
   fuente="Delmore et al., 2014 (J Sport Rehabil) · Ayala et al., 2017 (PLoS One)")

# --- 04 Gato-camello ---------------------------------------------------
_e(clave="04_gato_camello", num="04", titulo="Gato-camello", zona="MOVILIDAD", apilado=True,
   paneles=[
       dict(p=P(t=85, curva=-0.075, cabeza=50, n=(0, -90, -86), f=(0, -92, -86), an=(-12, 55),
                af=(-10, 52)), rotulo="GATO: REDONDEA HACIA ARRIBA", numero=2),
       dict(p=P(t=95, curva=0.06, cabeza=-55, n=(0, -92, -86), f=(0, -90, -86), an=(-35, 40),
                af=(-33, 38)), rotulo="CAMELLO: ARQUEA SUAVEMENTE", numero=3),
   ],
   flechas=[lambda L: _arco(L[0].pt(-0.02, 0.5), L[0].pt(0.2, 0.5), 54),
            lambda L: _arco(L[1].pt(-0.02, 0.5), L[1].pt(0.2, 0.5), -54)],
   claves=["En cuadrupedia: manos bajo los hombros.",
           "Gato: redondea la columna arriba y barbilla al pecho.",
           "Camello: arquea suavemente y mira al frente.",
           "6 a 8 ciclos lentos."],
   fuente="McGill, Low Back Disorders (Human Kinetics) · Dewan et al., 2023")

# --- 05 Apertura torácica (open book) ---------------------------------
_e(clave="05_open_book", num="05", titulo="Apertura torácica en cuadrupedia («open book»)",
   zona="MOVILIDAD",
   paneles=[
       dict(p=P(view="front", n=(8, 74, 80), f=(-8, -74, -80), an=(28, -22), af=(-30, -14),
                hl=("an",), esc=dict(tronco=0.88, musloN=0.5, musloF=0.5, canaN=0.8, canaF=0.8,
                                     pieN=0.6, pieF=0.6)),
            rotulo="GIRA HACIA EL SUELO", numero=2),
       dict(p=P(view="front", n=(8, 74, 80), f=(-8, -74, -80), an=(148, -158), af=(-30, -14),
                hl=("an",), esc=dict(tronco=0.88, musloN=0.5, musloF=0.5, canaN=0.8, canaF=0.8,
                                     pieN=0.6, pieF=0.6)),
            rotulo="ABRE HACIA EL TECHO", numero=3),
   ],
   flechas=[lambda L: _arco(L[0].art["codoN"], L[1].art["codoN"], -70)],
   claves=["De rodillas sobre los talones, una mano en el suelo.",
           "Otra mano en la nuca: gira y lleva el codo al suelo.",
           "Abre el codo hacia el techo sin mover la pelvis.",
           "6 a 8 veces por lado."],
   fuente="Murofushi et al., 2024 (Acta Med Okayama) · Ayala et al., 2017")

# --- 06 Puente de glúteo ----------------------------------------------
_e(clave="06_puente_gluteo", num="06", titulo="Puente de glúteo", zona="ACTIVACIÓN", apilado=True,
   paneles=[
       dict(p=P(t=-90, n=(130, 26, 90), f=(127, 29, 90), an=(78, 84), af=(74, 80)),
            estera=True, rotulo="TUMBADO SUPINO, RODILLAS FLEXIONADAS"),
       dict(p=P(t=-128, cabeza=158, n=(85, -5, 90), f=(87, -3, 90), an=(80, 84), af=(76, 80)),
            estera=True, rotulo="ELEVA LA PELVIS"),
   ],
   flechas=[lambda L: _recta(L[1].pt(0.33, 0.25), L[1].pt(0.33, 0.43))],
   claves=["Tumbado supino, rodillas flexionadas.",
           "Empuja con los talones y eleva la pelvis.",
           "Línea rodillas-cadera-hombros; aprieta el glúteo arriba.",
           "Baja despacio. 12 a 15 repeticiones."],
   fuente="Jeffreys, 2007 (UKSCA) · Ayala et al., 2017 (PLoS One)")

# --- 07 Walkout --------------------------------------------------------
_e(clave="07_walkout", num="07", titulo="Walkout (caminar con las manos)", zona="MOVILIDAD",
   paneles=[
       dict(p=P(t=73, cabeza=10, n=(22, -30, 90), f=(20, -28, 90), an=(10, 10), af=(8, 8)),
            rotulo="MANOS AL SUELO"),
       dict(p=P(t=63, cabeza=0, n=(4, -4, 90), f=(2, -2, 90), an=(20, 20), af=(18, 18)),
            rotulo="CAMINA CON LAS MANOS"),
       dict(p=P(t=72, n=(-72, -72, 45), f=(-70, -70, 45), an=(0, 0), af=(2, 2)),
            rotulo="PLANCHA, SUJETA 2 s", numero=2),
   ],
   flechas=[lambda L: _recta(L[0].pt(0.34, 0.03), L[1].pt(-0.3, 0.03)),
            lambda L: _recta(L[1].pt(0.36, 0.03), L[2].pt(-0.34, 0.03))],
   claves=["De pie, flexiona el tronco y apoya las manos.",
           "Camina con las manos hasta la plancha y sostén 2 s.",
           "Vuelve caminando con las manos hasta estar de pie.",
           "Piernas casi estiradas y columna neutra. 4 a 6 veces."],
   fuente="McGill et al., 2009 (J Strength Cond Res) · Free Exercise DB (dominio público)")

# --- 08 Empuje con banda ----------------------------------------------
# Una sola figura: en claro la postura de partida con su banda, y encima la
# de llegada. Así hay un único anclaje detrás.
def _bandas_empuje(li, a):
    _banda(li, a, -0.9, 0.62, _manos("N", "F"), color=BANDA_CLARA, articulaciones=a.fantasma)
    _banda(li, a, -0.9, 0.62, _manos("N", "F"))


_e(clave="08_band_pressing", num="08", titulo="Empuje con banda", zona="ACTIVACIÓN", numerar=False,
   paneles=[
       dict(p=P(t=5, n=(10, -12, 90), f=(-8, -18, 92), an=(88, 90), af=(86, 92), hl=("an",)),
            fantasma=P(t=5, n=(10, -12, 90), f=(-8, -18, 92), an=(22, 86), af=(20, 88)),
            delante=_bandas_empuje, mover=140),
   ],
   flechas=[lambda L: _recta(L[0].fantasma["manoN"], L[0].art["manoN"])],
   claves=["De pie, banda anclada detrás a la altura del pecho.",
           "Empuja al frente extendiendo los codos.",
           "Vuelve lento sin perder la posición de los omóplatos.",
           "12 a 15 repeticiones."],
   fuente="McCrary et al., 2015 (Br J Sports Med) · Chen et al., 2022")

# --- 09 Remo con banda -------------------------------------------------
def _bandas_remo(li, a):
    _banda(li, a, 0.9, 0.7, _manos("N", "F"), color=BANDA_CLARA, articulaciones=a.fantasma)
    _banda(li, a, 0.9, 0.7, _manos("N", "F"))


_e(clave="09_band_rows", num="09", titulo="Remo con banda", zona="ACTIVACIÓN", numerar=False,
   paneles=[
       dict(p=P(flip=True, t=14, n=(22, -20, 90), f=(18, -16, 90), an=(-25, 70), af=(-23, 72),
                hl=("an", "af")),
            fantasma=P(flip=True, t=14, n=(22, -20, 90), f=(18, -16, 90), an=(95, 95), af=(93, 93)),
            delante=_bandas_remo, mover=140),
   ],
   flechas=[lambda L: _recta(L[0].fantasma["manoN"], L[0].art["manoN"])],
   claves=["De frente al anclaje, banda a la altura del pecho.",
           "Tira hacia el tronco llevando el codo pegado al cuerpo.",
           "Aprieta los omóplatos y vuelve lento. 12 a 15 repeticiones."],
   fuente="McCrary et al., 2015 (Br J Sports Med) · Chen et al., 2022")

# --- 10 Plancha lateral ------------------------------------------------
_e(clave="10_plancha_lateral", num="10", titulo="Plancha lateral", zona="ACTIVACIÓN", apilado=True,
   paneles=[
       dict(p=P(t=-90, n=(88, 86, 108), f=(86, 84, 108), an=(72, 62), af=(-62, -92)),
            estera=True, rotulo="DE LADO SOBRE EL ANTEBRAZO"),
       dict(p=P(t=-72, n=(68, 66, 104), f=(66, 64, 104), an=(58, 50), af=(-12, -90)),
            estera=True, rotulo="ELEVA LA CADERA"),
   ],
   flechas=[lambda L: _recta(L[1].pt(0.02, 0.1), L[1].pt(0.02, 0.42))],
   claves=["De lado sobre el antebrazo, codo bajo el hombro.",
           "Eleva la cadera en línea del hombro al pie.",
           "No dejes caer la pelvis; cuello alineado.",
           "Mantén 20 a 30 segundos por lado."],
   fuente="Manual FIFA 11+ (F-MARC), banca lateral")

# --- 11 Rotación externa con banda ------------------------------------
def _bandas_rotacion(li, a):
    _banda(li, a, -0.85, 0.6, _manos("F"), color=BANDA_CLARA, articulaciones=a.fantasma)
    _banda(li, a, -0.85, 0.6, _manos("F"))


def _flecha_rotacion(L):
    """Giro del antebrazo: de pegado al vientre (fantasma) a hacia fuera. La
    flecha pasa por debajo de los antebrazos para no confundirse con el brazo."""
    a = L[0]
    i0, i1 = a.fantasma["manoF"], a.art["manoF"]
    return _arco((i0[0], i0[1] + 40), (i1[0] + 4, i1[1] + 56), 46, ancho=14)


_e(clave="11_rotacion_externa", num="11", titulo="Rotación externa con banda", zona="ACTIVACIÓN",
   numerar=False,
   paneles=[
       dict(p=P(view="front", n=(6, 2, 90), f=(-6, -2, 90), af=(-10, -96), hl=("af",), esc=_pies_cortos),
            fantasma=P(view="front", n=(6, 2, 90), f=(-6, -2, 90), af=(-10, 78), esc=_pies_cortos),
            delante=_bandas_rotacion, mover=120),
   ],
   flechas=[_flecha_rotacion],
   claves=["Banda a la altura del codo, flexionado a 90° y pegado.",
           "Gira el antebrazo hacia fuera sin separar el codo.",
           "Vuelve lento. 12 a 15 repeticiones por lado."],
   fuente="McCrary et al., 2015 (Br J Sports Med) · Chen et al., 2022")

# --- 12 Saltos al cajón ------------------------------------------------
_cajon_sube = lambda li, a: _cajon(li, a, 0.05, 0.5, 0.2)
_cajon_encima = lambda li, a: _cajon(li, a, -0.16, 0.3, 0.2)
_e(clave="12_box_jumps", num="12", titulo="Saltos al cajón", zona="ACTIVACIÓN NEURAL",
   paneles=[
       dict(p=P(t=16, n=(22, -25, 90), f=(20, -23, 90), an=(-38, -42), af=(-36, -40)),
            rotulo="FLEXIONA", numero=2),
       dict(p=P(t=20, n=(50, -20, 85), f=(48, -18, 85), an=(118, 130), af=(116, 128), suelo=0.2),
            detras=_cajon_sube, rotulo="ATERRIZA SUAVE", numero=3),
       dict(p=P(t=0, n=(0, 0, 90), f=(0, 0, 90), suelo=0.2), detras=_cajon_encima,
            rotulo="BAJA CAMINANDO", numero=4),
   ],
   flechas=[lambda L: _arco(L[0].pt(0.0, 1.0), L[1].pt(-0.1, 1.18), 70),
            lambda L: _arco(L[2].pt(0.34, 0.2), L[2].pt(0.44, 0.0), -24, punteada=True)],
   claves=["Frente a un cajón bajo, pies a la anchura de la cadera.",
           "Flexiona y salta al cajón con los brazos hacia delante.",
           "Aterriza suave, rodillas alineadas con las puntas.",
           "Baja caminando. 2 series de 6 saltos."],
   fuente="Ayala et al., 2017 (PLoS One) · Creekmur et al., 2017 · Turner et al., 2015")

# --- 13 Peso muerto rumano con barra vacía ----------------------------
_e(clave="13_rdl", num="13", titulo="Peso muerto rumano con barra vacía",
   zona="ESPECÍFICO CON BARRA",
   paneles=[
       dict(p=P(t=0, n=(2, -2, 90), f=(0, 0, 90), an=(6, 6), af=(4, 4)),
            delante=lambda li, a: _disco(li, a, "manoN", 0.1), rotulo="BARRA EN LAS MANOS"),
       dict(p=P(t=56, cabeza=-30, n=(16, -16, 90), f=(14, -14, 90), an=(2, 2), af=(0, 0)),
            delante=lambda li, a: _disco(li, a, "manoN", 0.1), rotulo="CADERA ATRÁS", numero=2),
   ],
   flechas=[lambda L: _arco(L[0].pt(-0.08, 0.5), L[1].pt(-0.2, 0.42), -44)],
   claves=["Barra vacía a la anchura de los hombros.",
           "Cadera atrás, espalda recta y rodillas semiflexionadas.",
           "Baja la barra por los muslos hasta pasar las rodillas.",
           "2 series de 6 a 8 repeticiones."],
   fuente="Ribeiro et al., 2020 (Int J Environ Res Public Health)")

# --- 14 Sentadilla con barra vacía ------------------------------------
def _disco_hombro(li, a):
    h = a.art_u["hombroN"]
    c = a.u((h[0] - 0.04, h[1] + 0.01))
    li.disco(c, a.s * 0.12, EQUIPO)
    li.anillo(c, a.s * 0.086, EQUIPO_CLARO, 3)


_e(clave="14_sentadilla", num="14", titulo="Sentadilla con barra vacía", zona="ESPECÍFICO CON BARRA",
   paneles=[
       dict(p=P(t=0, n=(2, -2, 90), f=(0, 0, 90), an=(-28, 166), af=(-26, 164)),
            delante=_disco_hombro, rotulo="BARRA SOBRE LA ESPALDA"),
       dict(p=P(t=34, n=(70, -14, 90), f=(68, -12, 90), an=(-28, 166), af=(-26, 164)),
            delante=_disco_hombro, rotulo="CADERA ATRÁS Y ABAJO"),
   ],
   flechas=[lambda L: _arco(L[0].pt(-0.1, 0.45), L[1].pt(-0.26, 0.3), -40)],
   claves=["Barra en la espalda alta, pies a la anchura de hombros.",
           "Flexiona cadera, rodillas y tobillos, talones apoyados.",
           "Espalda recta y rodillas hacia las puntas.",
           "Sube empujando el suelo. 2 series de 6 a 8."],
   fuente="Ribeiro et al., 2020 · Free Exercise DB (dominio público)")

# --- 15 Press banca con barra vacía -----------------------------------
# Figura única con la barra arriba (oscuro) y, en claro, bajada al pecho.
_banco = lambda li, a: _banco_plano(li, a, -0.46, 0.04, 0.25)
_supino = dict(t=-90, n=(75, -6, 90), f=(73, -4, 90))


def _discos_banca(li, a):
    c = a.fantasma["manoN"]
    li.disco(c, a.s * 0.09, EQUIPO_CLARO)
    li.anillo(c, a.s * 0.065, EQUIPO, 3)
    _disco(li, a, "manoN", 0.09)


_e(clave="15_banca", num="15", titulo="Press banca con barra vacía", zona="ESPECÍFICO CON BARRA",
   numerar=False,
   paneles=[
       dict(p=P(an=(176, 176), af=(173, 173), **_supino),
            fantasma=P(an=(-18, 170), af=(-20, 168), **_supino),
            detras=_banco, delante=_discos_banca,
            rotulo="BAJA CON CONTROL Y EMPUJA HASTA EXTENDER"),
   ],
   flechas=[lambda L: _recta(_desp(L[0].art["manoN"], 44), _desp(L[0].fantasma["manoN"], 44),
                            ancho=12),
            lambda L: _recta(_desp(L[0].fantasma["manoN"], -44),
                             _desp(L[0].art["manoN"], -44), punteada=True, ancho=12)],
   claves=["En el banco, omóplatos retraídos y pies en el suelo.",
           "Baja la barra con control hasta el pecho.",
           "Empuja hasta extender los codos, a unos 45° del tronco.",
           "2 series de 6 a 8 repeticiones."],
   fuente="Ribeiro et al., 2020 · McCrary et al., 2015")

# --- 16 Trote suave en el sitio ---------------------------------------
_e(clave="16_trote", num="16", titulo="Trote suave en el sitio", zona="DINÁMICO", numerar=False,
   paneles=[
       dict(p=P(t=4, n=(84, -6, 118), f=(-26, -66, 64), an=(58, 122), af=(-44, -112))),
       dict(p=P(t=4, n=(18, -30, 100), f=(-8, -8, 90), an=(20, 80), af=(-5, -50))),
       dict(p=P(t=4, n=(-10, -10, 92), f=(80, -4, 118), an=(-5, -55), af=(55, 120))),
   ],
   flechas=[lambda L: _arco(L[0].pt(0.28, 0.5), L[1].pt(-0.12, 0.34), 36),
            lambda L: _arco(L[1].pt(0.1, 0.34), L[2].pt(-0.3, 0.5), 36)],
   claves=["De pie, tronco erguido y hombros relajados.",
           "Trota sin desplazarte, apoyando la planta por delante.",
           "Brazos relajados al ritmo de las piernas.",
           "1 a 2 minutos a un ritmo suave."],
   fuente="Manual FIFA 11+ (F-MARC) · PEP (Santa Monica) · Sople y Wilcox, 2025")

# --- 17 Saltos de tijera ----------------------------------------------
_e(clave="17_tijeras", num="17", titulo="Saltos de tijera", zona="DINÁMICO",
   paneles=[
       dict(p=P(view="front", n=(4, 2, 90), f=(-4, -2, 90), esc=_pies_cortos),
            rotulo="PIES JUNTOS"),
       dict(p=P(view="front", n=(30, 30, 90), f=(-30, -30, 90), an=(150, 150), af=(-150, -150),
                esc=_pies_cortos, aire=0.03), rotulo="ABRE Y SUBE LOS BRAZOS"),
   ],
   flechas=[lambda L: _recta(L[1].pt(0.38, 0.07), L[1].pt(0.56, 0.03)),
            lambda L: _recta(L[1].pt(-0.38, 0.07), L[1].pt(-0.56, 0.03)),
            lambda L: _recta(L[1].pt(0.33, 0.72), L[1].pt(0.43, 0.9)),
            lambda L: _recta(L[1].pt(-0.33, 0.72), L[1].pt(-0.43, 0.9))],
   claves=["De pie, pies juntos y brazos a los lados.",
           "Salta abriendo los pies y sube los brazos arriba.",
           "Salta de nuevo para volver a juntar los pies.",
           "Cae suave sobre las puntas, a un ritmo constante."],
   fuente="Sople y Wilcox, 2025 · Free Exercise DB (dominio público)")

# --- 18 Rodillas altas -------------------------------------------------
_e(clave="18_rodillas_altas", num="18", titulo="Rodillas altas", zona="DINÁMICO",
   paneles=[
       dict(p=P(t=5, n=(52, -22, 110), f=(-14, -30, 95), an=(48, 112), af=(-30, -96), hl=("n",)),
            rotulo="LA RODILLA SUBE", numero=2),
       dict(p=P(t=5, n=(94, -4, 118), f=(-24, -62, 62), an=(60, 126), af=(-42, -108), hl=("n",)),
            rotulo="A LA ALTURA DE LA CADERA", numero=2),
   ],
   flechas=[lambda L: _recta(L[0].pt(0.35, 0.2), L[0].pt(0.35, 0.52))],
   claves=["De pie, tronco erguido.",
           "Levanta cada rodilla a la altura de la cadera.",
           "Apoya con la planta y bombea los brazos.",
           "2 pasadas de 10 a 20 m, o 30 a 45 s en el sitio."],
   fuente="Ayala et al., 2017 (PLoS One) · Sople y Wilcox, 2025")

# --- 19 Talones al glúteo ----------------------------------------------
_e(clave="19_talones_gluteo", num="19", titulo="Talones al glúteo", zona="DINÁMICO",
   paneles=[
       dict(p=P(t=4, n=(-6, -72, 150), f=(-10, -6, 92), an=(40, 104), af=(-20, -86), hl=("n",)),
            rotulo="EL TALÓN SUBE", numero=2),
       dict(p=P(t=4, n=(-4, -150, -160), f=(-10, -6, 92), an=(46, 112), af=(-26, -92), hl=("n",)),
            rotulo="TALÓN AL GLÚTEO", numero=2),
   ],
   # el talón sube, detrás de la pierna, hasta la altura del glúteo
   flechas=[lambda L: _recta(L[0].pt(-0.33, 0.06), L[0].pt(-0.33, _alto_cadera(L[0]) + 0.02),
                            ancho=12)],
   claves=["De pie, tronco erguido.",
           "Talón al glúteo, con la rodilla apuntando al suelo.",
           "Da pasos cortos y apoya con la planta.",
           "2 pasadas de 10 a 20 m, o 30 a 45 s en el sitio."],
   fuente="Ayala et al., 2017 (PLoS One)")

# --- 20 Paso lateral ---------------------------------------------------
_e(clave="20_paso_lateral", num="20", titulo="Paso lateral", zona="DINÁMICO",
   paneles=[
       dict(p=P(view="front", t=4, n=(22, -16, 90), f=(-22, 16, 90), an=(16, 26), af=(-16, -26),
                esc=_pies_cortos), rotulo="POSTURA ATLÉTICA"),
       dict(p=P(view="front", t=4, n=(40, 34, 90), f=(14, 22, 90), an=(16, 26), af=(-16, -26),
                esc=_pies_cortos), rotulo="EMPUJA CON LA PIERNA DE ATRÁS", numero=3),
   ],
   flechas=[lambda L: _recta(L[0].pt(0.26, 0.25), L[1].pt(-0.36, 0.25)),
            lambda L: _recta(L[1].pt(-0.36, 0.11), L[0].pt(0.26, 0.11), punteada=True)],
   claves=["Postura atlética: rodillas y cadera algo flexionadas.",
           "Da pasos laterales sin cruzar los pies.",
           "Empuja con el pie de atrás, sin dejar caer la rodilla.",
           "2 pasadas de 10 a 15 m, de ida y vuelta."],
   fuente="Ayala et al., 2017 (PLoS One) · PEP (Santa Monica Sports Medicine)")

# --- 21 Carrera hacia atrás -------------------------------------------
_e(clave="21_carrera_atras", num="21", titulo="Carrera hacia atrás", zona="DINÁMICO",
   paneles=[
       dict(p=P(t=2, n=(-36, -40, -32), f=(18, -70, 60), an=(30, 86), af=(-20, -76)),
            rotulo="MIRA HACIA DELANTE"),
       dict(p=P(t=2, n=(14, -60, 60), f=(-38, -42, -30), an=(-18, -70), af=(28, 84)),
            rotulo="AVANZAS HACIA ATRÁS"),
   ],
   flechas=[lambda L: _recta(L[1].pt(0.3, 1.1), L[0].pt(-0.3, 1.1), ancho=12)],
   claves=["Despeja el pasillo y mira por encima del hombro.",
           "Corre hacia atrás despacio y con pasos cortos.",
           "Apoya la punta o la planta, sin bloquear las rodillas.",
           "2 pasadas de unos 10 m."],
   fuente="PEP (Santa Monica Sports Medicine) · Manual FIFA 11+ (F-MARC)")

# --- 22 Círculos de brazos --------------------------------------------
_brazos_cruz = dict(an=(92, 92), af=(-92, -92))
_e(clave="22_circulos_brazos", num="22", titulo="Círculos de brazos", zona="DINÁMICO", numerar=False,
   paneles=[
       dict(p=P(view="front", n=(6, 2, 90), f=(-6, -2, 90), hl=("an", "af"), esc=_pies_cortos, **_brazos_cruz),
            rotulo="HACIA ADELANTE · 10 s"),
       dict(p=P(view="front", n=(6, 2, 90), f=(-6, -2, 90), hl=("an", "af"), esc=_pies_cortos, **_brazos_cruz),
            rotulo="HACIA ATRÁS · 10 s"),
   ],
   flechas=[lambda L: _circulo(L[0].art["manoN"], 40, 110, -110),
            lambda L: _circulo(L[0].art["manoF"], 40, 70, 290),
            lambda L: _circulo(L[1].art["manoN"], 40, -70, 250),
            lambda L: _circulo(L[1].art["manoF"], 40, 110, -110)],
   claves=["De pie, brazos en cruz a la altura de los hombros.",
           "Círculos pequeños hacia delante durante 10 segundos.",
           "Después hacia atrás otros 10; luego más grandes.",
           "Hombros relajados y respiración normal."],
   fuente="Ayala et al., 2017 · Sople y Wilcox, 2025 · Free Exercise DB (dominio público)")

# --- 23 Balanceos de pierna -------------------------------------------
_poste_balanceo = lambda li, a: _poste(li, a, -0.36)
_e(clave="23_balanceo_pierna", num="23", titulo="Balanceos de pierna", zona="DINÁMICO",
   paneles=[
       dict(p=P(t=-4, n=(82, 84, 100), f=(3, -3, 90), an=(-8, -4), af=(-75, -78), hl=("n",)),
            detras=_poste_balanceo, rotulo="ADELANTE", numero=2),
       dict(p=P(t=8, n=(-44, -46, 60), f=(3, -3, 90), an=(10, 6), af=(-75, -78), hl=("n",)),
            detras=_poste_balanceo, rotulo="ATRÁS", numero=2),
   ],
   flechas=[lambda L: _arco(L[1].pt(-0.34, 0.14), L[1].pt(0.3, 0.4), -50)],
   claves=["De pie junto a una pared o máquina, una mano apoyada.",
           "Balancea la pierna libre adelante y atrás, sin doblarla.",
           "Después de lado a lado, sin arquear la zona lumbar.",
           "10 repeticiones por pierna y sentido."],
   fuente="Ayala et al., 2017 (PLoS One) · Sople y Wilcox, 2025")

# --- 24 Caminata de araña ---------------------------------------------
_araña = dict(t=92, cabeza=-30, an=(0, 0), af=(-3, -3))
_e(clave="24_arana", num="24", titulo="Caminata de araña", zona="MOVILIDAD",
   paneles=[
       dict(p=P(n=(60, -12, 90), f=(-60, -60, -35), **_araña), rotulo="PIE JUNTO A LA MANO"),
       dict(p=P(n=(-60, -60, -35), f=(60, -12, 90), **_araña), rotulo="PASO CON LAS MANOS"),
   ],
   flechas=[lambda L: _recta(L[0].pt(0.3, 0.04), L[1].pt(-0.3, 0.04))],
   claves=["De pie, baja las manos al suelo.",
           "Avanza un pie hasta la mano, con la cadera baja.",
           "Da un paso con las manos y repite con la otra pierna.",
           "Pierna de atrás estirada. 1 pasada de 10 a 20 m."],
   fuente="Ayala et al., 2017 (PLoS One)")

# --- 25 Zancada caminando ---------------------------------------------
_mano_cadera = dict(an=(-22, 58), af=(-20, 55))
_e(clave="25_zancada_caminando", num="25", titulo="Zancada caminando", zona="MOVILIDAD",
   paneles=[
       dict(p=P(n=(45, -5, 90), f=(-55, 25, 60), **_mano_cadera), rotulo="RODILLA DELANTE A 90°",
            numero=2),
       dict(p=P(n=(-55, 25, 60), f=(45, -5, 90), **_mano_cadera), rotulo="AVANZA", numero=2),
   ],
   flechas=[lambda L: _recta(L[0].pt(0.34, 0.26), L[1].pt(-0.34, 0.26))],
   claves=["De pie, pies a la anchura de la cadera.",
           "Da un paso largo flexionando ambas rodillas.",
           "Rodilla de delante a 90°, sin pasar de la punta.",
           "Tronco recto. 2 series de 10 zancadas por pierna."],
   fuente="Manual FIFA 11+ (F-MARC) · PEP (Santa Monica) · Sople y Wilcox, 2025")

# --- 26 Sentadilla con elevación de talones ---------------------------
_e(clave="26_sentadilla_talones", num="26", titulo="Sentadilla con elevación de talones",
   zona="MOVILIDAD",
   paneles=[
       dict(p=P(**_mano_cadera), rotulo="DE PIE"),
       dict(p=P(t=32, n=(75, -12, 90), f=(73, -10, 90), **_mano_cadera), rotulo="FLEXIONA A 90°"),
       dict(p=P(t=0, n=(0, 0, 38), f=(0, 0, 38), hl=("n", "f"), **_mano_cadera),
            rotulo="SUBE Y PONTE DE PUNTAS"),
   ],
   flechas=[lambda L: _arco(L[0].pt(-0.06, 0.5), L[1].pt(-0.24, 0.34), -34),
            lambda L: _arco(L[1].pt(0.12, 0.56), L[2].pt(0.04, 0.86), 34)],
   claves=["De pie, manos en la cadera y pies a la anchura de la cadera.",
           "Flexiona cadera, rodillas y tobillos a la vez hasta 90°.",
           "Sube y, al estar de pie, elévate sobre las puntas.",
           "Baja despacio. 2 series de 30 segundos."],
   fuente="Manual FIFA 11+ (F-MARC), sentadilla con elevación de talones")

# --- 27 Salto vertical -------------------------------------------------
_e(clave="27_salto_vertical", num="27", titulo="Salto vertical", zona="ACTIVACIÓN NEURAL",
   paneles=[
       dict(p=P(t=32, n=(75, -12, 90), f=(73, -10, 90), **_mano_cadera), rotulo="FLEXIONA Y SUJETA 1 s"),
       dict(p=P(t=0, n=(2, 2, 14), f=(-2, 0, 12), aire=0.26, **_mano_cadera), rotulo="SALTA ESTIRADO"),
       dict(p=P(t=14, n=(40, -36, 62), f=(38, -34, 62), **_mano_cadera), rotulo="ATERRIZA SUAVE"),
   ],
   flechas=[lambda L: _arco(L[0].pt(0.3, 0.8), L[1].pt(-0.14, 1.3), 44),
            lambda L: _arco(L[1].pt(0.14, 1.28), L[2].pt(-0.3, 0.72), 44)],
   claves=["Flexiona hasta 90° y sostén 1 segundo.",
           "Salta lo más alto posible con el cuerpo estirado.",
           "Aterriza suave sobre las puntas y amortigua.",
           "Importa el aterrizaje, no la altura. 2 series de 30 s."],
   fuente="Manual FIFA 11+ (F-MARC) · Ayala et al., 2017 (PLoS One)")


# ----------------------------------------------------------------------
# Guardar
# ----------------------------------------------------------------------
def guardar(img, ruta, intentos=5):
    """Guarda la tarjeta. Si Windows la tiene ocupada un instante (antivirus,
    miniaturas del Explorador) reintenta; el atributo de solo lectura sí es
    definitivo y se informa sin cortar el resto."""
    final = img.resize((ANCHO * 2, ALTO * 2), Image.Resampling.LANCZOS)
    for i in range(intentos):
        try:
            final.save(ruta, "JPEG", quality=90, subsampling=0, optimize=True)
            return
        except PermissionError:
            if i == intentos - 1:
                raise
            time.sleep(1.0)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Dibuja las ilustraciones del calentamiento.")
    parser.add_argument("--dir", default=os.path.join("assets", "rutinas", "calentamiento"),
                        help="carpeta de destino (por defecto, la de la app)")
    parser.add_argument("--solo", nargs="*", default=None,
                        help="claves de las tarjetas a dibujar (p. ej. 04_gato_camello)")
    parser.add_argument("--hoja", default=None, help="guarda además una hoja resumen")
    args = parser.parse_args(argv)

    escenas = [e for e in _ESC if not args.solo or e["clave"] in args.solo]
    perdidas = set(args.solo or ()) - {e["clave"] for e in _ESC}
    if perdidas:
        parser.error("no hay tarjeta para: " + ", ".join(sorted(perdidas)))
    os.makedirs(args.dir, exist_ok=True)

    # dónde está el dibujo dentro de cada lámina (la app lo usa para la
    # vista previa); se guarda junto a las imágenes, también con --solo
    ruta_zonas = os.path.join(args.dir, "laminas.json")
    zonas = {}
    if os.path.exists(ruta_zonas):
        try:
            with open(ruta_zonas, encoding="utf-8") as fh:
                zonas = json.load(fh)
        except Exception:
            zonas = {}

    hoja = []
    fallidas = []
    for escena in escenas:
        img = dibujar_tarjeta(escena)
        ruta = os.path.join(args.dir, "cal_%s.jpeg" % escena["clave"])
        try:
            guardar(img, ruta)
        except PermissionError:
            fallidas.append(os.path.basename(ruta))
            print("NO GUARDADA (solo lectura o en uso):", os.path.basename(ruta))
            continue
        arriba, abajo = zona_dibujo(escena)
        zonas[escena["clave"]] = [round(arriba / ALTO, 4), round(abajo / ALTO, 4)]
        if args.hoja:
            hoja.append(img.resize((ANCHO // 3, ALTO // 3), Image.Resampling.LANCZOS))
        print("ok ", os.path.normpath(ruta))

    if zonas:
        with open(ruta_zonas, "w", encoding="utf-8") as fh:
            json.dump(zonas, fh, indent=1, sort_keys=True)
            fh.write("\n")

    if args.hoja:
        columnas = 4
        filas = -(-len(hoja) // columnas)
        ancho, alto = ANCHO // 3, ALTO // 3
        resumen = Image.new("RGB", (columnas * ancho, max(1, filas) * alto), BLANCO)
        for i, mini in enumerate(hoja):
            resumen.paste(mini, ((i % columnas) * ancho, (i // columnas) * alto))
        resumen.save(args.hoja, "JPEG", quality=88)
        print("hoja:", os.path.normpath(args.hoja))
    return 1 if fallidas else 0


if __name__ == "__main__":
    sys.exit(main())
