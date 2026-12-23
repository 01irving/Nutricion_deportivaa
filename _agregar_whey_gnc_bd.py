# -*- coding: utf-8 -*-
"""Agrega al grupo «Suplemento» de la lista de alimentos las proteínas whey
de GNC (gnc.com.mx) con TODOS los nutrientes de su etiqueta por porción.

Etiquetas leídas el 22 dic 2026 en las fotos de gnc.com.mx (panel
«Información Nutricional» mexicano; porción = 1 cucharada):

  GNC Pro Performance 100 % Whey (65 % aislado + 35 % concentrado de suero;
  «contiene: ingredientes de leche» → NO es aislada, trae lactosa):
    chocolate (33 g)        121 kcal · 25 g prot · 1 g líp · 3 g HC · 1 g azúc
                            · 1 g fibra · 170 mg Na · 210 mg K · 110 mg Ca
                            · 0,7 mg Fe        (etiquetas 396 g y 887,5 g)
    fresa (31,01 g)         117 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc
                            · 95 mg Na · 150 mg K · 110 mg Ca
    vainilla (30,77 g)      117 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc
                            · 150 mg Na · 150 mg K · 110 mg Ca
                            (la foto de la bolsa de 369 g aún muestra la
                            fórmula anterior: 34 g, 130 kcal, 24 g; la ficha
                            actual del producto y la bolsa de 769 g traen estos
                            valores)
    cookies & cream (34,4 g) 129,5 kcal · 25 g prot · 1,5 g líp · 4 g HC
                            · 1 g azúc · 210 mg Na · 150 mg K · 110 mg Ca
                            · 0,4 mg Fe
  GNC AMP Gold 100 % Whey Advanced (aislado + concentrado + hidrolizado con
  enzimas Aminogen® y lactasa; «contiene: ingredientes de leche y soya» →
  NO es aislada, trae lactosa):
    chocolate (31 g)        117 kcal · 24 g prot · 1 g líp · 4 g HC · 1 g azúc
                            · 1 g fibra · 60 mg Na · 280 mg K · 100 mg Ca
                            · 0,8 mg Fe        (etiqueta 930 g; la de 5,13 lb
                            dice 120 kcal)
    vainilla (29,7 g)       113 kcal · 24 g prot · 1 g líp · 2 g HC · 1 g azúc
                            · 50 mg Na · 140 mg K · 100 mg Ca
  GNC AMP Wheybolic (aislado + concentrado + L-leucina 3,1 g; «contiene:
  leche» → NO es aislada, trae lactosa):
    chocolate (32,4 g)      121 kcal · 25 g prot · 1 g líp · 3 g HC · 1 g azúc
                            · 115 mg Na · 180 mg K · 100 mg Ca
    vainilla (30,5 g)       117 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc
                            · 115 mg Na · 150 mg K · 100 mg Ca

Lo que la etiqueta no declara (vitamina A, vitamina C, ácido fólico) queda
en 0. La etiqueta no declara lactosa en gramos: solo «contiene leche».

Idempotente: compara por (grupo, alimento); inserta lo que falta y actualiza
lo que ya existe con valores distintos. También deja las filas en la hoja
«Suplemento» de SMAE-5.xlsx (con la columna POTASIO (MG), que la hoja no
tenía) para que sigan ahí si se vuelve a importar el archivo desde la app.
No toca pacientes ni menús.

Uso: python _agregar_whey_gnc_bd.py [<bd_destino>] [--aplicar] [--sin-respaldo]
     sin bd_destino usa la del proyecto; antes de escribir deja un respaldo
     de la BD (salvo con --sin-respaldo). Sin --aplicar solo informa.
"""
import shutil
import sqlite3
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).parent
BD = BASE / 'Nutrición_deportiva.db'
XLSX = BASE / 'SMAE-5.xlsx'

