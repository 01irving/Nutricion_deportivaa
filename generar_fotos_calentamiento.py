# -*- coding: utf-8 -*-
"""Dibuja las tarjetas de calentamiento que usan fotos de Free Exercise DB.

Mismo marco que las láminas dibujadas (generar_imagenes_calentamiento.py):
número, título, pastilla de zona, claves numeradas y fuente al pie. En el
centro, en vez de muñecos, las dos fases del ejercicio en fotografía, con
una flecha naranja entre ellas.

    python generar_fotos_calentamiento.py            # escribe en assets
    python generar_fotos_calentamiento.py --dir DIR  # vista previa
    python generar_fotos_calentamiento.py --solo 28_dead_bug
"""
import argparse
import json
import os
import sys
import time

from PIL import Image, ImageDraw, ImageFont

ANCHO, ALTO = 1280, 1067
SS = 4
MARGEN = 46

TINTA = (46, 55, 68)
ACENTO = (255, 109, 0)
GRIS_TEXTO = (105, 114, 124)
BLANCO = (255, 255, 255)
GRIS_SUAVE = (228, 231, 235)
GRIS_BORDE = (184, 191, 200)

F_TITULO, F_ZONA, F_CLAVE, F_FUENTE = 58, 26, 36, 27
ALTO_LINEA = 54

# franja vertical (px de diseño) que ocupa el dibujo: debajo del título y
# encima de cuatro renglones de claves y la fuente (igual que las láminas
# dibujadas; la app lo usa para la vista previa)
TOPE_DIBUJO = 126
BASE_DIBUJO = ALTO - 76 - 4 * ALTO_LINEA - 10


def fuente(nombre, tam):
    ruta = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", nombre)
    return ImageFont.truetype(ruta, max(8, int(round(tam * SS))))


def negrita(tam):
    return fuente("segoeuib.ttf", tam)


def normal(tam):
    return fuente("segoeui.ttf", tam)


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


def guardar(img, ruta, intentos=5):
    """Guarda la tarjeta al doble (2560 x 2134), como las láminas dibujadas."""
    final = img.resize((ANCHO * 2, ALTO * 2), Image.Resampling.LANCZOS)
    for i in range(intentos):
        try:
            final.save(ruta, "JPEG", quality=90, subsampling=0, optimize=True)
            return
        except PermissionError:
            if i == intentos - 1:
                raise
            time.sleep(1.0)


_ESC = []


def _e(**k):
    _ESC.append(k)


def _flecha(li, x0, y0, x1, y1, color=ACENTO, grosor=14, punta=30):
    """Flecha recta gruesa con extremos redondeados."""
    import math
    li.linea([(x0, y0), (x1, y1)], grosor, color)
    ang = math.atan2(y1 - y0, x1 - x0)
    for signo in (-1, 1):
        a = ang + signo * math.radians(150)
        li.linea([(x1, y1), (x1 + punta * math.cos(a), y1 + punta * math.sin(a))], grosor, color)
    r = grosor / 2
    li.disco((x0, y0), r, color)
    li.disco((x1, y1), r, color)


class Lienzo:
    """ImageDraw que trabaja en px de diseño y escala por SS al dibujar."""

    def __init__(self, img):
        self.d = ImageDraw.Draw(img)

    @staticmethod
    def _b(box):
        return [v * SS for v in box]

    @staticmethod
    def _p(p):
        return (p[0] * SS, p[1] * SS)

    def texto(self, pos, txt, fuente_, color, ancla="la"):
        self.d.text(self._p(pos), txt, font=fuente_, fill=color, anchor=ancla)

    def largo(self, txt, fuente_):
        return self.d.textlength(txt, font=fuente_) / SS

    def disco(self, centro, radio, color):
        x, y = centro
        self.d.ellipse(self._b([x - radio, y - radio, x + radio, y + radio]), fill=color)

    def rect(self, box, color, radio=0, borde=None, grosor=1):
        self.d.rounded_rectangle(self._b(box), radius=radio * SS,
                                 fill=color, outline=borde, width=grosor * SS)

    def linea(self, pts, ancho, color):
        self.d.line([self._p(p) for p in pts], fill=color, width=max(1, int(round(ancho * SS))))


