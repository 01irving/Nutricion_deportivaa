# -*- coding: utf-8 -*-
"""Agrega al grupo «Suplemento» de la lista de alimentos las proteínas
aisladas que vende GNC México, con los nutrientes de su etiqueta por
porción — pedido del autor: «verifica si incluiste las proteinas isolated
de GNC».

GNC México no vende aisladas de marca propia: su categoría «Aisladas»
(https://gnc.com.mx/proteinas/aisladas.html, consultada el 24 dic 2026)
trae 39 presentaciones de Isopure, Dymatize, Optimum Nutrition y CBUM
(Raw Nutrition). Aquí va una fila por línea y sabor (23), con la etiqueta
de la presentación indicada; las demás presentaciones del mismo sabor
comparten la fórmula. Todas son aislado de suero de leche (algunas con
una parte hidrolizada) y su etiqueta declara «contiene leche» (y soya
las que llevan lecitina de soya): sí son aisladas, a diferencia de las
whey de GNC ya cargadas, que mezclan concentrado.

Etiquetas leídas el 24 dic 2026 en las fotos de gnc.com.mx (por porción;
«porción» es 1 cucharada, salvo los sobres de Isopure Clear):

  Isopure Zero Carb (aislado de proteína de suero de leche; lecitina de
  girasol o soya; «contiene: ingredientes de leche y soya»):
    vainilla (31 g, envase de 1 lb, código 106306002)
      100 kcal · 25 g prot · 0 g líp · 0 g HC · 190 mg Na · 100 mg K
      · 370 mg Ca · vitamina A 300 µg · vitamina C 15 mg · ácido fólico 100 µg
    sin sabor (29 g, envase de 3 lb, código 106306019)
      100 kcal · 25 g prot · 0 g líp · 0 g HC · 160 mg Na · 80 mg K · 80 mg Ca
      (no declara vitaminas)
    fresa (32 g, envase de 3 lb, código 106306010)
      104,5 kcal · 25 g prot · 0,5 g líp · 0 g HC · 200 mg Na · 430 mg K
      · 370 mg Ca · vitamina A 300 µg · vitamina C 15 mg · ácido fólico 100 µg
    galletas y crema (32 g, envase de 3 lb, código 106306009)
      104,5 kcal · 25 g prot · 0,5 g líp · 0 g HC · 200 mg Na · 380 mg K
      · 370 mg Ca · vitamina A 300 µg · vitamina C 15 mg · ácido fólico 100 µg
    plátano con crema (31 g, envase de 3 lb, código 106306018)
      104,5 kcal · 25 g prot · 0,5 g líp · 0 g HC · 230 mg Na · 100 mg K
      · 370 mg Ca · vitamina A 300 µg · vitamina C 15 mg · ácido fólico 100 µg
    Las etiquetas de vainilla, fresa, galletas y crema y plátano declaran
    además tiamina, riboflavina, niacina, B6, B12, ácido pantoténico,
    vitamina E, fósforo, yodo, magnesio, zinc, selenio, cobre, manganeso,
    cromo, molibdeno y cloruro, que no tienen columna en la lista.

  Isopure Low Carb (aislado de proteína de suero de leche):
    chocolate (33 g para preparar 180 ml, envase de 3 lb, código 106306004)
      La etiqueta da dos porciones (33 g y 18,333 g); se toma la de 33 g:
      111,844 kcal (aquí 111,8) · 25 g prot · 1 g líp · 0,711 g HC
      · 0,730 g fibra · 0 g azúc · 210 mg Na · 130 mg K · 370 mg Ca
      · 0,9 mg Fe · vitamina A 300 µg · vitamina C 15 mg · ácido fólico 100 µg
    chocolate + prebióticos (35 g = 2 cucharadas, envase de 420 g,
    código 141605309; lleva Bimuno®, galactooligosacáridos de lactosa)
      116,5 kcal · 25 g prot · 0,5 g líp · 3 g HC · 2 g fibra · 0 g azúc
      · 200 mg Na · 130 mg K · 380 mg Ca · 1 mg Fe · vitamina A 300 µg
      · vitamina C 15 mg · ácido fólico 100 µg
    vainilla + prebióticos (33 g = 2 cucharadas, envase de 396 g,
    código 141605310)
      112,5 kcal · 25 g prot · 0,5 g líp · 2 g HC · 1 g fibra · 0 g azúc
      · 200 mg Na · 370 mg Ca · vitamina A 300 µg · vitamina C 15 mg
      · ácido fólico 100 µg (no declara hierro ni potasio)

  Isopure Infusions (aislado de proteína de suero de leche):
    limonada (25 g, envase de 400 g, código 141603385)
      88 kcal · 20 g prot · 0 g líp · 2 g HC · 1 g azúc · 15 mg Na
    moras (25 g, envase de 400 g, código 141603386)
      88 kcal · 20 g prot · 0 g líp · 2 g HC · 1 g azúc · 15 mg Na

  Isopure Clear + Electrolitos (aislado de proteína de suero de leche,
  citrato de sodio; porción = 1 sobre de 13 g):
    moras (20 sobres, código 141605308)
      44 kcal · 10 g prot · 0 g líp · 1 g HC · 240 mg Na · 130 mg K
    sin sabor (20 sobres, código 141605307)
      44 kcal · 10 g prot · 0 g líp · 1 g HC · 240 mg Na · 140 mg K

  Dymatize ISO 100 (aislado de proteína hidrolizada de suero de leche +
  aislado de proteína de suero de leche; «contiene ingredientes derivados
  de leche y soya»); todas en envase de 5 lb:
    chocolate gourmet (32 g, código 141603872)
      117 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc · 1 g fibra
      · 180 mg Na · 230 mg K · 120 mg Ca · 0,8 mg Fe
    vainilla gourmet (30 g, código 141603873; es también la etiqueta que
    publica GNC en el envase de 1.3 lb, código 141605192)
      117 kcal · 25 g prot · 1 g líp · 2 g HC · 120 mg Na · 120 mg Ca
    chocolate con crema de cacahuate (32 g, código 141603874)
      117 kcal · 25 g prot · 1 g líp · 2 g HC · 180 mg Na · 190 mg K · 120 mg Ca
    galletas y crema (31 g, código 141603875)
      117 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc · 130 mg Na
      · 140 mg K · 120 mg Ca
    birthday cake (30 g, código 141604902)
      117 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc · 180 mg Na · 120 mg Ca
    cocoa pebbles (32 g, código 141604742)
      120 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc · 1 g fibra
      · 200 mg Na · 220 mg K · 120 mg Ca · 1,9 mg Fe
    fresa (30 g, código 141604903)
      117 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc · 75 mg Na · 120 mg Ca
    fruity pebbles (30 g, código 141604741)
      110 kcal · 25 g prot · 0 g líp · 1 g HC · 1 g azúc · 120 mg Na · 120 mg Ca

  Optimum Nutrition (aislado de proteína de suero de leche parcialmente
  hidrolizada + aislado de proteína de suero de leche):
    Gold Standard 100 % Isolate vainilla (30 g, envase de 2.91 lb,
    código 141603410; «contiene ingredientes de leche y soya»)
      100 kcal · 25 g prot · 0 g líp · 1 g HC · 80 mg Na · 140 mg Ca · 200 mg K
    Platinum Hydrowhey vainilla (40 g, envase de 3.31 lb, código 107206121)
      141 kcal · 30 g prot · 1 g líp · 3 g HC · 1 g azúc · 160 mg Na
      · 150 mg Ca · 180 mg K (la etiqueta misma es inconsistente en potasio:
      300 mg por 100 g no dan 180 mg en 40 g; se toma lo que declara por
      porción)

  CBUM Itholate de Raw Nutrition (aislado de proteína de suero de leche;
    «contiene: ingredientes de leche»):
    vainilla (33 g, envase de 778 g, código 141605080)
      121 kcal · 25 g prot · 1 g líp · 3 g HC · 1 g azúc · 0 g fibra
      · 190 mg Na · 120 mg Ca · 0,2 mg Fe · 130 mg K

Quedan fuera dos aisladas de GNC México porque no publican una etiqueta
propia que leer (no se inventan valores):
  - Gold Standard 100 % Isolate chocolate 3 lb (código 141603409): GNC
    solo trae la foto del frente y una trasera ilegible, y el sitio de ON
    México no deja abrir sus fichas de forma automática.
  - ISO 100 dona glaseada 1.34 lb (código 141605194): la foto de etiqueta
    de su ficha es la de vainilla gourmet (misma tabla e ingredientes).
  Tampoco se duplican las presentaciones chicas de ISO 100 vainilla
  (1.3 lb, código 141605192) y chocolate gourmet (1.4 lb, código
  141605193): la de vainilla trae la misma etiqueta que la de 5 lb y la de
  chocolate publica la etiqueta de vainilla.

En las columnas de la lista van la energía, los macros, el sodio, el
potasio, el calcio, el hierro y —donde la etiqueta los declara— la
vitamina A, la vitamina C y el ácido fólico. Lo que la etiqueta no
declara queda en 0. El sodio de varias etiquetas viene en gramos (p. ej.
«0,19 g») y aquí va en miligramos (190 mg).

Idempotente: compara por (grupo, alimento); inserta lo que falta y
actualiza lo que ya existe con valores distintos. También deja las filas
en la hoja «Suplemento» de SMAE-5.xlsx y en catalogo_smae_web.json para
que sigan ahí si se reimporta el archivo desde la app. No toca pacientes
ni menús.

Uso: python _agregar_aisladas_gnc_bd.py [<bd_destino>] [--aplicar] [--sin-respaldo]
     sin bd_destino usa la del proyecto; antes de escribir deja un respaldo
     de la BD (salvo con --sin-respaldo). Sin --aplicar solo informa.
"""
import json
import shutil
import sqlite3
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).parent
BD = BASE / 'Nutrición_deportiva.db'
XLSX = BASE / 'SMAE-5.xlsx'
CATALOGO = BASE / 'catalogo_smae_web.json'

