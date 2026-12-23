# -*- coding: utf-8 -*-
"""Agrega al grupo «Suplemento» de la lista de alimentos los omega 3 de
pescado que vende GNC México, con los nutrientes de su etiqueta por porción:

  1) Nordic Naturals DHA Xtra sabor fresa (1,6 g por 2 cápsulas) — pedido
     del autor: «busca un suplemento de omega 3 basado en pescado o de 1.6
     de venta en mexico cargalo en suplemnto consulta la pagina de GNC».
  2) Los Triple Strength Fish Oil de GNC con porción cercana a 2 gramos —
     pedido del autor: «Agrega los omega 3 cercanos a 2 gramos de origen de
     aceite de pescado de GNC»: 60 cápsulas (1,8 g), 120 cápsulas (1,9 g),
     Mini 120 softgels (2,15 g) y Flex 60 cápsulas (2,14 g).

Etiquetas leídas el 23 dic 2026 en las fotos de gnc.com.mx:

  DHA Xtra Nordic Naturals Fresa 90 caps (código GNC 106707009)
  https://gnc.com.mx/capsulas-de-dha-sabor-fresa-nordic-naturals-fresa-90-caps.html
    Tamaño de porción: 2 cápsulas (1,6 g) · 45 porciones por envase
    Contenido energético 11 kcal · Grasas 1,1 g · Carbohidratos 0,15 g ·
    Proteínas 0,27 g · Sodio 0 g · Vitamina E 9 mg ·
    Omega-3 totales 830 mg (EPA 205 mg · DHA 480 mg · otros 145 mg)
    Aceite purificado de pescado de océano profundo (anchoa, sardina,
    caballa y arenque) en triglicéridos reesterificados (rTG), sabor fresa.

  Triple Strength Fish Oil GNC 60 cápsulas (código GNC 100107017)
  https://gnc.com.mx/triple-strength-fish-oil-aceite-de-pescado-omega-3-gnc-60-capsulas.html
    Tamaño de porción: 1 cápsula (1,8 g) · 60 porciones por envase
    Contenido energético 15 kcal · Grasas 1,5 g · Carbohidratos 0 g ·
    Proteínas 0 g · Sodio 0 g ·
    Omega-3 totales 1 065 mg (EPA 734 mg · DHA 266 mg · otros 65 mg)

  Triple Strength Fish Oil GNC 120 cápsulas (código GNC 100107018)
  https://gnc.com.mx/triple-strength-fish-oil-aceite-de-pescado-omega-3-gnc-120-capsulas.html
    Tamaño de porción: 1 cápsula (1,9 g) · 120 porciones por envase
    Contenido energético 13,5 kcal · Grasas 1,5 g · Carbohidratos 0 g ·
    Proteínas 0 g · Sodio 0 g ·
    Omega-3 totales 1 065 mg (EPA 734 mg · DHA 266 mg · otros 65 mg)

  Triple Strength Fish Oil Mini GNC 120 softgels (código GNC 100107031)
  https://gnc.com.mx/gnc-triple-strength-fish-oil-mini.html
    Tamaño de porción: 2 mini-cápsulas (2,15 g) · 60 porciones por envase
    Contenido energético 13,5 kcal · Grasas 1,5 g · Carbohidratos 0 g ·
    Proteínas 0 g · Sodio 0 g ·
    Omega-3 totales 1 065 mg (EPA 734 mg · DHA 266 mg · otros 65 mg)

  Triple Strength Fish Oil Flex GNC 60 cápsulas (código GNC 141604959)
  https://gnc.com.mx/gnc-fish-oil-triple-strength-fish-oil-flex-60-caps.html
    Tamaño de porción: 2 cápsulas (2,14 g) · 30 porciones por envase
    Contenido energético 13,5 kcal · Grasas 1,5 g · Carbohidratos 0 g ·
    Proteínas 0 g · Sodio 0 g ·
    Omega-3 totales 1 065 mg (EPA 734 mg · DHA 267 mg · otros 65 mg) ·
    Levagen® (palmitoiletanolamida) 300 mg · AprèsFlex® 100 mg
    (Boswellia serrata al 20 %).

Los cuatro Triple Strength son aceite de pescado (anchoa, sardina, caballa,
arenque…) y no declaran carbohidratos, proteínas ni sodio. Por qué estos y
no otros de GNC México: «cercano a 2 gramos» = porción de 1,8 a 2,2 g;
quedan fuera el Omega 3 + Resveratrol (1 cápsula de 2,32 g), el de CoQ10
(1,5 g), el Fish Oil 1000 (1,45 g), el Omega 3-6-9 (4,35 g por 3 cápsulas),
el de krill (1,76 g, no es de pescado) y los Nordic Naturals ProOmega y
Ultimate Omega (2,8 g). El DHA Xtra entra por el pedido anterior (1,6 g).

El DHA, el EPA, el total de omega 3, la vitamina E, Levagen y AprèsFlex no
tienen columna en smae_alimentos (la lista solo guarda los nutrientes
SMAE), así que no se inventan columnas: quedan anotados en el nombre del
producto y aquí. En las columnas de la lista van la energía, los macros y
el sodio que declara cada etiqueta; el peso de la porción va en peso bruto
y peso neto, y la cantidad sugerida es la de la porción (cápsulas). Lo que
la etiqueta no declara (fibra, azúcares, otras vitaminas y minerales, IG y
CG) queda en 0.

Idempotente: compara por (grupo, alimento); inserta lo que falta y actualiza
lo que ya existe con valores distintos. También deja las filas en la hoja
«Suplemento» de SMAE-5.xlsx y en catalogo_smae_web.json para que sigan ahí
si se reimporta el archivo desde la app. No toca pacientes ni menús.

Uso: python _agregar_omega3_gnc_bd.py [<bd_destino>] [--aplicar] [--sin-respaldo]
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
# Por porción de la etiqueta (1 equivalente = 1 porción). 'capsulas' es la
# cantidad sugerida (unidad: cápsula / cápsulas / mini-cápsulas) y
# 'porcion_g' el peso de la porción en gramos (peso bruto = peso neto).
OMEGA3_GNC = [
    # 480 mg de DHA de los 830 mg de omega 3 de la porción (57,8 %).
    {'alimento': 'Omega 3 DHA Xtra de pescado Nordic Naturals fresa '
                 '(GNC, 1.6 g por 2 cápsulas)',
     'capsulas': 2.0, 'unidad': 'cápsulas', 'porcion_g': 1.6,
     'energia_kcal': 11.0, 'proteina_g': 0.27, 'lipidos_g': 1.1,
     'hc_g': 0.15},
    {'alimento': 'Omega 3 Triple Strength Fish Oil GNC 60 cápsulas '
                 '(1.8 g por cápsula)',
     'capsulas': 1.0, 'unidad': 'cápsula', 'porcion_g': 1.8,
     'energia_kcal': 15.0, 'lipidos_g': 1.5},
    {'alimento': 'Omega 3 Triple Strength Fish Oil GNC 120 cápsulas '
                 '(1.9 g por cápsula)',
     'capsulas': 1.0, 'unidad': 'cápsula', 'porcion_g': 1.9,
     'energia_kcal': 13.5, 'lipidos_g': 1.5},
    {'alimento': 'Omega 3 Triple Strength Fish Oil Mini GNC 120 softgels '
                 '(2.15 g por 2 mini-cápsulas)',
     'capsulas': 2.0, 'unidad': 'mini-cápsulas', 'porcion_g': 2.15,
     'energia_kcal': 13.5, 'lipidos_g': 1.5},
    {'alimento': 'Omega 3 Triple Strength Fish Oil Flex GNC 60 cápsulas '
                 '(2.14 g por 2 cápsulas)',
     'capsulas': 2.0, 'unidad': 'cápsulas', 'porcion_g': 2.14,
     'energia_kcal': 13.5, 'lipidos_g': 1.5},
]
# Columnas de la BD (las mismas que usa _agregar_whey_gnc_bd.py)
NUTRIENTES = ('energia_kcal', 'proteina_g', 'lipidos_g', 'hc_g', 'fibra_g',
              'vitamina_a_ug', 'vitamina_c_mg', 'acido_folico_ug', 'hierro_mg',
              'potasio_mg', 'calcio_mg', 'sodio_mg', 'azucar_g',
              'indice_glucemico', 'carga_glucemica')
CAMPOS_BD = ('grupo', 'alimento', 'cantidad_sugerida', 'unidad',
             'peso_bruto_g', 'peso_neto_g') + NUTRIENTES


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
                cantidad_sugerida=f['capsulas'], unidad=f['unidad'],
                peso_bruto_g=f['porcion_g'], peso_neto_g=f['porcion_g'])
    for c in NUTRIENTES:
        fila[c] = float(f.get(c, 0.0))
    return {c: fila[c] for c in CAMPOS_BD}


def en_bd(ruta, aplicar, respaldo):
    con = sqlite3.connect(ruta)
    columnas = [d[1] for d in con.execute('PRAGMA table_info(smae_alimentos)')]
    filas = {f['alimento']: fila_bd(f) for f in OMEGA3_GNC}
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
            copia = ruta.with_name('%s_respaldo_omega3_gnc_%s.db' % (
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
    for f in OMEGA3_GNC:
        valores = {'grupo': GRUPO, 'alimento': f['alimento'],
                   'cantidad': f['capsulas'], 'unidad': f['unidad'],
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
    if (nuevos or cambios) and aplicar:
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
    faltan = [f for f in OMEGA3_GNC
              if normalizar(f['alimento']) not in existentes]
    print('[catalogo] %s: %d alimento(s) del grupo %s, faltan %d' % (
        CATALOGO.name, len(existentes), GRUPO, len(faltan)))
    if faltan and aplicar:
        siguiente = max(int(x.get('i') or 0) for x in datos) + 1
        for f in faltan:
            datos.append({
                'i': siguiente, 'n': f['alimento'],
                'q': _num(f['capsulas']), 'w': f['unidad'], 'c': '1',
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