def dibujar_tarjeta(escena, fotos):
    img = Image.new("RGB", (ANCHO * SS, ALTO * SS), BLANCO)
    li = Lienzo(img)
    li.rect([0.5, 0.5, ANCHO - 0.5, ALTO - 0.5], BLANCO, radio=26, borde=GRIS_SUAVE, grosor=2)

    # --- título con el número del ejercicio y la zona ---
    li.disco((MARGEN + 27, 64), 27, TINTA)
    li.texto((MARGEN + 27, 64), escena["num"], negrita(27), BLANCO, ancla="mm")
    zona = escena["zona"]
    chip = li.largo(zona, negrita(F_ZONA)) + 30
    li.rect([ANCHO - MARGEN - chip, 44, ANCHO - MARGEN, 84], BLANCO, radio=20,
            borde=ACENTO, grosor=3)
    li.texto((ANCHO - MARGEN - chip / 2, 64), zona, negrita(F_ZONA), ACENTO, ancla="mm")
    tam = F_TITULO
    while tam > 34 and li.largo(escena["titulo"], negrita(tam)) > ANCHO - chip - 2 * MARGEN - 94:
        tam -= 3
    li.texto((MARGEN + 70, 64), escena["titulo"], negrita(tam), TINTA, ancla="lm")
    li.linea([(MARGEN, 112), (ANCHO - MARGEN, 112)], 2, GRIS_SUAVE)

    # --- claves numeradas, ancladas abajo (y la fuente debajo) ---
    lineas = []
    for numero, texto in escena["claves"]:
        for k, trozo in enumerate(_envolver(texto, negrita(F_CLAVE), ANCHO - 2 * MARGEN - 60)):
            lineas.append((numero if k == 0 else None, trozo))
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

    # --- fases del ejercicio en fotografía, lado a lado ---
    y0, y1 = TOPE_DIBUJO, tope_claves - 16
    util = ANCHO - 2 * MARGEN
    hueco = 36
    ancho_fase = (util - hueco) / 2
    alto_fase = y1 - y0 - 14
    for i, foto in enumerate(fotos[:2]):
        fase = foto.copy()
        fase.thumbnail((int(ancho_fase), int(alto_fase)), Image.Resampling.LANCZOS)
        x = MARGEN + i * (ancho_fase + hueco) + (ancho_fase - fase.width) / 2
        y = y0 + 14 + (alto_fase - fase.height) / 2
        # esquinas redondeadas, pegada en px reales (la foto ya está reducida)
        grande = fase.resize((fase.width * SS, fase.height * SS), Image.Resampling.LANCZOS)
        mascara = Image.new("L", grande.size, 0)
        ImageDraw.Draw(mascara).rounded_rectangle([0, 0, grande.width - 1, grande.height - 1],
                                                  radius=18 * SS, fill=255)
        img.paste(grande, (int(x * SS), int(y * SS)), mascara)
        li.rect([x, y, x + fase.width, y + fase.height], None, radio=18,
                borde=GRIS_BORDE, grosor=2)
        # numerillo de la fase (la clave a la que corresponde)
        bx, by = x + 22, y + 22
        li.disco((bx, by), 23, ACENTO)
        li.texto((bx, by), str(i + 1), negrita(28), BLANCO, ancla="mm")
    if len(fotos) >= 2:
        cx = MARGEN + ancho_fase + hueco / 2
        cy = y0 + 14 + alto_fase / 2
        _flecha(li, cx - 9, cy, cx + 9, cy, grosor=10, punta=16)
    return img


# ----------------------------------------------------------------------
# Las tarjetas con foto (Free Exercise DB, dominio público)
# ----------------------------------------------------------------------
FUENTE_FOTO = "Free Exercise DB (dominio público)"

# --- 28 Dead bug (escarabajo muerto) ----------------------------------
_e(clave="28_dead_bug", num="28", titulo="Escarabajo muerto («dead bug»)", zona="ACTIVACIÓN",
   fotos=["Dead_Bug_0", "Dead_Bug_1"],
   claves=[
       (1, "Supino, brazos al techo y caderas y rodillas a 90 grados."),
       (2, "Exhala: el abdomen baja y la zona lumbar queda pegada al suelo."),
       (3, "Estira una pierna hasta rozar el suelo con el talón."),
       (4, "Sin arquear la espalda. 8 a 10 veces por pierna, lento."),
   ],
   fuente="Tsartsapakis et al., 2024 (J Funct Morphol Kinesiol) · Kim et al., 2016 (PM R) · · " + FUENTE_FOTO)

# --- 29 Apertura con banda («band pull-apart») -----------------------
_e(clave="29_band_pull_apart", num="29", titulo="Apertura con banda («band pull-apart»)", zona="ACTIVACIÓN",
   fotos=["Band_Pull_Apart_0", "Band_Pull_Apart_1"],
   claves=[
       (1, "Brazos extendidos al frente, a la altura de los hombros."),
       (2, "Abre los brazos hasta llevar la banda al pecho, codos estirados."),
       (3, "Omóplatos atrás y abajo; pausa de un segundo."),
       (4, "Palmas hacia arriba para el manguito rotador. 12 a 15 veces."),
   ],
   fuente="Escamilla et al., 2022 (Int J Sports Phys Ther, PMID 35391860) · · " + FUENTE_FOTO)