GRUPO = 'Suplemento'
# Por porción de la etiqueta (1 equivalente = 1 porción de 1 cucharada o
# de 1 sobre). 'porcion_g' es el peso de la porción (peso bruto = peso
# neto). Lo que no viene en el diccionario va en 0.
ZC = 'Proteína aislada de suero Isopure Zero Carb '
LC = 'Proteína aislada de suero Isopure Low Carb '
ISO = 'Proteína aislada e hidrolizada de suero Dymatize ISO 100 '
AISLADAS_GNC = [
    {'alimento': ZC + 'vainilla', 'porcion_g': 31.0, 'energia_kcal': 100.0,
     'proteina_g': 25.0, 'sodio_mg': 190.0, 'potasio_mg': 100.0,
     'calcio_mg': 370.0, 'vitamina_a_ug': 300.0, 'vitamina_c_mg': 15.0,
     'acido_folico_ug': 100.0},
    {'alimento': ZC + 'sin sabor', 'porcion_g': 29.0, 'energia_kcal': 100.0,
     'proteina_g': 25.0, 'sodio_mg': 160.0, 'potasio_mg': 80.0,
     'calcio_mg': 80.0},
    {'alimento': ZC + 'fresa', 'porcion_g': 32.0, 'energia_kcal': 104.5,
     'proteina_g': 25.0, 'lipidos_g': 0.5, 'sodio_mg': 200.0,
     'potasio_mg': 430.0, 'calcio_mg': 370.0, 'vitamina_a_ug': 300.0,
     'vitamina_c_mg': 15.0, 'acido_folico_ug': 100.0},
    {'alimento': ZC + 'galletas y crema', 'porcion_g': 32.0,
     'energia_kcal': 104.5, 'proteina_g': 25.0, 'lipidos_g': 0.5,
     'sodio_mg': 200.0, 'potasio_mg': 380.0, 'calcio_mg': 370.0,
     'vitamina_a_ug': 300.0, 'vitamina_c_mg': 15.0, 'acido_folico_ug': 100.0},
    {'alimento': ZC + 'plátano con crema', 'porcion_g': 31.0,
     'energia_kcal': 104.5, 'proteina_g': 25.0, 'lipidos_g': 0.5,
     'sodio_mg': 230.0, 'potasio_mg': 100.0, 'calcio_mg': 370.0,
     'vitamina_a_ug': 300.0, 'vitamina_c_mg': 15.0, 'acido_folico_ug': 100.0},
    {'alimento': LC + 'chocolate', 'porcion_g': 33.0, 'energia_kcal': 111.8,
     'proteina_g': 25.0, 'lipidos_g': 1.0, 'hc_g': 0.711, 'fibra_g': 0.73,
     'sodio_mg': 210.0, 'potasio_mg': 130.0, 'calcio_mg': 370.0,
     'hierro_mg': 0.9, 'vitamina_a_ug': 300.0, 'vitamina_c_mg': 15.0,
     'acido_folico_ug': 100.0},
    {'alimento': LC + '+ prebióticos chocolate', 'porcion_g': 35.0,
     'energia_kcal': 116.5, 'proteina_g': 25.0, 'lipidos_g': 0.5,
     'hc_g': 3.0, 'fibra_g': 2.0, 'sodio_mg': 200.0, 'potasio_mg': 130.0,
     'calcio_mg': 380.0, 'hierro_mg': 1.0, 'vitamina_a_ug': 300.0,
     'vitamina_c_mg': 15.0, 'acido_folico_ug': 100.0},
    {'alimento': LC + '+ prebióticos vainilla', 'porcion_g': 33.0,
     'energia_kcal': 112.5, 'proteina_g': 25.0, 'lipidos_g': 0.5,
     'hc_g': 2.0, 'fibra_g': 1.0, 'sodio_mg': 200.0, 'calcio_mg': 370.0,
     'vitamina_a_ug': 300.0, 'vitamina_c_mg': 15.0, 'acido_folico_ug': 100.0},
    {'alimento': 'Proteína aislada de suero Isopure Infusions limonada',
     'porcion_g': 25.0, 'energia_kcal': 88.0, 'proteina_g': 20.0,
     'hc_g': 2.0, 'azucar_g': 1.0, 'sodio_mg': 15.0},
    {'alimento': 'Proteína aislada de suero Isopure Infusions moras',
     'porcion_g': 25.0, 'energia_kcal': 88.0, 'proteina_g': 20.0,
     'hc_g': 2.0, 'azucar_g': 1.0, 'sodio_mg': 15.0},
    {'alimento': 'Proteína aislada de suero Isopure Clear con electrolitos '
                 'moras',
     'porcion_g': 13.0, 'energia_kcal': 44.0, 'proteina_g': 10.0,
     'hc_g': 1.0, 'sodio_mg': 240.0, 'potasio_mg': 130.0},
    {'alimento': 'Proteína aislada de suero Isopure Clear con electrolitos '
                 'sin sabor',
     'porcion_g': 13.0, 'energia_kcal': 44.0, 'proteina_g': 10.0,
     'hc_g': 1.0, 'sodio_mg': 240.0, 'potasio_mg': 140.0},
    {'alimento': ISO + 'chocolate gourmet', 'porcion_g': 32.0,
     'energia_kcal': 117.0, 'proteina_g': 25.0, 'lipidos_g': 1.0,
     'hc_g': 2.0, 'azucar_g': 1.0, 'fibra_g': 1.0, 'sodio_mg': 180.0,
     'potasio_mg': 230.0, 'calcio_mg': 120.0, 'hierro_mg': 0.8},
    {'alimento': ISO + 'vainilla gourmet', 'porcion_g': 30.0,
     'energia_kcal': 117.0, 'proteina_g': 25.0, 'lipidos_g': 1.0,
     'hc_g': 2.0, 'sodio_mg': 120.0, 'calcio_mg': 120.0},
    {'alimento': ISO + 'chocolate con crema de cacahuate', 'porcion_g': 32.0,
     'energia_kcal': 117.0, 'proteina_g': 25.0, 'lipidos_g': 1.0,
     'hc_g': 2.0, 'sodio_mg': 180.0, 'potasio_mg': 190.0, 'calcio_mg': 120.0},
    {'alimento': ISO + 'galletas y crema', 'porcion_g': 31.0,
     'energia_kcal': 117.0, 'proteina_g': 25.0, 'lipidos_g': 1.0,
     'hc_g': 2.0, 'azucar_g': 1.0, 'sodio_mg': 130.0, 'potasio_mg': 140.0,
     'calcio_mg': 120.0},
    {'alimento': ISO + 'birthday cake', 'porcion_g': 30.0,
     'energia_kcal': 117.0, 'proteina_g': 25.0, 'lipidos_g': 1.0,
     'hc_g': 2.0, 'azucar_g': 1.0, 'sodio_mg': 180.0, 'calcio_mg': 120.0},
    {'alimento': ISO + 'cocoa pebbles', 'porcion_g': 32.0,
     'energia_kcal': 120.0, 'proteina_g': 25.0, 'lipidos_g': 1.0,
     'hc_g': 2.0, 'azucar_g': 1.0, 'fibra_g': 1.0, 'sodio_mg': 200.0,
     'potasio_mg': 220.0, 'calcio_mg': 120.0, 'hierro_mg': 1.9},
    {'alimento': ISO + 'fresa', 'porcion_g': 30.0, 'energia_kcal': 117.0,
     'proteina_g': 25.0, 'lipidos_g': 1.0, 'hc_g': 2.0, 'azucar_g': 1.0,
     'sodio_mg': 75.0, 'calcio_mg': 120.0},
    {'alimento': ISO + 'fruity pebbles', 'porcion_g': 30.0,
     'energia_kcal': 110.0, 'proteina_g': 25.0, 'hc_g': 1.0,
     'azucar_g': 1.0, 'sodio_mg': 120.0, 'calcio_mg': 120.0},
    {'alimento': 'Proteína aislada e hidrolizada de suero Optimum Nutrition '
                 'Gold Standard 100 % Isolate vainilla',
     'porcion_g': 30.0, 'energia_kcal': 100.0, 'proteina_g': 25.0,
     'hc_g': 1.0, 'sodio_mg': 80.0, 'potasio_mg': 200.0, 'calcio_mg': 140.0},
    {'alimento': 'Proteína aislada e hidrolizada de suero Optimum Nutrition '
                 'Platinum Hydrowhey vainilla',
     'porcion_g': 40.0, 'energia_kcal': 141.0, 'proteina_g': 30.0,
     'lipidos_g': 1.0, 'hc_g': 3.0, 'azucar_g': 1.0, 'sodio_mg': 160.0,
     'potasio_mg': 180.0, 'calcio_mg': 150.0},
    {'alimento': 'Proteína aislada de suero CBUM Itholate vainilla '
                 '(Raw Nutrition)',
     'porcion_g': 33.0, 'energia_kcal': 121.0, 'proteina_g': 25.0,
     'lipidos_g': 1.0, 'hc_g': 3.0, 'azucar_g': 1.0, 'sodio_mg': 190.0,
     'potasio_mg': 130.0, 'calcio_mg': 120.0, 'hierro_mg': 0.2},
]
# Columnas de la BD (las mismas que usa _agregar_whey_gnc_bd.py)
NUTRIENTES = ('energia_kcal', 'proteina_g', 'lipidos_g', 'hc_g', 'fibra_g',
              'vitamina_a_ug', 'vitamina_c_mg', 'acido_folico_ug', 'hierro_mg',
              'potasio_mg', 'calcio_mg', 'sodio_mg', 'azucar_g',
              'indice_glucemico', 'carga_glucemica')