GRUPO = 'Suplemento'
NOTA_LACTOSA = '(no aislada, con lactosa)'
# Por porción (1 cucharada; 1 equivalente = 1 porción). Nutrientes por
# porción tal como los declara la etiqueta mexicana.
WHEY_GNC = [
    {'alimento': 'Proteína whey GNC Pro Performance 100 % chocolate '
                 + NOTA_LACTOSA,
     'porcion_g': 33.0, 'energia_kcal': 121.0, 'proteina_g': 25.0,
     'lipidos_g': 1.0, 'hc_g': 3.0, 'azucar_g': 1.0, 'fibra_g': 1.0,
     'sodio_mg': 170.0, 'potasio_mg': 210.0, 'calcio_mg': 110.0,
     'hierro_mg': 0.7},
    {'alimento': 'Proteína whey GNC Pro Performance 100 % fresa '
                 + NOTA_LACTOSA,
     'porcion_g': 31.01, 'energia_kcal': 117.0, 'proteina_g': 25.0,
     'lipidos_g': 1.0, 'hc_g': 2.0, 'azucar_g': 1.0, 'fibra_g': 0.0,
     'sodio_mg': 95.0, 'potasio_mg': 150.0, 'calcio_mg': 110.0,
     'hierro_mg': 0.0},
    {'alimento': 'Proteína whey GNC Pro Performance 100 % vainilla '
                 + NOTA_LACTOSA,
     'porcion_g': 30.77, 'energia_kcal': 117.0, 'proteina_g': 25.0,
     'lipidos_g': 1.0, 'hc_g': 2.0, 'azucar_g': 1.0, 'fibra_g': 0.0,
     'sodio_mg': 150.0, 'potasio_mg': 150.0, 'calcio_mg': 110.0,
     'hierro_mg': 0.0},
    {'alimento': 'Proteína whey GNC Pro Performance 100 % cookies & cream '
                 + NOTA_LACTOSA,
     'porcion_g': 34.4, 'energia_kcal': 129.5, 'proteina_g': 25.0,
     'lipidos_g': 1.5, 'hc_g': 4.0, 'azucar_g': 1.0, 'fibra_g': 0.0,
     'sodio_mg': 210.0, 'potasio_mg': 150.0, 'calcio_mg': 110.0,
     'hierro_mg': 0.4},
    {'alimento': 'Proteína whey GNC AMP Gold 100 % chocolate ' + NOTA_LACTOSA,
     'porcion_g': 31.0, 'energia_kcal': 117.0, 'proteina_g': 24.0,
     'lipidos_g': 1.0, 'hc_g': 4.0, 'azucar_g': 1.0, 'fibra_g': 1.0,
     'sodio_mg': 60.0, 'potasio_mg': 280.0, 'calcio_mg': 100.0,
     'hierro_mg': 0.8},
    {'alimento': 'Proteína whey GNC AMP Gold 100 % vainilla ' + NOTA_LACTOSA,
     'porcion_g': 29.7, 'energia_kcal': 113.0, 'proteina_g': 24.0,
     'lipidos_g': 1.0, 'hc_g': 2.0, 'azucar_g': 1.0, 'fibra_g': 0.0,
     'sodio_mg': 50.0, 'potasio_mg': 140.0, 'calcio_mg': 100.0,
     'hierro_mg': 0.0},
    {'alimento': 'Proteína whey GNC AMP Wheybolic chocolate ' + NOTA_LACTOSA,
     'porcion_g': 32.4, 'energia_kcal': 121.0, 'proteina_g': 25.0,
     'lipidos_g': 1.0, 'hc_g': 3.0, 'azucar_g': 1.0, 'fibra_g': 0.0,
     'sodio_mg': 115.0, 'potasio_mg': 180.0, 'calcio_mg': 100.0,
     'hierro_mg': 0.0},
    {'alimento': 'Proteína whey GNC AMP Wheybolic vainilla ' + NOTA_LACTOSA,
     'porcion_g': 30.5, 'energia_kcal': 117.0, 'proteina_g': 25.0,
     'lipidos_g': 1.0, 'hc_g': 2.0, 'azucar_g': 1.0, 'fibra_g': 0.0,
     'sodio_mg': 115.0, 'potasio_mg': 150.0, 'calcio_mg': 100.0,
     'hierro_mg': 0.0},
]
# Columnas de la BD (las mismas que usa _agregar_suplemento_bd.py)
NUTRIENTES = ('energia_kcal', 'proteina_g', 'lipidos_g', 'hc_g', 'fibra_g',
              'vitamina_a_ug', 'vitamina_c_mg', 'acido_folico_ug', 'hierro_mg',
              'potasio_mg', 'calcio_mg', 'sodio_mg', 'azucar_g',
              'indice_glucemico', 'carga_glucemica')
CAMPOS_BD = ('grupo', 'alimento', 'cantidad_sugerida', 'unidad',
             'peso_bruto_g', 'peso_neto_g') + NUTRIENTES
COLUMNA_POTASIO = 'POTASIO (MG)'