# --- 30 Remo al cuello con banda ---------------------------------------
_e(clave="30_band_face_pull", num="30", titulo="Remo al cuello con banda («face pull»)", zona="ACTIVACIÓN",
   fotos=["Face_Pull_0", "Face_Pull_1"],
   claves=[
       (1, "De frente al anclaje alto, brazos extendidos al frente."),
       (2, "Tira hacia la frente separando las manos, codos altos."),
       (3, "Termina con las manos junto a las orejas, omóplatos apretados."),
       (4, "Vuelve lento. 12 a 15 repeticiones."),
   ],
   fuente="McCrary et al., 2015 (Br J Sports Med) · Escamilla et al., 2022 · · " + FUENTE_FOTO)

# --- 31 Rotación externa con banda (de pie) ----------------------------
_e(clave="31_rotacion_externa_foto", num="31", titulo="Rotación externa con banda (de pie)", zona="ACTIVACIÓN",
   fotos=["External_Rotation_with_Band_0", "External_Rotation_with_Band_1"],
   claves=[
       (1, "De lado a la banda, anclada a la altura del codo."),
       (2, "Codo pegado al costado y flexionado a 90 grados."),
       (3, "Gira el antebrazo hacia fuera sin separar el codo del cuerpo."),
       (4, "Lento, sin compensar con el hombro. 12 a 15 por lado."),
   ],
   fuente="Escamilla et al., 2022 (Int J Sports Phys Ther) · · " + FUENTE_FOTO)

# --- 32 Molinos de pierna tumbado («windmills») -----------------------
_e(clave="32_windmills", num="32", titulo="Molinos de pierna tumbado («windmills»)", zona="MOVILIDAD",
   fotos=["Windmills_0", "Windmills_1"],
   claves=[
       (1, "Tumbado supino, brazos en cruz y piernas estiradas."),
       (2, "Levanta una pierna recta y llévala en cruz hacia la mano contraria."),
       (3, "Hombros pegados al suelo; vuelve al centro."),
       (4, "Alternando, 8 a 10 veces por pierna, sin forzar."),
   ],
   fuente="Sople y Wilcox, 2025 (Arthrosc Sports Med Rehabil) · " + FUENTE_FOTO)

# --- 33 El mejor estiramiento del mundo (versión dinámica) -------------
_e(clave="33_worlds_greatest", num="33", titulo="«El mejor estiramiento del mundo» (dinámico)", zona="MOVILIDAD",
   fotos=["Worlds_Greatest_Stretch_0", "Worlds_Greatest_Stretch_1"],
   claves=[
       (1, "En zancada baja: pie delante plano, rodilla de atrás cerca del suelo."),
       (2, "Apoya el codo interior junto al pie delante y sostén un segundo."),
       (3, "Sube el tronco y rota el brazo hacia el techo, mirando la mano."),
       (4, "Cambia de pierna. 4 a 6 veces por lado, en movimiento."),
   ],
   fuente="Ayala et al., 2017 (PLoS One) · " + FUENTE_FOTO)

# --- 34 Aductores en cuadrupedia («groiners») ----------------------------
_e(clave="34_groiners", num="34", titulo="Aductores en cuadrupedia («groiners»)", zona="MOVILIDAD",
   fotos=["Groiners_0", "Groiners_1"],
   claves=[
       (1, "En plancha, manos apoyadas y piernas estiradas."),
       (2, "Lleva los dos pies junto a las manos, fuera de ellas, planos."),
       (3, "Caderas abajo, cabeza arriba, rodillas fuera."),
       (4, "Da un paso atrás y repite. 8 a 10 veces, sin saltar."),
   ],
   fuente=FUENTE_FOTO)

# --- 35 Carioca (paso cruzado lateral) -----------------------------------
_e(clave="35_carioca", num="35", titulo="Carioca (paso cruzado lateral)", zona="DINÁMICO",
   fotos=["Carioca_Quick_Step_0", "Carioca_Quick_Step_1"],
   claves=[
       (1, "De pie, en postura atlética, un brazo arriba y mirada al frente."),
       (2, "Da un paso lateral y cruza la pierna de atrás por delante."),
       (3, "Abre de nuevo y repite; cadera y hombros giran, tronco erguido."),
       (4, "2 pasadas de 10 a 15 m por lado, a ritmo suave."),
   ],
   fuente="Ayala et al., 2017 (PLoS One) · Harmoknee (Waldén et al., 2012) · " + FUENTE_FOTO)

# --- 36 Círculos de codo ---------------------------------------------------
_e(clave="36_elbow_circles", num="36", titulo="Círculos de codo (manos en los hombros)", zona="DINÁMICO",
   fotos=["Elbow_Circles_0", "Elbow_Circles_1"],
   claves=[
       (1, "De pie, manos en los hombros y codos a la altura de los hombros."),
       (2, "Dibuja círculos lentos con los codos, hacia delante."),
       (3, "10 segundos y cambia de sentido, hacia atrás."),
       (4, "Sin encoger el cuello; respiración normal."),
   ],
   fuente="Sople y Wilcox, 2025 (Arthrosc Sports Med Rehabil) · " + FUENTE_FOTO)


