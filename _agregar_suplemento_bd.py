# -*- coding: utf-8 -*-
"""Agrega a la lista de alimentos el grupo «Suplemento» (sin equivalentes
SMAE) con la creatina monohidratada —Birdman, GNC Pro Performance y
MuscleTech—, sin energía, y crea la hoja del grupo en SMAE-5.xlsx (con su
columna de potasio) para que siga ahí si se vuelve a importar el archivo
desde la app.

Por porción (1 equivalente): 5 g de creatina monohidratada y 0 kcal,
0 g de grasas, carbohidratos y proteínas y 0 g de sodio, tal como declara
su etiqueta.
  - Birdman: etiqueta del sitio oficial (mx.birdman.com): 5 g (1 cuchara
    medidora), 0 kcal, 0 g de carbohidratos y azúcares.
  - GNC Pro Performance 5000 mg (envase de 510 g; gnc.com.mx, sku
    100106037), leída el 24 dic 2026 en su foto: «Tamaño de porción:
    1 cucharada (5,1 g)», 100 porciones por envase; creatina monohidratada
    5 g por porción (ingredientes: creatina monohidratada, dióxido de
    silicio).
  - MuscleTech sin sabor (envase de 400 g; gnc.com.mx, sku 141604882):
    «Tamaño de porción: 1 cucharada (5 g)», 80 porciones; creatina
    monohidratada micronizada 5 g por porción.
Las dos últimas entraron por el pedido del autor: «incluye 2 marcas más de
monohidrato de creatina de venta en Mexico». De venta también en GNC
México y sin cargar: Isopure Creapure, Yaoca Creapure y Elemental
Performance (5 g por porción); Mutant Creakong no es solo monohidrato
(mezcla tres creatinas).

Las proteínas whey de GNC del mismo grupo las carga
_agregar_whey_gnc_bd.py, las aisladas _agregar_aisladas_gnc_bd.py y los
omega 3 _agregar_omega3_gnc_bd.py (todos con los nutrientes de su etiqueta
por porción).

Idempotente: compara por (grupo, alimento) y no repite. No toca pacientes
ni menús.

Uso: python _agregar_suplemento_bd.py [<bd_destino>] [--aplicar] [--sin-respaldo]
     sin bd_destino usa la del proyecto; antes de escribir deja un respaldo
     de la BD (salvo con --sin-respaldo)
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
# Por porción (1 equivalente); lo demás va en cero (ver docstring)
SUPLEMENTOS = [
    {'alimento': 'Creatina monohidratada (Birdman)',
     'cantidad_sugerida': 5.0, 'unidad': 'g',
     'peso_bruto_g': 5.0, 'peso_neto_g': 5.0},
    # GNC Pro Performance 5000 mg: la cucharada pesa 5,1 g y aporta 5 g de
    # creatina monohidratada (98 g por 100 g)
    {'alimento': 'Creatina monohidratada (GNC Pro Performance)',
     'cantidad_sugerida': 5.1, 'unidad': 'g',
     'peso_bruto_g': 5.1, 'peso_neto_g': 5.1},
    {'alimento': 'Creatina monohidratada (MuscleTech)',
     'cantidad_sugerida': 5.0, 'unidad': 'g',
     'peso_bruto_g': 5.0, 'peso_neto_g': 5.0},
]
# Columnas que van en cero cuando el alimento no las trae
RESTO = ('energia_kcal', 'proteina_g', 'lipidos_g', 'hc_g', 'fibra_g',
         'vitamina_a_ug', 'vitamina_c_mg', 'acido_folico_ug', 'hierro_mg',
         'potasio_mg', 'calcio_mg', 'sodio_mg', 'azucar_g',
         'indice_glucemico', 'carga_glucemica')
CAMPOS_BD = ('grupo', 'alimento', 'cantidad_sugerida', 'unidad',
             'peso_bruto_g', 'peso_neto_g') + RESTO
# El mismo encabezado que sincronizar_smae.py pone a las hojas nuevas
# (con la columna de potasio al final, que las etiquetas sí declaran)
ENCABEZADOS = [
    'ALIMENTO', 'CANTIDAD SUGERIDA', 'UNIDAD', 'PESO REDONDO (G)',
    'PESO NETO (G)', 'ENERGÍA (KCAL)', 'PROTEINA (G)', 'LIPIDO (G)',
    'HIDRATO DE CARBONO (G)', 'FIBRA (G)', 'ACIDO FOLICO', 'CALCIO (MG)',
    'HIERRO (MG)', 'SODIO (MG)', 'AZUCAR POR EQUIVALENTE (G)',
    'INDICE GLUCEMICO', 'CARGA GLUCEMICA', 'POTASIO (MG)']


def normalizar(s):
    s = unicodedata.normalize('NFKD', str(s or ''))
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(s.lower().split())


def en_bd(ruta, aplicar, respaldo):
    con = sqlite3.connect(ruta)
    faltan = [f for f in SUPLEMENTOS if not con.execute(
        'SELECT 1 FROM smae_alimentos WHERE lower(grupo) = ? '
        'AND lower(alimento) = ?', (GRUPO.lower(), f['alimento'].lower())
    ).fetchone()]
    print('[bd] %s: %d alimento(s) del grupo %s, faltan %d' % (
        ruta.name, con.execute(
            'SELECT COUNT(*) FROM smae_alimentos WHERE grupo = ?',
            (GRUPO,)).fetchone()[0], GRUPO, len(faltan)))
    if faltan and aplicar:
        if respaldo:
            copia = ruta.with_name('%s_respaldo_suplemento_%s.db' % (
                ruta.stem, datetime.now().strftime('%Y%m%d_%H%M%S')))
            shutil.copy(ruta, copia)
            print('[bd] respaldo:', copia.name)
        with con:
            for f in faltan:
                fila = dict(f, grupo=GRUPO)
                fila = {c: fila.get(c, 0.0) for c in CAMPOS_BD}
                cur = con.execute(
                    'INSERT INTO smae_alimentos (%s) VALUES (%s)' % (
                        ', '.join(CAMPOS_BD), ', '.join('?' * len(CAMPOS_BD))),
                    tuple(fila[c] for c in CAMPOS_BD))
                print('[bd] insertado id_alimento=%d: %s' % (
                    cur.lastrowid, f['alimento']))
    con.close()
    return len(faltan)


def en_xlsx(aplicar):
    import openpyxl
    import smae_loader
    wb = openpyxl.load_workbook(XLSX)
    if GRUPO not in wb.sheetnames:
        wb.create_sheet(GRUPO)
        wb[GRUPO].append(ENCABEZADOS)
    ws = wb[GRUPO]
    encabezado = list(next(ws.iter_rows(min_row=1, max_row=1,
                                        values_only=True)))
    columna_nueva = False
    # la hoja pudo quedar de una corrida anterior sin la columna de potasio:
    # se completa (con 0 en lo que ya está escrito)
    if 'POTASIO (MG)' not in [str(c or '').strip().upper() for c in encabezado]:
        col = len(encabezado) + 1
        ws.cell(row=1, column=col, value='POTASIO (MG)')
        for fila_i in range(2, ws.max_row + 1):
            ws.cell(row=fila_i, column=col, value=0)
        encabezado.append('POTASIO (MG)')
        columna_nueva = True
        print('[xlsx] columna de potasio completada')
    mapa = smae_loader._mapear_columnas(encabezado)
    ya = {normalizar(r[0]) for r in ws.iter_rows(min_row=2, max_col=1,
                                                  values_only=True) if r[0]}
    nuevos = []
    for f in SUPLEMENTOS:
        if normalizar(f['alimento']) in ya:
            continue
        # claves de smae_loader (otro nombre para las columnas de la BD)
        valores = {'grupo': GRUPO, 'alimento': f['alimento'],
                   'cantidad': f['cantidad_sugerida'], 'unidad': f['unidad'],
                   'peso_bruto': f['peso_bruto_g'], 'peso_neto': f['peso_neto_g'],
                   'energia': f.get('energia_kcal', 0.0),
                   'proteina': f.get('proteina_g', 0.0),
                   'lipidos': f.get('lipidos_g', 0.0),
                   'hc': f.get('hc_g', 0.0),
                   'fibra': f.get('fibra_g', 0.0),
                   'acido_folico': f.get('acido_folico_ug', 0.0),
                   'hierro': f.get('hierro_mg', 0.0),
                   'potasio': f.get('potasio_mg', 0.0),
                   'calcio': f.get('calcio_mg', 0.0),
                   'sodio': f.get('sodio_mg', 0.0),
                   'azucar': f.get('azucar_g', 0.0),
                   'ig': 0.0, 'cg': 0.0}
        fila = [''] * len(encabezado)
        for campo, col in mapa.items():
            fila[col] = valores.get(campo, 0.0)
        nuevos.append(fila)
    print('[xlsx] hoja %s: %d alimento(s) nuevo(s)' % (GRUPO, len(nuevos)))
    if aplicar and (nuevos or columna_nueva):
        for fila in nuevos:
            ws.append(fila)
        wb.save(XLSX)
        print('[xlsx] guardado')
    wb.close()
    return len(nuevos)


def en_catalogo(aplicar):
    """Deja también las creatinas en catalogo_smae_web.json (misma ficha
    que _agregar_omega3_gnc_bd.py)."""
    datos = json.loads(CATALOGO.read_text(encoding='utf-8'))
    existentes = {normalizar(x.get('n')) for x in datos
                  if normalizar(x.get('g')) == GRUPO.lower()}
    faltan = [f for f in SUPLEMENTOS
              if normalizar(f['alimento']) not in existentes]
    print('[catalogo] %s: %d alimento(s) del grupo %s, faltan %d' % (
        CATALOGO.name, len(existentes), GRUPO, len(faltan)))
    if faltan and aplicar:
        siguiente = max(int(x.get('i') or 0) for x in datos) + 1
        for f in faltan:
            datos.append({
                'i': siguiente, 'n': f['alimento'],
                'q': '%g' % f['cantidad_sugerida'], 'w': f['unidad'],
                'c': '1', 'g': GRUPO, 's': GRUPO,
                'e': '0', 'p': '0', 'l': '0', 'h': '0'})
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
          + ' (faltaban %d en la BD, %d en el xlsx y %d en el catalogo)'
          % (bd, xlsx, catalogo))
    return 0


if __name__ == '__main__':
    sys.exit(main())