CAMPOS_BD = ('grupo', 'alimento', 'cantidad_sugerida', 'unidad',
             'peso_bruto_g', 'peso_neto_g') + NUTRIENTES
# La hoja «Suplemento» del xlsx nació sin vitaminas A ni C (las etiquetas
# de varias aisladas sí las declaran): columnas que se le agregan, con los
# nombres que reconoce smae_loader
COLUMNAS_XLSX = ('VITAMINA A (UG)', 'VITAMINA C (ACIDO ASCORBICO) (MG)')


def normalizar(s):
    s = unicodedata.normalize('NFKD', str(s or ''))
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(s.lower().split())


def _num(v):
    return f'{v:g}'


def fila_bd(f):
    """Valores de un suplemento en el orden de CAMPOS_BD."""
    fila = {c: 0.0 for c in CAMPOS_BD}
    fila.update(grupo=GRUPO, alimento=f['alimento'],
                cantidad_sugerida=f['porcion_g'], unidad='g',
                peso_bruto_g=f['porcion_g'], peso_neto_g=f['porcion_g'])
    for c in NUTRIENTES:
        fila[c] = float(f.get(c, 0.0))
    return {c: fila[c] for c in CAMPOS_BD}


def en_bd(ruta, aplicar, respaldo):
    con = sqlite3.connect(ruta)
    columnas = [d[1] for d in con.execute('PRAGMA table_info(smae_alimentos)')]
    filas = {f['alimento']: fila_bd(f) for f in AISLADAS_GNC}
    faltan, distintos = [], []
    for nombre, fila in filas.items():
        actual = con.execute(
            'SELECT * FROM smae_alimentos WHERE lower(grupo) = ? '
            'AND lower(alimento) = ?', (GRUPO.lower(), nombre.lower())
        ).fetchone()
        if actual is None:
            faltan.append(nombre)
            continue
        registro = dict(zip(columnas, actual))
        numericos = [c for c in CAMPOS_BD[2:] if c != 'unidad']
        if ((registro.get('unidad') or '') != fila['unidad'] or any(
                abs(float(registro.get(c) or 0) - fila[c]) > 1e-9
                for c in numericos)):
            distintos.append(nombre)
    print('[bd] %s: %d alimento(s) del grupo %s, faltan %d, cambian %d' % (
        ruta.name, con.execute(
            'SELECT COUNT(*) FROM smae_alimentos WHERE grupo = ?',
            (GRUPO,)).fetchone()[0], GRUPO, len(faltan), len(distintos)))
    if (faltan or distintos) and aplicar:
        if respaldo:
            copia = ruta.with_name('%s_respaldo_aisladas_gnc_%s.db' % (
                ruta.stem, datetime.now().strftime('%Y%m%d_%H%M%S')))
            shutil.copy(ruta, copia)
            print('[bd] respaldo:', copia.name)
        with con:
            for nombre in faltan:
                cur = con.execute(
                    'INSERT INTO smae_alimentos (%s) VALUES (%s)' % (
                        ', '.join(CAMPOS_BD),
                        ', '.join('?' * len(CAMPOS_BD))),
                    tuple(filas[nombre][c] for c in CAMPOS_BD))
                print('[bd] insertado id_alimento=%d: %s' % (
                    cur.lastrowid, nombre))
            for nombre in distintos:
                con.execute(
                    'UPDATE smae_alimentos SET %s WHERE lower(grupo) = ? '
                    'AND lower(alimento) = ?' % ', '.join(
                        '%s = ?' % c for c in CAMPOS_BD[2:]),
                    tuple(filas[nombre][c] for c in CAMPOS_BD[2:])
                    + (GRUPO.lower(), nombre.lower()))
                print('[bd] actualizado: %s' % nombre)
    con.close()
    return len(faltan), len(distintos)