# --- 37 Salto en tijera (zancada saltando) ---------------------------
_e(clave="37_scissors_jump", num="37", titulo="Salto en tijera (zancada saltando)", zona="ACTIVACIÓN NEURAL",
   fotos=["Scissors_Jump_0", "Scissors_Jump_1"],
   claves=[
       (1, "En zancada: rodilla de delante flexionada, la de atrás al suelo."),
       (2, "Salta alto cambiando las piernas en el aire."),
       (3, "Aterriza en zancada y amortigua con las dos piernas."),
       (4, "2 series de 5 saltos por pierna, subiendo la intensidad."),
   ],
   fuente="Creekmur et al., 2017 · Turner et al., 2015 · · " + FUENTE_FOTO)

# --- 38 Salto de estrella ------------------------------------------------
_e(clave="38_star_jump", num="38", titulo="Salto de estrella", zona="ACTIVACIÓN NEURAL",
   fotos=["Star_Jump_0", "Star_Jump_1"],
   claves=[
       (1, "De pie, pies a la anchura de los hombros, brazos pegados."),
       (2, "Media sentadilla y salta alto abriendo brazos y piernas."),
       (3, "En el aire, el cuerpo en estrella; aterriza suave y amortigua."),
       (4, "5 saltos subiendo la intensidad; hasta 2 series de 20 s."),
   ],
   fuente="Ayala et al., 2017 (PLoS One) · Creekmur et al., 2017 · · " + FUENTE_FOTO)

# --- 39 Salto en zancada (sin cambiar de pierna) ---------------------------------
_e(clave="39_split_jump", num="39", titulo="Salto en zancada (sin cambiar de pierna)", zona="ACTIVACIÓN NEURAL",
   fotos=["Split_Jump_0", "Split_Jump_1"],
   claves=[
       (1, "En zancada: rodilla de delante sobre el pie, la de atrás baja."),
       (2, "Salta alto con las dos piernas, manteniendo la zancada."),
       (3, "Aterriza en la misma posición y amortigua."),
       (4, "5 saltos por pierna, subiendo la intensidad."),
   ],
   fuente="Creekmur et al., 2017 · Turner et al., 2015 · · " + FUENTE_FOTO)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Dibuja las tarjetas de calentamiento con fotos.")
    parser.add_argument("--dir", default=os.path.join("assets", "rutinas", "calentamiento"))
    parser.add_argument("--fotos", default="_tmp_fotos", help="carpeta con las fotos <Id>_0.jpg, <Id>_1.jpg")
    parser.add_argument("--solo", nargs="*", default=None)
    args = parser.parse_args(argv)

    escenas = [e for e in _ESC if not args.solo or e["clave"] in args.solo]
    perdidas = set(args.solo or ()) - {e["clave"] for e in _ESC}
    if perdidas:
        parser.error("no hay tarjeta para: " + ", ".join(sorted(perdidas)))
    os.makedirs(args.dir, exist_ok=True)

    ruta_zonas = os.path.join(args.dir, "laminas.json")
    zonas = {}
    if os.path.exists(ruta_zonas):
        try:
            with open(ruta_zonas, encoding="utf-8") as fh:
                zonas = json.load(fh)
        except Exception:
            zonas = {}

    fallidas = []
    for escena in escenas:
        fotos = []
        for id_ in escena["fotos"]:
            ruta = os.path.join(args.fotos, id_ + ".jpg")
            if os.path.exists(ruta):
                fotos.append(Image.open(ruta).convert("RGB"))
        if not fotos:
            print("SIN FOTOS:", escena["clave"])
            fallidas.append(escena["clave"])
            continue
        img = dibujar_tarjeta(escena, fotos)
        ruta = os.path.join(args.dir, "cal_%s.jpeg" % escena["clave"])
        try:
            guardar(img, ruta)
        except PermissionError:
            fallidas.append(os.path.basename(ruta))
            print("NO GUARDADA (solo lectura o en uso):", os.path.basename(ruta))
            continue
        zonas[escena["clave"]] = [round(TOPE_DIBUJO / ALTO, 4), round(BASE_DIBUJO / ALTO, 4)]
        print("ok ", os.path.normpath(ruta))

    if zonas:
        with open(ruta_zonas, "w", encoding="utf-8") as fh:
            json.dump(zonas, fh, indent=1, sort_keys=True)
            fh.write("\n")
    return 1 if fallidas else 0


if __name__ == "__main__":
    sys.exit(main())