def normalizar(s):
    s = unicodedata.normalize('NFKD', str(s or ''))
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(s.lower().split())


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
    filas = {f['alimento']: fila_bd(f) for f in WHEY_GNC}
    faltan, distintos = [], []
    for nombre, fila in filas.items():
        actual = con.execute(
            'SELECT * FROM smae_alimentos WHERE lower(grupo) = ? '
            'AND lower(alimento) = ?', (GRUPO.lower(), nombre.lower())
        ).fetchone()
        if actual is None:
            faltan.append(nombre)
            continue
        columnas = [d[0] for d in con.execute(
            'SELECT * FROM smae_alimentos LIMIT 0').description]
        registro = dict(zip(columnas, actual))
        numericos = [c for c in CAMPOS_BD[2:] if c != 'unidad']
        if (registro.get('unidad') or '') != 'g' or any(
                abs(float(registro.get(c) or 0) - fila[c]) > 1e-9
                for c in numericos):
            distintos.append(nombre)
    print('[bd] %s: %d alimento(s) del grupo %s, faltan %d, cambian %d' % (
        ruta.name, con.execute(
            'SELECT COUNT(*) FROM smae_alimentos WHERE grupo = ?',
            (GRUPO,)).fetchone()[0], GRUPO, len(faltan), len(distintos)))
    if (faltan or distintos) and aplicar:
        if respaldo:
            copia = ruta.with_name('%s_respaldo_whey_gnc_%s.db' % (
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
    # la hoja no traía potasio: se agrega la columna para que la importación
    # desde la app no lo pierda
    if COLUMNA_POTASIO not in encabezados:
        encabezados.append(COLUMNA_POTASIO)
        ws.cell(row=1, column=len(encabezados), value=COLUMNA_POTASIO)
        for r in range(2, ws.max_row + 1):
            ws.cell(row=r, column=len(encabezados), value=0)
        print('[xlsx] columna agregada:', COLUMNA_POTASIO)
    mapa = smae_loader._mapear_columnas(encabezados)
    faltan_claves = [c for c in ('energia', 'proteina', 'lipidos', 'hc',
                                 'fibra', 'hierro', 'potasio', 'calcio',
                                 'sodio', 'azucar', 'acido_folico', 'ig', 'cg')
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
    for f in WHEY_GNC:
        valores = {'grupo': GRUPO, 'alimento': f['alimento'],
                   'cantidad': f['porcion_g'], 'unidad': 'g',
                   'peso_bruto': f['porcion_g'], 'peso_neto': f['porcion_g'],
                   'energia': f['energia_kcal'], 'proteina': f['proteina_g'],
                   'lipidos': f['lipidos_g'], 'hc': f['hc_g'],
                   'fibra': f['fibra_g'], 'hierro': f['hierro_mg'],
                   'potasio': f['potasio_mg'], 'calcio': f['calcio_mg'],
                   'sodio': f['sodio_mg'], 'azucar': f['azucar_g'],
                   'acido_folico': 0.0, 'ig': 0.0, 'cg': 0.0}
        fila = [''] * len(encabezados)
        for campo, col in mapa.items():
            fila[col] = valores.get(campo, 0.0)
        clave = normalizar(f['alimento'])
        if clave not in ya:
            nuevos.append(fila)
        else:
            r = ya[clave]
            if any(abs(float(ws.cell(row=r, column=c + 1).value or 0) - v) > 1e-9
                   for c, v in enumerate(fila) if isinstance(v, float)):
                cambios.append((r, fila))
    print('[xlsx] hoja %s: %d alimento(s) nuevo(s), %d por actualizar' % (
        GRUPO, len(nuevos), len(cambios)))
    if (nuevos or cambios) and aplicar:
        for fila in nuevos:
            ws.append(fila)
        for r, fila in cambios:
            for c, v in enumerate(fila):
                ws.cell(row=r, column=c + 1, value=v)
        wb.save(XLSX)
    wb.close()
    return len(nuevos), len(cambios)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    aplicar = '--aplicar' in sys.argv
    respaldo = '--sin-respaldo' not in sys.argv
    ruta = Path(args[0]) if args else BD
    bd = en_bd(ruta, aplicar, respaldo)
    xlsx = en_xlsx(aplicar)
    print(('APLICADO' if aplicar else 'DRY-RUN: nada modificado')
          + ' (BD: faltaban %d y cambian %d; xlsx: %d nuevos y %d por '
            'actualizar)' % (bd + xlsx))
    return 0


if __name__ == '__main__':
    sys.exit(main())