def _igual(actual, nuevo):
    """Compara lo que hay en una celda del xlsx con el valor por escribir."""
    if isinstance(nuevo, str):
        return str(actual if actual is not None else '').strip().lower() == \
            nuevo.strip().lower()
    try:
        return abs(float(actual or 0) - float(nuevo)) <= 1e-9
    except (TypeError, ValueError):
        return False


def en_xlsx(aplicar):
    import openpyxl
    import smae_loader
    wb = openpyxl.load_workbook(XLSX)
    if GRUPO not in wb.sheetnames:
        raise SystemExit('Falta la hoja %s en %s (la crea '
                         '_agregar_suplemento_bd.py)' % (GRUPO, XLSX.name))
    ws = wb[GRUPO]
    encabezados = [str(c).strip() if c is not None else ''
                   for c in next(ws.iter_rows(min_row=1, max_row=1,
                                              values_only=True))]
    agregadas = False
    for titulo in COLUMNAS_XLSX:
        if not any(titulo.lower() in e.lower() for e in encabezados):
            encabezados.append(titulo)
            ws.cell(row=1, column=len(encabezados), value=titulo)
            for r in range(2, ws.max_row + 1):
                ws.cell(row=r, column=len(encabezados), value=0)
            agregadas = True
            print('[xlsx] columna agregada:', titulo)
    mapa = smae_loader._mapear_columnas(encabezados)
    faltan_claves = [c for c in ('energia', 'proteina', 'lipidos', 'hc',
                                 'fibra', 'hierro', 'potasio', 'calcio',
                                 'sodio', 'azucar', 'acido_folico',
                                 'vitamina_a', 'vitamina_c', 'ig', 'cg')
                     if c not in mapa]
    if faltan_claves:
        raise SystemExit('La hoja %s no tiene columnas para: %s' % (
            GRUPO, faltan_claves))
    ya = {}
    for r in range(2, ws.max_row + 1):
        nombre = ws.cell(row=r, column=mapa['alimento'] + 1).value
        if nombre:
            ya[normalizar(nombre)] = r
    nuevos, cambios = [], []
    for f in AISLADAS_GNC:
        valores = {'grupo': GRUPO, 'alimento': f['alimento'],
                   'cantidad': f['porcion_g'], 'unidad': 'g',
                   'peso_bruto': f['porcion_g'], 'peso_neto': f['porcion_g'],
                   'energia': f['energia_kcal'],
                   'proteina': f.get('proteina_g', 0.0),
                   'lipidos': f.get('lipidos_g', 0.0),
                   'hc': f.get('hc_g', 0.0),
                   'fibra': f.get('fibra_g', 0.0),
                   'hierro': f.get('hierro_mg', 0.0),
                   'potasio': f.get('potasio_mg', 0.0),
                   'calcio': f.get('calcio_mg', 0.0),
                   'sodio': f.get('sodio_mg', 0.0),
                   'azucar': f.get('azucar_g', 0.0),
                   'acido_folico': f.get('acido_folico_ug', 0.0),
                   'vitamina_a': f.get('vitamina_a_ug', 0.0),
                   'vitamina_c': f.get('vitamina_c_mg', 0.0),
                   'ig': 0.0, 'cg': 0.0}
        fila = [''] * len(encabezados)
        for campo, col in mapa.items():
            fila[col] = valores.get(campo, 0.0)
        clave = normalizar(f['alimento'])
        if clave not in ya:
            nuevos.append(fila)
        else:
            r = ya[clave]
            if any(not _igual(ws.cell(row=r, column=c + 1).value, v)
                   for c, v in enumerate(fila)):
                cambios.append((r, fila))
    print('[xlsx] hoja %s: %d alimento(s) nuevo(s), %d por actualizar' % (
        GRUPO, len(nuevos), len(cambios)))
    if (nuevos or cambios or agregadas) and aplicar:
        for fila in nuevos:
            ws.append(fila)
        for r, fila in cambios:
            for c, v in enumerate(fila):
                ws.cell(row=r, column=c + 1, value=v)
        wb.save(XLSX)
    wb.close()
    return len(nuevos), len(cambios)


def en_catalogo(aplicar):
    datos = json.loads(CATALOGO.read_text(encoding='utf-8'))
    existentes = {normalizar(x.get('n')) for x in datos
                  if normalizar(x.get('g')) == GRUPO.lower()}
    faltan = [f for f in AISLADAS_GNC
              if normalizar(f['alimento']) not in existentes]
    print('[catalogo] %s: %d alimento(s) del grupo %s, faltan %d' % (
        CATALOGO.name, len(existentes), GRUPO, len(faltan)))
    if faltan and aplicar:
        siguiente = max(int(x.get('i') or 0) for x in datos) + 1
        for f in faltan:
            datos.append({
                'i': siguiente, 'n': f['alimento'],
                'q': _num(f['porcion_g']), 'w': 'g', 'c': '1',
                'g': GRUPO, 's': GRUPO,
                'e': _num(f.get('energia_kcal', 0.0)),
                'p': _num(f.get('proteina_g', 0.0)),
                'l': _num(f.get('lipidos_g', 0.0)),
                'h': _num(f.get('hc_g', 0.0)),
            })
            print('[catalogo] agregado i=%d: %s' % (
                siguiente, f['alimento']))
            siguiente += 1
        CATALOGO.write_text(
            json.dumps(datos, ensure_ascii=False, separators=(',', ':')),
            encoding='utf-8')
    return len(faltan)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    aplicar = '--aplicar' in sys.argv
    respaldo = '--sin-respaldo' not in sys.argv
    ruta = Path(args[0]) if args else BD
    bd = en_bd(ruta, aplicar, respaldo)
    xlsx = en_xlsx(aplicar)
    catalogo = en_catalogo(aplicar)
    print(('APLICADO' if aplicar else 'DRY-RUN: nada modificado')
          + ' (BD: faltaban %d y cambian %d; xlsx: %d nuevos y %d por '
            'actualizar; catalogo: %d)' % (bd + xlsx + (catalogo,)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
