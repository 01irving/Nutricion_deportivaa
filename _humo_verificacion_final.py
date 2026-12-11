# -*- coding: utf-8 -*-
"""Prueba de humo de verificación final (19 nov): RutinasTab real en BD
temporal SIN semanales guardadas (el caso de la BD de uso diario).
Chequea lo dejado pendiente de la sesión del 17:
  - franja de Progresión con el texto nuevo (ciclos 4 semanas, sin 2-10 %)
    y secciones ACSM intactas;
  - bases de Ciclos solo con Semana actual + semanales guardadas;
  - flujo completo: cargar plantilla -> guardar semanal -> generar ciclo
    de 2 mesociclos -> GUARDAR -> APLICAR AL PACIENTE -> PDF;
  - barra de estado se restablece al cambiar de sub-pestaña.
Y lo nuevo de la sesión del 19 (1RM → pesos de la rutina semanal):
  - % del 1RM por NIVEL del paciente (ACSM 2009: principiante 65 % con
    +2,5 % semanal, intermedio 75 % y avanzado 85 % con +5 %), limitado
    por el cuadro 18.8 NSCA, catálogo completo en la calculadora;
  - al GUARDAR un 1RM se aplica al ejercicio en las 4 semanas (Semana 1
    = % del nivel, rampa semanal y deloading -10 % en la 4.ª);
  - llenado de la columna Peso desde el 1RM (semana actual y mesociclo
    Semana 1-4 con su rampa semanal), sobrescribiendo y sin tocar lo que
    no tiene 1RM registrado;
  - GENERAR en Ciclos toma el peso base del 1RM cuando el ejercicio no
    tiene peso manual (y respeta el manual), con nota nueva en CIC_NOTAS;
  - APLICAR MESOCICLO: las semanas EDITADAS de las ranuras Semana 1-4
    al paciente (Semana 1 como rutina activa y las 4 al historial).
Y lo nuevo (2 dic): progresión de cada semana por OBJETIVO (ACSM 2009,
Position Stand «Progression Models in Resistance Training for Healthy
Adults»; pedido del autor: «opciones de progresión para cada semana
según si son para fuerza, hipertrofia o resistencia»):
  - selector Objetivo (Fuerza / Hipertrofia / Resistencia) y botón
    📈 PROGRESIÓN SEMANAL en el panel de la rutina semanal, con la fila
    nueva cabiendo en la ventana de 960 px;
  - rampa y % del 1RM por objetivo y nivel (Hipertrofia = los valores de
    siempre; Fuerza sube la carga; Resistencia la mantiene);
  - tabla Semana 1-4 por objetivo y modo, ventana de progresión con
    radio/nivel en vivo y retirada de trazas al cerrar;
  - armado desde 1RM por objetivo (nuevo modo "reps"), armar mesociclo
    con el volumen del objetivo, pesos desde 1RM y 1RM guardado;
  - descanso entre series del objetivo y cuestionario ARMAR con la
    tabla, 5 modos y el recomendado del objetivo primero;
  - Semana 4 de deloading OPCIONAL (casilla «Deload S4» del panel y del
    cuestionario; pedido del autor: «el deloading casi no aplica» y
    luego «arma la semana 4ta normal si selecciono descarga aplicas la
    descarga»): las 4 semanas se arman SIEMPRE — la 4.ª sale normal
    (continúa la rampa) y la casilla la convierte en descarga.
Y lo nuevo (10 dic): la impresión de la rutina describe cada ejercicio
UNA sola vez (pedido del autor: «cuando imprima la rutina en la
descripción revisa que los ejercicios se impriman una vez y no se
repitan tanto en imprimir descripción o imprimir ambos»):
  - en DESCRIPCIÓN y en AMBOS el detalle (prescripción, ilustración y
    descripción) sale la primera vez que aparece el ejercicio, aunque la
    rutina lo repita otro día, en la misma tabla o con otro nombre; las
    tablas por día siguen trayendo todas sus filas y TABLA no describe nada;
  - el ejercicio de varios días anota sus días y, si cambia la
    prescripción, se agrupa por prescripción en vez de repetir cada día;
  - los menús de GUARDAR PDF de la rutina (la del paciente y la semanal)
    guardan lo de la opción elegida (tabla semanal, descripciones de
    ejercicios o ambas).
Y lo nuevo (10 dic): el estiramiento (pedido del autor: «revisa si guardar
pdf en estiramiento guarda los ejercicios seleccionados»; ya lo hacía, no
hubo que cambiar la app, solo se fija en la prueba):
  - el botón GUARDAR PDF de la pestaña Estiramiento guarda, donde elija el
    usuario, un PDF con SOLO los estiramientos de la tabla del paciente
    (resumen y detalle de cada uno, con su momento, su duración y su
    ilustración); sin paciente o sin selección solo avisa y cancelar el
    diálogo no guarda nada; IMPRIMIR ESTIRAMIENTOS genera el mismo PDF.
Y lo nuevo (11 dic): etiquetas legibles en los PDF (pedido del autor:
«arregla las etiquetas»):
  - en los 8 PDF que traen la caja de datos del paciente (rutina,
    calentamiento, estiramiento, antecedentes, somatotipo, composición
    corporal, equivalentes y suplementos) las etiquetas Nombre, Edad… van
    en blanco sobre la columna oscura; antes eran gris oscuro y no se leían;
  - en equivalentes el renglón TOTAL va oscuro y en negrita sobre su fondo
    claro (antes era blanco y no se veía); las etiquetas de las filas claras
    de antropometría siguen oscuras, como deben.
Y lo nuevo (10 dic): el calentamiento con SELECCIÓN del paciente, con la
lógica de estiramientos (pedido del autor: «permite seleccionar los
ejercicios de la rutina de calentamiento y los colocas en una tabla
propios del paciente los cuales son los que se guardan y se imprimen
como en la logica de estiramiento»):
  - filtro de zona y lista del catálogo, tabla del paciente (#, Ejercicio,
    Zona, Duración) con Quitar, Vaciar, IMPRIMIR, GUARDAR PDF y
    + AÑADIR; se guarda en cada acción y no deja nada pendiente al cerrar
    (salió el GUARDAR y la caja de orden del modelo viejo);
  - el orden es el de añadido, un ejercicio no entra dos veces y cada
    paciente tiene su tabla; solo lo seleccionado va al plan y a los PDF
    de IMPRIMIR y de GUARDAR PDF (cancelar el diálogo no guarda nada), y
    con la tabla vacía IMPRIMIR avisa;
  - quien ya tenía orden o duración ajustados conserva su rutina completa
    al convertirse a la selección, y tras vaciar no se vuelve a convertir.
Y lo nuevo (8 dic): la pregunta al cerrar con cambios sin guardar
(pedido del autor: «cuando intente cerrar el programa verifica si hubo
algún cambio y pregunta si quieres guardar los cambios; si dice sí
permite guardar, si dice no no guardes los cambios realizados»):
  - la app COMPLETA sobre esta BD: la ✕ sin cambios cierra directo;
    con cambios pregunta, SÍ guarda todo sin avisos y cierra, NO cierra
    sin guardar, cerrar la pregunta vuelve a la app;
  - lo que no se puede guardar (falta la fecha, el nombre o el paciente)
    se marca con su motivo, se guarda lo demás y la app NO se cierra
    (nunca un registro sin paciente);
  - un paciente nuevo guarda primero y lo demás queda bajo él;
  - lo escrito es del paciente que estaba activo: se le guarda a él
    aunque después se cambie de paciente (impedancia, ISAK y semana);
  - falsos positivos: buscar un paciente por el nombre, cambiar de
    paciente, recorrer pestañas, días y ranuras, TOMAR DE FÓRMULAS,
    GUARDAR/LIMPIAR... no cuentan como cambios;
  - la celda a medio editar al cerrar se confirma; ranuras vacías no se
    aplican (borrarían la rutina); y el diálogo real con sus botones.
Y lo nuevo (7 dic): «Añadir del catálogo» con lista de GRUPO muscular
(pedido del autor: «una lista desplegable con los diferentes tipos de
grupos musculares ... y cuando seleccione uno de ellos me aparezcan los
ejercicios»):
  - el grupo elegido filtra la lista de ejercicio («Todos» por defecto
    deja el catálogo completo) y ＋ AÑADIR toma el ejercicio filtrado;
  - la fila cabe en la ventana de 960 px (antes ↑, ↓ y el día quedaban
    fuera del panel) y en la mínima de 880 se oculta la etiqueta;
  - la lista abierta se ensancha al nombre más largo y muestra el grupo
    entero (los nombres del catálogo llegan a 114 caracteres).
"""
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import tkinter as tk
from tkinter import ttk

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import database  # noqa: E402

TMP = Path(tempfile.mkdtemp(prefix="humo_verificacion_"))
database.DB_PATH = TMP / "prueba.db"
database.init_db()

import calculadora_1rm  # noqa: E402
import rutinas_tab  # noqa: E402
from rutinas_tab import (  # noqa: E402
    CIC_BASE_MODEO, CIC_DELOAD_PESO, CIC_DELOAD_SERIES, CIC_MODOS,
    CIC_SECUENCIAS, DIAS_SEMANA, PLANTILLAS_SEMANA, SEM_NIVELES_ACSM,
    SEM_OBJETIVOS, SEM_OBJETIVOS_ACSM, _discos_2_5, _sem_filas_progresion,
    _sem_mult_peso, _sem_pct_reps, _sem_rampa_nivel,
)

raiz = tk.Tk()
raiz.withdraw()

# la app registra esta variante compacta en nutricion_deportiva.py;
# el arnés la reproduce para que RutinasTab real construya igual
_estilo = ttk.Style(raiz)
try:
    _estilo.layout("Gym.Treeview.Compacta", _estilo.layout("Treeview"))
except tk.TclError:
    pass


class App:
    id_paciente_antro = None


chequeos = []


def chequear(nombre, condicion):
    chequeos.append((nombre, bool(condicion)))
    print(("OK  " if condicion else "FALLO") + " · " + nombre)


rt = rutinas_tab.RutinasTab(App())
nb = ttk.Notebook(raiz)
rt.create(nb)
nb.pack(fill="both", expand=True)
raiz.geometry("1200x800+40+40")
raiz.update_idletasks()
raiz.update()

# 1) Sub-pestañas: la pestaña Progresión ya no existe y Ciclos es la 4ª
nombres_sub = []
for iid in rt.notebook_rut.tabs():
    nombres_sub.append(rt.notebook_rut.tab(iid, "text").strip())
chequear("sub-pestañas: sin Progresión (Calentamiento, Rutina, "
         "Estiramiento, Ciclos)",
         nombres_sub == ["Calentamiento", "Rutina", "Estiramiento",
                         "Ciclos"])
fuente = Path(rutinas_tab.__file__).read_text(encoding="utf-8")
chequear("código: sin restos del módulo de Progresión",
         "_crear_tab_progresion" not in fuente
         and "CONTENIDO_PROGRESION" not in fuente
         and "REGLAS_GENERALES_PROGRESION" not in fuente)
rt.notebook_rut.select(3)
raiz.update_idletasks()
raiz.update()
chequear("sub-pestaña 3: es Ciclos (título RUTINAS · CICLOS)",
         rt.titulo.cget("text") == "RUTINAS · CICLOS")

# 2) Bases de Ciclos: vacías sin semana cargada ni semanales guardadas
chequear("bases Ciclos: lista vacía al inicio (BD sin semanales)",
         len(rt.tree_cic_base.get_children()) == 0)

# 2b) 1RM → pesos: % del 1RM por repeticiones (cuadro 18.8 NSCA dentro
# de los rangos del ACSM 2009) y catálogo completo en el selector
chequear("1RM: % por reps del cuadro 18.8 (4-6→90, 8-12→80, 10-12→75, 12→67)",
         calculadora_1rm.pct_para_reps("4-6") == 90
         and calculadora_1rm.pct_para_reps("8-12") == 80
         and calculadora_1rm.pct_para_reps("10-12") == 75
         and calculadora_1rm.pct_para_reps("12") == 67)
chequear("1RM: el extremo bajo manda en el rango y '12-10-8' toma el 12",
         calculadora_1rm.pct_para_reps("12-10-8") == 67
         and calculadora_1rm.pct_para_reps("8-10") == 80)
chequear("1RM: más de 15 reps → 60 % (ACSM resistencia) y sin reps → None",
         calculadora_1rm.pct_para_reps("16-20") == 60
         and calculadora_1rm.pct_para_reps("al fallo") is None
         and calculadora_1rm.pct_para_reps("") is None)
chequear("1RM: carga = % del 1RM para las reps (100 kg y 10-12 → 75 kg)",
         calculadora_1rm.carga_desde_1rm(100, "10-12") == (75.0, 75.0))
nombres_cat, tren_cat = calculadora_1rm.ejercicios_catalogo()
chequear("1RM: el selector trae TODO el catálogo (presets + rutinas_ejercicios)",
         len(nombres_cat) >= 126
         and all(p in nombres_cat for p in calculadora_1rm.EJERCICIOS))
chequear("1RM: el tren del catálogo se infiere (piernas/glúteos inferior)",
         tren_cat["Sentadilla"] == "inferior"
         and tren_cat["Press de banca"] == "superior")
chequear("niveles ACSM: principiante 65 % +2,5 %; intermedio 75 % y avanzado 85 % +5 %; S4 deloading",
         rutinas_tab._sem_rampa_nivel("Principiante")
         == (65, (1.00, 1.025, 1.025 ** 2, CIC_DELOAD_PESO))
         and rutinas_tab._sem_rampa_nivel("Intermedio")
         == (75, (1.00, 1.05, 1.05 ** 2, CIC_DELOAD_PESO))
         and rutinas_tab._sem_rampa_nivel("Avanzado")
         == (85, (1.00, 1.05, 1.05 ** 2, CIC_DELOAD_PESO)))
chequear("niveles ACSM: el % de la Semana 1 queda limitado por el cuadro 18.8",
         rutinas_tab._sem_pct_reps("10-12") == 65
         and rutinas_tab._sem_pct_reps("10-12", "Intermedio") == 75
         and rutinas_tab._sem_pct_reps("10-12", "Avanzado") == 75
         and rutinas_tab._sem_pct_reps("8-12", "Avanzado") == 80
         and rutinas_tab._sem_pct_reps("15-20", "Avanzado") == 65
         and rutinas_tab._sem_pct_reps("al fallo") is None)

# 3) Cargar plantilla del estudio en Semana (misma vía que la app)
rt._sem_refrescar_selector()
iid_fija = next(i for i, v in rt._sem_selector_map.items() if v[0] == "fija")
rt.tree_sem_selector.selection_set(iid_fija)
rt._sem_cargar_seleccionada()
raiz.update()
con_ej = sum(1 for d in rt._sem_datos.values() if d.get("ejercicios"))
n_ej = sum(len(d.get("ejercicios") or []) for d in rt._sem_datos.values())
chequear("Semana: plantilla del estudio cargada con días y ejercicios",
         con_ej >= 3 and n_ej >= 10)
chequear("Semana: la plantilla del estudio trae su prescripción (series/reps)",
         all(f.get("series") and f.get("repeticiones")
             for d in rt._sem_datos.values()
             for f in d.get("ejercicios") or []))
# el peso lo escribe el usuario en la tabla; se pone en la primera ficha
# para probar la matemática de progresión del ciclo
primera_ficha = next(f for d in rt._sem_datos.values()
                     for f in d.get("ejercicios") or [])
primera_ficha["peso"] = "50 kg"

# tras cargar, la base única es la Semana actual
rt._cic_refrescar_bases()
bases = rt.tree_cic_base.get_children()
chequear("bases Ciclos: solo 'Semana actual' tras cargar la semana",
         len(bases) == 1 and bases[0] == "__actual__")

# 4) GUARDAR la semana -> aparece sola como base guardada
rt.entrada_sem_nombre.delete(0, tk.END)
rt.entrada_sem_nombre.insert(0, "Verificación Semanal")
rt._sem_guardar()
raiz.update()
guardadas = database.get_rutinas_guardadas(semanal=1)
chequear("GUARDAR: semanal en la BD", len(guardadas) == 1)
bases = rt.tree_cic_base.get_children()
valores = [rt.tree_cic_base.item(i, "values") for i in bases]
chequear("bases Ciclos: 'Semana actual' + la recién guardada, sin plantillas",
         len(bases) == 2
         and valores[0][0] == "Semana actual"
         and valores[1][0] == "Verificación Semanal")

# 5) Generar ciclo de 2 mesociclos desde la Semana actual
rt.tree_cic_base.selection_set("__actual__")
rt._cic_elegir_base()
rt.entrada_cic_nombre.delete(0, tk.END)
rt.entrada_cic_nombre.insert(0, "Verificación Ciclo")
rt.cic_objetivo_var.set("Hipertrofia")
rt.cic_n_var.set("2")
rt._cic_generar()
raiz.update()
bloques = rt._cic_datos["bloques"]
chequear("GENERAR: 2 mesociclos × 4 semanas",
         len(bloques) == 2 and all(len(b["semanas"]) == 4 for b in bloques))
chequear("GENERAR: secuencia Hipertrofia volumen -> intensiva",
         bloques[0]["objetivo"] == "Hipertrofia · volumen"
         and bloques[1]["objetivo"] == "Hipertrofia · intensiva")
chequear("GENERAR: reps 10-12 -> 8-10 entre bloques",
         bloques[0]["reps"] == "10-12" and bloques[1]["reps"] == "8-10")
tipos = [s["tipo"] for s in bloques[0]["semanas"]]
chequear("GENERAR: semanas 1-3 de carga y 4 de deload",
         tipos == ["Carga", "Carga", "Carga", "Deload"])
dia_con = next(d for d, fs in bloques[0]["dias"].items() if fs)
fila = bloques[0]["dias"][dia_con][0]
s_base = int(next(re.finditer(r"\d+", fila["series_base"])).group())
kg_base = rutinas_tab.RutinasTab._cic_num_peso(fila["peso_base"])
tabla = rt._cic_bloque_actual()
celdas = []
sem = bloques[0]["semanas"]
for s in sem:
    if s["tipo"] == "Deload":
        n_series = max(1, round(s_base * CIC_DELOAD_SERIES))
        mult = CIC_DELOAD_PESO
    elif s.get("series_extra"):
        n_series = s_base + s["series_extra"]
        mult = s["peso_mult"]
    else:
        n_series = s_base
        mult = s["peso_mult"]
    celdas.append((n_series, _discos_2_5(kg_base * mult)))
chequear("progresión: S3 suma +1 serie", celdas[2][0] == s_base + 1)
chequear("deload S4: mitad de series", celdas[3][0] == max(1, round(s_base * 0.5)))
chequear("progresión: peso S2/S3 +2.5 %/+5 % redondeado a discos",
         celdas[1][1] == _discos_2_5(kg_base * 1.025)
         and celdas[2][1] == _discos_2_5(kg_base * 1.05))
chequear("deload S4: peso -10 % redondeado a discos",
         celdas[3][1] == _discos_2_5(kg_base * 0.90))
chequear("tabla Ciclos pintada con filas del mesociclo",
         len(rt.tree_cic.get_children()) > 0)
chequear("modos disponibles: carga / repeticiones / ambos / doble",
         CIC_MODOS == ("Por carga", "Por repeticiones", "Ambos", "Doble")
         and rt.cic_modo_var.get() == "Por carga")
chequear("referencia bibliográfica: cita por cada modo",
         tuple(CIC_BASE_MODEO) == CIC_MODOS
         and CIC_BASE_MODEO["Por carga"].startswith("ACSM")
         and "Plotkin" in CIC_BASE_MODEO["Por repeticiones"]
         and "Chaves" in CIC_BASE_MODEO["Por repeticiones"]
         and CIC_BASE_MODEO["Ambos"].startswith("ACSM")
         and "Plotkin" in CIC_BASE_MODEO["Doble"])
chequear("referencia: el ciclo Por carga cita ACSM 2009",
         rt._cic_datos.get("base_cientifica", "").startswith("ACSM")
         and "ACSM" in rt.lbl_cic_info.cget("text"))

# 5b) GENERAR cargó las 4 semanas del mesociclo 1 en Semana 1-4
chequear("ranuras: Semana 1 activa tras generar", rt._sem_n == 1)
sesiones_ranuras = []
for n in (1, 2, 3, 4):
    datos_n = rt._sem_semanas.get(n) or {}
    sesiones_ranuras.append(
        next((d["sesion"] for d in datos_n.values() if d.get("sesion")), ""))
chequear("ranuras: las 4 semanas quedaron cargadas con su etiqueta",
         all(sesiones_ranuras)
         and "Semana 1" in sesiones_ranuras[0]
         and "Deload" in sesiones_ranuras[3])
fila_r1 = next((e for d in rt._sem_semanas[1].values()
                for e in d.get("ejercicios") or []), None)
fila_r4 = next((e for d in rt._sem_semanas[4].values()
                for e in d.get("ejercicios") or []), None)
chequear("ranuras: Semana 1 conserva la prescripción base",
         fila_r1 is not None and int(fila_r1["series"]) == s_base
         and fila_r1["repeticiones"] == "10-12"
         and fila_r1["peso"] == f"{_discos_2_5(kg_base):g} kg")
chequear("ranuras: Semana 4 con mitad de series (deloading)",
         fila_r4 is not None
         and int(fila_r4["series"]) == max(1, round(s_base * 0.5)))
# cambiar de ranura muestra la semana que quedó guardada en ella
rt._sem_elegir_semana(2)
fila_r2 = next((e for d in rt._sem_datos.values()
                for e in d.get("ejercicios") or []), None)
chequear("ranuras: cambiar a Semana 2 muestra su semana (+2.5 % carga)",
         fila_r2 is not None
         and fila_r2["peso"] == f"{_discos_2_5(kg_base * 1.025):g} kg")
rt._sem_elegir_semana(1)

# 5c) Modo de progresión: por repeticiones y ambos
rt.cic_modo_var.set("Por repeticiones")
rt._cic_generar()
raiz.update()
sem_reps = rt._cic_datos["bloques"][0]["semanas"]
chequear("modo reps: carga constante en S1-S3",
         all(s["peso_mult"] == 1.00 for s in sem_reps[:3]))
chequear("modo reps: el rango sube 1 rep por semana",
         [s["reps_txt"] for s in sem_reps[:3]]
         == ["10-12", "11-13", "12-14"])
chequear("modo reps: el deloading vuelve al rango base",
         sem_reps[3]["reps_txt"] == "10-12")
rt.cic_modo_var.set("Ambos")
rt._cic_generar()
raiz.update()
sem_ambos = rt._cic_datos["bloques"][0]["semanas"]
chequear("modo ambos: la carga también sube (ramp del bloque)",
         [s["peso_mult"] for s in sem_ambos[:3]] == [1.00, 1.025, 1.05])
chequear("modo ambos: el rango sube a la vez (doble progresión)",
         [s["reps_txt"] for s in sem_ambos[:3]]
         == ["10-12", "11-13", "12-14"])
fila_a2 = next((e for d in rt._sem_semanas[2].values()
                for e in d.get("ejercicios") or []), None)
chequear("modo ambos: ranuras re-cargadas con el modo elegido",
         fila_a2 is not None and fila_a2["repeticiones"] == "11-13")

# 5d) Modo Doble: reps suben dentro del rango y reinician al subir carga
chequear("rango partido: 8-12 -> ('8-10', '10-12')",
         rutinas_tab.RutinasTab._cic_rango_partido("8-12")
         == ("8-10", "10-12"))
rt.cic_modo_var.set("Doble")
rt._cic_generar()
raiz.update()
sem_doble = rt._cic_datos["bloques"][0]["semanas"]
chequear("modo doble: S1 mitad baja del rango con carga base",
         sem_doble[0]["peso_mult"] == 1.00
         and sem_doble[0]["reps_txt"] == "10-11")
chequear("modo doble: S2 llega arriba del rango con la misma carga",
         sem_doble[1]["peso_mult"] == 1.00
         and sem_doble[1]["reps_txt"] == "11-12")
chequear("modo doble: S3 sube la carga y reinicia abajo del rango",
         sem_doble[2]["peso_mult"] == 1.05
         and sem_doble[2]["reps_txt"] == "10-11")
chequear("modo doble: deloading S4 con el rango completo",
         sem_doble[3]["peso_mult"] == CIC_DELOAD_PESO
         and sem_doble[3]["reps_txt"] == "10-12")
fila_d3 = next((e for d in rt._sem_semanas[3].values()
                for e in d.get("ejercicios") or []), None)
chequear("modo doble: ranura Semana 3 con carga nueva y reps reiniciadas",
         fila_d3 is not None
         and fila_d3["repeticiones"] == "10-11"
         and fila_d3["peso"] == f"{_discos_2_5(kg_base * 1.05):g} kg")
chequear("notas: doble progresión citada (Plotkin 2022)",
         any("Doble progresion" in n and "Plotkin" in n
             for n in rt._cic_datos["notas"]))
chequear("referencia: el modo Doble cita Plotkin/Chaves y ACSM",
         "Plotkin" in rt._cic_datos.get("base_cientifica", "")
         and "Chaves" in rt._cic_datos.get("base_cientifica", "")
         and "ACSM" in rt._cic_datos.get("base_cientifica", ""))

# 5e) Pesos desde 1RM en la rutina semanal (menú «🏋 1RM ▾»): menú con
# el selector de nivel (ACSM 2009), botón y opciones; con un 1RM de
# sesión para la primera ficha, el llenado del mesociclo sobrescribe el
# peso de las 4 ranuras y deja intactos los ejercicios sin 1RM registrado
chequear("menú 1RM: nivel del paciente (3 niveles) + opciones y rutinas del nivel",
         hasattr(rt, "btn_sem_1rm") and hasattr(rt, "menu_sem_1rm")
         and rt.menu_sem_1rm.index("end") == 11
         and rt._sem_nivel_var.get() == "Principiante")
chequear("nota nueva: base del % del 1RM citada en CIC_NOTAS",
         any("cuadro 18.8" in n and "ACSM 2009" in n
             for n in rt._cic_datos["notas"]))


def _ficha_ranura(n):
    """Primera ficha de la ranura Semana n."""
    return next((e for d in rt._sem_semanas[n].values()
                 for e in d.get("ejercicios") or []), None)


def _ejercicios_ranura(n):
    dia = next((d for d in rt._sem_semanas[n].values()
                if d.get("ejercicios")), None)
    return dia.get("ejercicios") if dia else []


nombre_1rm = _ficha_ranura(1)["nombre"]
rt.rm_sesion = {"ejercicio": nombre_1rm, "metodo": "Baechle (NSCA 2000)",
                "peso": 60.0, "rpe": None, "repeticiones": 8,
                "resultado": 100.0}
peso_antes = _ficha_ranura(1)["peso"]
rt._sem_pesos_desde_1rm(True)
raiz.update()
chequear("pesos desde 1RM: sobrescribe el peso que había en la ranura",
         _ficha_ranura(1)["peso"] != peso_antes)
chequear("pesos desde 1RM: Semana 1 = 65 % de un 1RM de 100 kg "
         "(nivel principiante, cuadro 18.8)",
         _ficha_ranura(1)["peso"] == "65 kg")
ok_rampas = True
for n in (1, 2, 3, 4):
    ficha_n = _ficha_ranura(n)
    _base, mults_n = rutinas_tab._sem_rampa_nivel(
        rt._sem_nivel_var.get())
    pct_n = rutinas_tab._sem_pct_reps(
        ficha_n["repeticiones"], rt._sem_nivel_var.get())
    esperado = f"{_discos_2_5(100.0 * pct_n / 100.0 * mults_n[n - 1]):g} kg"
    if ficha_n["peso"] != esperado:
        ok_rampas = False
        print("   ranura", n, ficha_n["repeticiones"],
              "->", ficha_n["peso"], "≠", esperado)
chequear("pesos desde 1RM: cada ranura con su rampa semanal "
         "(+2,5 % semanal y deloading -10 %)", ok_rampas)
chequear("pesos desde 1RM: los ejercicios sin 1RM quedan con su peso previo",
         len(_ejercicios_ranura(1)) < 2
         or not _ejercicios_ranura(1)[1]["peso"])
chequear("pesos desde 1RM: la barra de estado reporta el llenado y el nivel",
         "Pesos desde 1RM" in rt.lbl_estado.cget("text")
         and "nivel Principiante" in rt.lbl_estado.cget("text"))

# 5f) Al GUARDAR un 1RM en la calculadora se aplica AL EJERCICIO en las
# 4 semanas: Semana 1 = % del nivel, rampa semanal y deloading en la 4.ª
rt._sem_nivel_var.set("Principiante")
rt._sem_aplicar_rm_guardado({
    "ejercicio": nombre_1rm, "metodo": "Baechle (NSCA 2000)",
    "peso": 60.0, "rpe": None, "repeticiones": 8, "resultado": 100.0,
})
raiz.update()
pesos_5f = [_ficha_ranura(n)["peso"] for n in (1, 2, 3, 4)]
chequear("1RM guardado: aplicado a las 4 semanas (65 · 67.5 · 67.5 kg "
         "y deloading 57.5 kg)",
         pesos_5f == ["65 kg", "67.5 kg", "67.5 kg", "57.5 kg"])
chequear("1RM guardado: barra de estado con el detalle por semana",
         "GUARDADO y aplicado" in rt.lbl_estado.cget("text")
         and "S4 deloading" in rt.lbl_estado.cget("text"))
apariciones = [e for d in rt._sem_semanas[1].values()
               for e in d.get("ejercicios") or []
               if rutinas_tab._normalizar(e.get("nombre"))
               == rutinas_tab._normalizar(nombre_1rm)]
chequear("1RM guardado: aplicado a TODAS las apariciones (Lunes y Jueves)",
         len(apariciones) >= 2
         and all(e["peso"] == "65 kg" for e in apariciones))
rt._sem_nivel_var.set("Intermedio")
rt._sem_aplicar_rm_guardado({
    "ejercicio": nombre_1rm, "metodo": "Baechle (NSCA 2000)",
    "peso": 60.0, "rpe": None, "repeticiones": 8, "resultado": 100.0,
})
raiz.update()
chequear("1RM guardado: nivel intermedio aplica 75 % en la Semana 1",
         _ficha_ranura(1)["peso"] == "75 kg")
rt._sem_aplicar_rm_guardado({
    "ejercicio": "Ejercicio inexistente", "metodo": "x", "peso": 1,
    "rpe": None, "repeticiones": 1, "resultado": 50.0,
})
chequear("1RM guardado: ejercicio fuera de las ranuras solo informa",
         "no está en las ranuras" in rt.lbl_estado.cget("text"))
chequear("1RM guardado: GUARDAR dispara la aplicación desde la calculadora",
         "al_guardar(dict(datos))"
         in Path(calculadora_1rm.__file__).read_text(encoding="utf-8")
         and "al_guardar=self._sem_aplicar_rm_guardado" in fuente)
# el nivel intermedio se queda activo para las expectativas de 7b/7c
# (base del 1RM al 75 %, igual que el cuadro 18.8 para 10-12 reps)

# 6) GUARDAR ciclo
rt._cic_guardar()
raiz.update()
ciclos_bd = database.get_rutinas_ciclos(None)
chequear("GUARDAR ciclo: visible en rutinas_ciclos",
         len(ciclos_bd) == 1 and ciclos_bd[0]["nombre"] == "Verificación Ciclo")

# 7) APLICAR AL PACIENTE: 8 semanas en el historial de Semana
datos_pac = {c: "" for c in database.CAMPOS}
datos_pac.update({"nombre": "Paciente Prueba", "deporte": "Fisicoculturismo"})
id_pac = database.guardar_paciente(datos_pac)
rt.cargar(id_pac)
raiz.update()
rt._cic_aplicar()
raiz.update()
historial = database.get_rutinas_historial(id_pac)
nombres = [h["nombre_semana"] for h in historial]
chequear("APLICAR: 8 semanas en el historial", len(nombres) == 8)
chequear("APLICAR: etiqueta Mesociclo/bloque/Semana y Deload en la 4 y 8",
         any("Mesociclo 1 (Hipertrofia · volumen) · Semana 4 (Deload)" in n
             for n in nombres)
         and any("Mesociclo 2 (Hipertrofia · intensiva) · Semana 4 (Deload)"
                 in n for n in nombres))
id_deload = next(h["id_historial"] for h in historial
                 if "Semana 4 (Deload)" in h["nombre_semana"])
detalle_deload = database.get_rutina_historial(id_deload)["dias"]
series_deload = detalle_deload[0]["ejercicios"][0]["series"]
serie_base_txt = str(fila["series_base"])
n_base = int(next(re.finditer(r"\d+", serie_base_txt)).group())
chequear("APLICAR: semana deload guardada con mitad de series",
         int(series_deload) == max(1, round(n_base * 0.5)))
peso_deload = detalle_deload[0]["ejercicios"][0]["peso"]
chequear("APLICAR: semana deload con peso -10 %",
         peso_deload == f"{_discos_2_5(kg_base * 0.90):g} kg")

# 7b) GENERAR y pesos desde 1RM guardados en la BD del paciente
rt._sem_nivel_var.set("Intermedio")   # base 75 %: 140 kg → 105 kg con 10-12 reps
nombre_pend = _ejercicios_ranura(1)[1]["nombre"]
database.insert_uno_rm({
    "paciente_id": id_pac, "fecha": "2026-11-19",
    "ejercicio": nombre_pend, "metodo": "1RM directo (NSCA)",
    "peso": 140.0, "rpe": None, "repeticiones": 1, "resultado": 140.0,
})
# el peso manual de la semana manda sobre el 1RM al generar
_ficha_ranura(1)["peso"] = "50 kg"
rt.tree_cic_base.selection_set("__actual__")
rt._cic_elegir_base()
rt.cic_modo_var.set("Por carga")
rt._cic_generar()
raiz.update()
bloque_rm = rt._cic_datos["bloques"][0]
# el chequeo mira el PRIMER día: la plantilla repite la sesión Tren
# superior en Lunes y Jueves, y el dict completo mezclaría ambas
pesos_base = {f["nombre"]: f["peso_base"]
              for f in bloque_rm["dias"][next(iter(bloque_rm["dias"]))]}
kg_pend_base, _pct_pend = calculadora_1rm.carga_desde_1rm(
    140.0, bloque_rm["reps"])
chequear("GENERAR con 1RM: el peso manual de la semana manda",
         pesos_base.get(nombre_1rm) == "50 kg")
chequear("GENERAR con 1RM: peso base desde el registro BD "
         "(140 kg al 75 % para 10-12 reps → 105 kg)",
         pesos_base.get(nombre_pend)
         == f"{_discos_2_5(kg_pend_base):g} kg"
         and pesos_base.get(nombre_pend) == "105 kg")
chequear("GENERAR con 1RM: sin registro el peso base queda vacío (como antes)",
         all(v == "" for n, v in pesos_base.items()
             if n not in (nombre_1rm, nombre_pend)))
chequear("GENERAR con 1RM: el letrero cuenta los pesos tomados del 1RM",
         "1RM registrado en 1 ejercicio(s)" in rt.lbl_cic_info.cget("text"))

# 7c) El llenado de la semana usa también los 1RM de la BD del paciente
rt._sem_pesos_desde_1rm(False)
raiz.update()
chequear("pesos desde 1RM: registro de la BD aplicado a la semana "
         "(140 kg → 105 kg en Semana 1)",
         _ejercicios_ranura(1)[1]["peso"] == "105 kg")
chequear("pesos desde 1RM: los sin registro siguen intactos",
         not _ejercicios_ranura(1)[2]["peso"]
         if len(_ejercicios_ranura(1)) > 2 else True)
avisos = []
_showinfo_original = rutinas_tab.messagebox.showinfo
rutinas_tab.messagebox.showinfo = lambda *a, **k: avisos.append(a)
try:
    rt.rm_sesion = None
    rt.paciente_id = None
    rt._sem_pesos_desde_1rm(False)
finally:
    rutinas_tab.messagebox.showinfo = _showinfo_original
    rt.paciente_id = id_pac
chequear("pesos desde 1RM: sin ningún 1RM avisa y no llena nada",
         len(avisos) == 1)

# 7d) APLICAR MESOCICLO: las semanas EDITADAS de las ranuras Semana 1-4
# al paciente (la Semana 1 activa y las 4 al historial, respetando
# las ediciones hechas sobre lo cargado por Ciclos)
chequear("mesociclo: botón APLICAR MESOCICLO en la fila de Semanas",
         hasattr(rt, "btn_sem_mesociclo")
         and str(rt.btn_sem_mesociclo.cget("text")) == "✔ APLICAR MESOCICLO")
# edición manual sobre la Semana 2 cargada por el ciclo (peso y series)
_f2 = _ficha_ranura(2)
_f2["peso"] = "90 kg"
_f2["series"] = "4"
rt._sem_aplicar_mesociclo()
raiz.update()
historial = database.get_rutinas_historial(id_pac)
nombres_hist = [h["nombre_semana"] for h in historial]
chequear("mesociclo: 4 semanas en el historial con el nombre de la rutina",
         all(f"Verificación Semanal · Semana {n}" in nombres_hist
             for n in (1, 2, 3, 4)))
id_sem2 = next(h["id_historial"] for h in historial
               if h["nombre_semana"] == "Verificación Semanal · Semana 2")
detalle_sem2 = database.get_rutina_historial(id_sem2)["dias"]
ej_sem2 = next(d["ejercicios"] for d in detalle_sem2 if d["ejercicios"])
chequear("mesociclo: la Semana 2 guarda las EDICIONES (peso 90 kg, 4 series)",
         ej_sem2[0]["peso"] == "90 kg" and ej_sem2[0]["series"] == "4")
rutina_activa = database.get_rutinas_paciente(id_pac)
lunes = [r for r in rutina_activa if r["dia"] == "Lunes"]
chequear("mesociclo: la Semana 1 quedó como rutina activa del paciente",
         bool(lunes) and "Semana 1" in (lunes[0].get("notas") or ""))
chequear("mesociclo: la activa conserva los pesos desde 1RM de la Semana 1",
         lunes and lunes[0]["peso"] == _ficha_ranura(1)["peso"])
chequear("mesociclo: el editor queda en la Semana 1",
         rt._sem_n == 1
         and "Mesociclo aplicado" in rt.lbl_estado.cget("text"))
# guardias: sin paciente o sin ranuras, avisa sin romper nada
rt.paciente_id = None
rt._sem_aplicar_mesociclo()
chequear("mesociclo: sin paciente avisa y no aplica",
         "Selecciona un paciente" in rt.lbl_estado.cget("text"))
rt.paciente_id = id_pac
_semanas_originales = rt._sem_semanas
rt._sem_semanas = {}
rt._sem_aplicar_mesociclo()
chequear("mesociclo: sin semanas diseñadas avisa",
         "están vacías" in rt.lbl_estado.cget("text"))
rt._sem_semanas = _semanas_originales

# 7e) Rutinas por nivel: 12 plantillas del estudio etiquetadas (4
# principiante, 5 intermedio, 3 avanzado) y, al elegir la avanzada
# (Helms 2018), la app arma el mesociclo desde los 1RM del paciente
# (Semana 4 = deloading)
niveles_plantillas = [p.get("nivel") for p in PLANTILLAS_SEMANA]
chequear("rutinas por nivel: 12 plantillas etiquetadas (4 principiante / 5 intermedio / 3 avanzado)",
         len(niveles_plantillas) == 12
         and (niveles_plantillas.count("Principiante"),
              niveles_plantillas.count("Intermedio"),
              niveles_plantillas.count("Avanzado")) == (4, 5, 3))
helms = next(p for p in PLANTILLAS_SEMANA if "Helms" in p["nombre"])
chequear("rutinas por nivel: prescripciones por sesión (8/6/4 reps en Helms)",
         helms["prescripciones"]["Completo pesado (8 reps)"]["repeticiones"]
         == "8"
         and helms["prescripciones"]["Completo medio (6 reps)"]
         ["repeticiones"] == "6"
         and helms["prescripciones"]["Completo ligero (4 reps)"]
         ["repeticiones"] == "4")
rt._sem_nivel_var.set("Avanzado")
rt._sem_llenar_rutinas_nivel()
chequear("rutinas por nivel: el submenú avanzado lista 3 rutinas",
         rt.menu_rutinas_nivel.index("end") == 2)

# 7e-bis) Filtro del selector por nivel: lista desplegable «Filtrar
# nivel» (pedido del autor: «permite la eleccion de principiante
# intermedio y avanzado y pon lo en una lista desplegable»); con un
# nivel la tabla queda solo con las plantillas del estudio de ese nivel
# y «Todas» no filtra (las guardadas propias siguen visibles siempre)
rt._sem_refrescar_selector()
raiz.update()
_filas_sel = [rt.tree_sem_selector.item(i, "values")
              for i in rt.tree_sem_selector.get_children()]
chequear("selector por nivel: lista desplegable «Filtrar nivel» con 4 "
         "opciones (Todas por defecto) y sin filtrar muestra las 12 + "
         "la guardada",
         hasattr(rt, "combo_sem_filtro_nivel")
         and list(rt.combo_sem_filtro_nivel.cget("values"))
         == ["Todas", "Principiante", "Intermedio", "Avanzado"]
         and rt.combo_sem_filtro_nivel.get() == "Todas"
         and len(_filas_sel) == 13)
rt.combo_sem_filtro_nivel.set("Avanzado")
rt._sem_refrescar_selector()
raiz.update()
_filas_sel = [rt.tree_sem_selector.item(i, "values")
              for i in rt.tree_sem_selector.get_children()]
_estudio_sel = [v for v in _filas_sel if str(v[1]) == "Estudio"]
chequear("selector por nivel: eligiendo Avanzado deja SOLO las 3 "
         "avanzadas (la guardada propia sigue en la lista)",
         len(_estudio_sel) == 3
         and all(str(v[0]).startswith("[Avanzado]")
                 for v in _estudio_sel)
         and sum(1 for v in _filas_sel if str(v[1]) == "Guardada") == 1)
rt.combo_sem_filtro_nivel.set("Intermedio")
rt._sem_refrescar_selector()
raiz.update()
_filas_sel = [rt.tree_sem_selector.item(i, "values")
              for i in rt.tree_sem_selector.get_children()]
_estudio_sel = [v for v in _filas_sel if str(v[1]) == "Estudio"]
chequear("selector por nivel: elegir Intermedio re-filtra en vivo "
         "(5 plantillas intermedias)",
         len(_estudio_sel) == 5
         and all(str(v[0]).startswith("[Intermedio]")
                 for v in _estudio_sel))
# se devuelve todo como estaba para el resto de la prueba
rt.combo_sem_filtro_nivel.set("Todas")
rt._sem_refrescar_selector()
raiz.update()

# 7e-ter) «Añadir del catálogo» con lista de GRUPO muscular (pedido del
# autor: «una lista desplegable con los diferentes tipos de grupos
# musculares ... y cuando seleccione uno de ellos me aparezcan los
# ejercicios»): el grupo elegido filtra la lista de ejercicio («Todos»,
# por defecto, deja el catálogo completo) y ＋ AÑADIR toma el ejercicio
# de la lista filtrada
_an, _gr = rt.combo_sem_anadir, rt.combo_sem_anadir_grupo
_por_grupo = {}
for _f in rt._sem_catalogo:
    _por_grupo[_f["grupo"]] = _por_grupo.get(_f["grupo"], 0) + 1


def _esperado_an(grupo):
    """Etiquetas del catálogo de un grupo, en su orden."""
    return [e for e, d in rt._sem_opciones.items() if d["grupo"] == grupo]


def _elegir_grupo(nombre):
    """Elige en el desplegable de grupo como lo haría el autor (el
    evento del desplegable es el que re-filtra)."""
    _gr.set(nombre)
    _gr.event_generate("<<ComboboxSelected>>")
    raiz.update()
    return [str(v) for v in _an.cget("values")]


chequear("añadir del catálogo: lista de GRUPO muscular («Todos» por "
         "defecto y los grupos del catálogo en el orden en que la app "
         "los clasifica) y con «Todos» la lista de ejercicio trae el "
         "catálogo completo",
         hasattr(rt, "combo_sem_anadir_grupo")
         and list(_gr.cget("values"))
         == ["Todos", "Hombros", "Brazos", "Pectorales", "Espalda",
             "Piernas", "Glúteos", "Abdominales"]
         and _gr.get() == "Todos"
         and str(_gr.cget("state")) == "readonly"
         and list(_an.cget("values")) == list(rt._sem_opciones)
         and len(_an.cget("values")) > max(_por_grupo.values()))
# hay un ejercicio elegido de antes: al cambiar de grupo se limpia para
# no añadir uno de otro grupo
_an.set(list(_an.cget("values"))[0])
_hombros = _elegir_grupo("Hombros")
chequear("añadir del catálogo: al elegir Hombros la lista de ejercicio "
         "queda SOLO con los hombros (en el orden del catálogo) y se "
         "limpia el ejercicio elegido",
         _hombros == _esperado_an("hombros")
         and 0 < len(_hombros) < len(rt._sem_opciones)
         and all(" — hombros #" in v for v in _hombros)
         and _an.get() == "")
_piernas = _elegir_grupo("Piernas")
_gluteos = _elegir_grupo("Glúteos")
_brazos = _elegir_grupo("Brazos")
chequear("añadir del catálogo: elegir otro grupo re-filtra en vivo "
         "(Piernas, «Glúteos» con su tilde y Brazos) y la lista abierta "
         "mide lo del grupo más grande para verse entera",
         _piernas == _esperado_an("piernas")
         and _gluteos == _esperado_an("gluteos")
         and _brazos == _esperado_an("brazos")
         and int(_an.cget("height")) == max(_por_grupo.values()))
# con un grupo elegido, añadir toma el ejercicio de la lista filtrada
_elegir_grupo("Hombros")
_info_an = rt._sem_datos[rt._sem_dia]
_previos_an = list(_info_an["ejercicios"])
_sesion_an = _info_an["sesion"]
_destino_an = rt._sem_opciones[_hombros[3]]
_an.set(_hombros[3])
rt._sem_agregar_ejercicio()
raiz.update()
_ultimo_an = _info_an["ejercicios"][-1] if _info_an["ejercicios"] else {}
chequear("añadir del catálogo: con un grupo elegido, ＋ AÑADIR AL DÍA "
         "añade a la tabla del día el ejercicio de la lista filtrada",
         len(_info_an["ejercicios"]) == len(_previos_an) + 1
         and _ultimo_an.get("grupo") == _destino_an["grupo"] == "hombros"
         and str(_ultimo_an.get("num")) == str(_destino_an["num"])
         and len(rt.tree_sem_ej.get_children()) == len(_previos_an) + 1)
# se devuelve el día y el grupo como estaban para el resto de la prueba
_info_an["ejercicios"][:] = _previos_an
_info_an["sesion"] = _sesion_an
rt._sem_pintar_semana()
rt._sem_pintar_ejercicios()
_an.set("")
chequear("añadir del catálogo: al volver a «Todos» la lista recupera el "
         "catálogo completo",
         _elegir_grupo("Todos") == list(rt._sem_opciones))
# si Tk cambiara por dentro y la lista no se pudiera ensanchar, la lista
# sale normal sin error
class _TclRoto:
    def call(self, *_a):
        raise tk.TclError("sin acceso a la lista")


_tk_an = _an.tk
_an.tk = _TclRoto()
try:
    rt._sem_ensanchar_lista()
    _sin_error_an = True
except Exception:
    _sin_error_an = False
finally:
    _an.tk = _tk_an
chequear("añadir del catálogo: si la lista no se puede ensanchar (Tk "
         "cambiado por dentro) no lanza error y queda la lista normal",
         _sin_error_an)
rt._sem_deload_var.set(True)   # estas expectativas traen la Semana 4
rt._sem_cargar_plantilla_mesociclo(PLANTILLAS_SEMANA.index(helms))
raiz.update()


def _ficha_semana(n, dia_txt):
    """Ficha de la sesión pesada (Lunes) de la ranura n."""
    return next(e for d in rt._sem_semanas[n].values()
                for e in d.get("ejercicios") or []
                if dia_txt in rutinas_tab._normalizar(e.get("nombre")))


chequear("rutina avanzada: mesociclo armado en las 4 ranuras con su etiqueta",
         rt._sem_n == 1
         and "Helms" in rt.entrada_sem_nombre.get()
         and all(any(f"Semana {n}" in (d["sesion"] or "")
                     for d in rt._sem_semanas[n].values()
                     if d.get("sesion"))
                 for n in (1, 2, 3, 4))
         and any("Deload" in (d["sesion"] or "")
                 for d in rt._sem_semanas[4].values() if d.get("sesion")))
banca_s1 = _ficha_semana(1, "bench")
chequear("rutina avanzada: banca pesada 8 reps al 80 % del 1RM de la BD "
         "(140 kg → 112.5 kg)",
         banca_s1["repeticiones"] == "8"
         and banca_s1["peso"] == "112.5 kg")
banca_s3 = _ficha_semana(3, "bench")
banca_s4 = _ficha_semana(4, "bench")
chequear("rutina avanzada: rampa semanal en la banca (S3 +5 % compuesto)",
         banca_s3["peso"] == f"{_discos_2_5(112 * 1.05 ** 2):g} kg")
chequear("rutina avanzada: deloading en la Semana 4 (mitad de series, "
         "-10 % de carga)",
         banca_s4["series"] == "1"
         and banca_s4["peso"] == f"{_discos_2_5(112 * 0.90):g} kg")
chequear("rutina avanzada: la barra de estado reporta el armado",
         "Mesociclo armado" in rt.lbl_estado.cget("text")
         and "nivel Avanzado" in rt.lbl_estado.cget("text"))
# armar de nuevo desde la semana cargada (ítem del menú) es estable
rt._sem_armar_mesociclo_1rm()
raiz.update()
chequear("armar mesociclo: re-ejecutar sobre la semana cargada conserva el mesociclo",
         _ficha_semana(1, "bench")["peso"] == "112.5 kg"
         and any("Deload" in (d["sesion"] or "")
                 for d in rt._sem_semanas[4].values() if d.get("sesion")))
# cambiar de nivel = recargar la rutina del nivel: la plantilla trae
# fichas sin peso y el armado recalcula desde los 1RM con el % del nivel
rt._sem_nivel_var.set("Principiante")
rt._sem_cargar_plantilla_mesociclo(0)
raiz.update()
chequear("armar mesociclo: nivel principiante carga la plantilla del nivel al 65 %",
         "Principiante" in rt.lbl_estado.cget("text")
         and _ficha_semana(1, "bench")["peso"] == "90 kg")

# 7f) Eliminar rutinas guardadas con botón: del historial del paciente
# (con confirmación) y de la biblioteca (el selector también confirma)
chequear("eliminar: botón ELIMINAR DEL HISTORIAL bajo la tabla",
         hasattr(rt, "btn_sem_eliminar_historial")
         and str(rt.btn_sem_eliminar_historial.cget("text"))
         == "🗑 ELIMINAR DEL HISTORIAL")
rt._sem_eliminar_historial()
chequear("eliminar historial: sin selección avisa y no borra",
         "Elige en el historial" in rt.lbl_estado.cget("text"))
historial = database.get_rutinas_historial(id_pac)
id_sem2 = next(h["id_historial"] for h in historial
               if h["nombre_semana"] == "Verificación Semanal · Semana 2")
rt.tree_sem_historial.selection_set(str(id_sem2))
_askyesno_original = rutinas_tab.messagebox.askyesno
try:
    rutinas_tab.messagebox.askyesno = lambda *a, **k: False
    rt._sem_eliminar_historial()
    chequear("eliminar historial: cancelar la confirmación conserva la rutina",
             len(database.get_rutinas_historial(id_pac)) == len(historial)
             and any(h["nombre_semana"] == "Verificación Semanal · Semana 2"
                     for h in database.get_rutinas_historial(id_pac)))
    rutinas_tab.messagebox.askyesno = lambda *a, **k: True
    rt._sem_eliminar_historial()
    raiz.update()
    historial_final = database.get_rutinas_historial(id_pac)
    chequear("eliminar historial: confirmada se borra de la BD (la activa intacta)",
             len(historial_final) == len(historial) - 1
             and not any(h["nombre_semana"] == "Verificación Semanal · Semana 2"
                         for h in historial_final)
             and len(database.get_rutinas_paciente(id_pac)) > 0
             and "Eliminada del historial" in rt.lbl_estado.cget("text"))
    # la semanal guardada del selector también confirma antes de borrar
    iid_g = next(iid for iid, v in rt._sem_selector_map.items()
                 if v[0] == "guardada")
    rt.tree_sem_selector.selection_set(iid_g)
    rt._sem_eliminar_guardada()
    chequear("eliminar guardada: con confirmación se borra de la biblioteca",
             len(database.get_rutinas_guardadas(semanal=1)) == 0
             and "guardada eliminada" in rt.lbl_estado.cget("text"))
finally:
    rutinas_tab.messagebox.askyesno = _askyesno_original

# 7g) Botón 🏋 ARMAR DESDE 1RM (restaurado, nuevo comportamiento):
# SUSTITUYE los pesos de la semana diseñada desde los 1RM del paciente
# SIN añadir nada (mismos ejercicios, series y sesiones) y GENERA las
# otras semanas con su peso (rampa del nivel y deloading en la 4.ª),
# con ventana de reporte del cálculo por semana
chequear("aplicar 1RM: botón ARMAR DESDE 1RM junto a APLICAR MESOCICLO",
         hasattr(rt, "btn_sem_armar_rm")
         and str(rt.btn_sem_armar_rm.cget("text")) == "🏋 ARMAR DESDE 1RM")
rt._sem_nivel_var.set("Principiante")
rt._sem_deload_var.set(True)   # expectativas con la Semana 4 de deloading
_ficha_semana(1, "bench")["peso"] = "99 kg"   # peso manual de prueba
_series_antes = _ficha_semana(1, "bench")["series"]
_sesion_antes = next(d["sesion"] for d in rt._sem_semanas[1].values()
                     if d.get("sesion"))
rt._sem_armar_desde_1rm()
raiz.update()
_pct_pr, _mults_pr = rutinas_tab._sem_rampa_nivel("Principiante")
_pct_banca = rutinas_tab._sem_pct_reps(
    _ficha_semana(1, "bench")["repeticiones"], "Principiante")
_exp_banca = [
    f"{rutinas_tab._discos_2_5(140.0 * _pct_banca / 100.0 * m):g} kg"
    for m in _mults_pr]
chequear("aplicar 1RM: sustituye el peso de la semana diseñada "
         "(el 1RM 140 kg manda sobre el manual 99 kg → 90 kg)",
         _ficha_semana(1, "bench")["peso"] == "90 kg"
         and _pct_pr == 65.0)
chequear("aplicar 1RM: genera las otras semanas con su peso "
         "(S2-S3 con la rampa del nivel, S4 deloading -10 %)",
         _ficha_semana(2, "bench")["peso"] == _exp_banca[1]
         and _ficha_semana(3, "bench")["peso"] == _exp_banca[2]
         and _ficha_semana(4, "bench")["peso"] == _exp_banca[3])
chequear("aplicar 1RM: sin añadir nada — series iguales en S1-S3 y la "
         "4.ª deloading a la mitad",
         all(_ficha_semana(n, "bench")["series"] == _series_antes
             for n in (1, 2, 3))
         and _ficha_semana(4, "bench")["series"] == str(max(1, round(
             int(_series_antes) * CIC_DELOAD_SERIES))))
_base_sesion = re.sub(r"\s*·\s*Semana\s*\d+\s*$", "",
                      _sesion_antes).rstrip(" ·")
chequear("aplicar 1RM: cada semana con UN solo nombre, el de su "
         "semana (sustituye los «· Semana N» acumulados)",
         all(next(d["sesion"] for d in rt._sem_semanas[n].values()
                  if d.get("sesion")) == f"{_base_sesion} · Semana {n}"
             for n in (1, 2, 3, 4)))
_tops = [w for w in rt.marco.winfo_children()
         if isinstance(w, tk.Toplevel)
         and str(w.title()).startswith("Pesos por semana")]
chequear("aplicar 1RM: ventana de reporte con el cálculo por semana",
         bool(_tops))
for _w in _tops:
    _w.destroy()

# 7h) Cuestionario de progresión del botón ARMAR DESDE 1RM: peso,
# series, ambas o doble — con la regla del nivel (65 % y 2-3 RIR el
# principiante; % mayor y menos RIR el avanzado)
_tk_wait_preg = tk.Toplevel.wait_window


def _wait_preguntas(self, *a, **k):
    """Responde el cuestionario dentro del test: marca «ambas» y ARMAR."""
    tops_p = []

    def _tops_de(w):
        for h in w.winfo_children():
            if isinstance(h, tk.Toplevel):
                tops_p.append(h)
            _tops_de(h)

    _tops_de(raiz)
    tops_p = [w for w in tops_p
              if "cómo progresar" in str(w.title())]
    if not tops_p:
        return
    radios = []

    def _rbs(w):
        for h in w.winfo_children():
            if isinstance(h, tk.Radiobutton):
                radios.append(h)
            _rbs(h)

    _rbs(tops_p[0])
    _modos["radios"] = len(radios)
    for r in radios:
        if str(r.cget("value")) == "ambas":
            r.invoke()
            break

    def _armar(w):
        for h in w.winfo_children():
            if isinstance(h, tk.Button) and "ARMAR" in str(h.cget("text")):
                h.invoke()
                return True
            if _armar(h):
                return True
        return False

    _armar(tops_p[0])


_modos = {}
tk.Toplevel.wait_window = _wait_preguntas
_modo = rt._sem_preguntas_armar()
raiz.update()
tk.Toplevel.wait_window = _tk_wait_preg
chequear("armar 1RM: cuestionario de progresión (5 opciones) devuelve "
         "el modo elegido (ambas)",
         _modo == "ambas" and _modos.get("radios") == 5)
# modo series: peso constante y +1 serie por semana (S4 deloading)
rt._sem_armar_desde_1rm("series")
raiz.update()
_b1s = _ficha_semana(1, "bench")
_series_ok = (
    int(_ficha_semana(2, "bench")["series"]) == int(_b1s["series"]) + 1
    and int(_ficha_semana(3, "bench")["series"]) == int(_b1s["series"]) + 2
    and int(_ficha_semana(4, "bench")["series"])
    == max(1, round(int(_b1s["series"])
                    * rutinas_tab.CIC_DELOAD_SERIES)))
chequear("armar 1RM modo series: S2 +1 serie, S3 +2, S4 a la mitad y "
         "peso constante en el % de la Semana 1",
         _series_ok
         and _ficha_semana(2, "bench")["peso"] == _b1s["peso"]
         and _ficha_semana(4, "bench")["peso"] != _b1s["peso"])
# modo doble: S1-S2 mismo peso con +2 reps y la 3.ª sube un paso
rt._sem_armar_desde_1rm("doble")
raiz.update()
_b1d = _ficha_semana(1, "bench")
_b2d = _ficha_semana(2, "bench")
_b3d = _ficha_semana(3, "bench")
_paso_d, _mults_d = rutinas_tab._sem_rampa_nivel("Principiante")
_reps_d2 = (re.fullmatch(r"\d+", str(_b1d["repeticiones"]).strip()) is None
            or _b2d["repeticiones"] == str(int(_b1d["repeticiones"]) + 2))
chequear("armar 1RM modo doble: S2 mismo peso con +2 reps y S3 sube un "
         "paso de peso",
         _b2d["peso"] == _b1d["peso"]
         and _reps_d2
         and _b3d["peso"] == f"{rutinas_tab._discos_2_5(
             140.0 * _pct_banca / 100.0 * _mults_d[1]):g} kg")
# el reporte del modo series trae la columna de series por semana
_tops = [w for w in rt.marco.winfo_children()
         if isinstance(w, tk.Toplevel)
         and str(w.title()).startswith("Pesos por semana")]
chequear("armar 1RM: reporte con la progresión y el RIR del nivel",
         bool(_tops))
for _w in _tops:
    _w.destroy()

for n in (2, 3, 4):
    rt._sem_semanas.pop(n, None)
rt._sem_pesos_desde_1rm(True)
raiz.update()
chequear("aplicar 1RM: 'Mesociclo' con ranuras 2-4 vacías las arma desde 1RM",
         all(rt._sem_semanas.get(n) and any(
             d.get("ejercicios")
             for d in rt._sem_semanas[n].values()) for n in (1, 2, 3, 4))
         and _ficha_semana(1, "bench")["peso"] == "90 kg"
         and "Mesociclo armado" in rt.lbl_estado.cget("text"))

# 7i) Progresión de cada semana por OBJETIVO (ACSM 2009, Position Stand
# «Progression Models in Resistance Training for Healthy Adults»; pedido
# del autor: «opciones de progresión para cada semana según si son para
# fuerza, hipertrofia o resistencia»): selector y botón en el panel,
# rampa y % por objetivo, tabla Semana 1-4, ventana, armado desde 1RM,
# descanso del objetivo y cuestionario ARMAR
_niveles = tuple(SEM_NIVELES_ACSM)


def _treeviews_de(widget):
    salida = []
    for hijo in widget.winfo_children():
        if isinstance(hijo, ttk.Treeview):
            salida.append(hijo)
        salida.extend(_treeviews_de(hijo))
    return salida


def _textos_de(widget):
    """Textos de etiquetas y radios del widget y sus hijos."""
    salida = []
    for hijo in widget.winfo_children():
        if isinstance(hijo, (tk.Label, tk.Radiobutton)):
            salida.append(str(hijo.cget("text")))
        salida.extend(_textos_de(hijo))
    return salida


def _cerrar_ventanas(prefijo):
    for w in list(rt.marco.winfo_children()):
        if (isinstance(w, tk.Toplevel)
                and str(w.title()).startswith(prefijo)):
            w.destroy()


chequear("objetivo: 3 objetivos (Fuerza · Hipertrofia · Resistencia) con "
         "su prescripción por nivel",
         SEM_OBJETIVOS == ("Fuerza", "Hipertrofia", "Resistencia")
         and tuple(SEM_OBJETIVOS_ACSM) == SEM_OBJETIVOS
         and all(set(SEM_OBJETIVOS_ACSM[o][c]) == set(_niveles)
                 and all(SEM_OBJETIVOS_ACSM[o][c][n]
                         for n in _niveles)
                 for o in SEM_OBJETIVOS
                 for c in ("pct", "paso", "carga", "base", "reps",
                           "series", "descanso", "velocidad", "frecuencia"))
         and all(SEM_OBJETIVOS_ACSM[o]["regla"]
                 and SEM_OBJETIVOS_ACSM[o]["modelos"]
                 and SEM_OBJETIVOS_ACSM[o]["resumen"]
                 for o in SEM_OBJETIVOS))
chequear("objetivo: Hipertrofia conserva la rampa de siempre en los 3 "
         "niveles (y sin objetivo, la misma)",
         all(_sem_rampa_nivel(n, "Hipertrofia") == _sem_rampa_nivel(n)
             == (SEM_NIVELES_ACSM[n]["pct"],
                 (1.0, SEM_NIVELES_ACSM[n]["paso"],
                  SEM_NIVELES_ACSM[n]["paso"] ** 2, CIC_DELOAD_PESO))
             for n in _niveles))
chequear("objetivo: Fuerza 65/70/85 % con paso 2,5/5/5 %; Resistencia "
         "50/60/60 % con la carga fija",
         [_sem_rampa_nivel(n, "Fuerza") for n in _niveles]
         == [(65, (1.0, 1.025, 1.025 ** 2, CIC_DELOAD_PESO)),
             (70, (1.0, 1.05, 1.05 ** 2, CIC_DELOAD_PESO)),
             (85, (1.0, 1.05, 1.05 ** 2, CIC_DELOAD_PESO))]
         and [_sem_rampa_nivel(n, "Resistencia") for n in _niveles]
         == [(50, (1.0, 1.0, 1.0, CIC_DELOAD_PESO)),
             (60, (1.0, 1.0, 1.0, CIC_DELOAD_PESO)),
             (60, (1.0, 1.0, 1.0, CIC_DELOAD_PESO))])
chequear("objetivo: % por reps — Fuerza 70 % (intermedio), 80 % si el "
         "ejercicio es de 6 reps o menos, 65 % en principiantes",
         _sem_pct_reps("8-12", "Intermedio", "Fuerza") == 70
         and _sem_pct_reps("4-6", "Intermedio", "Fuerza") == 80
         and _sem_pct_reps("4-6", "Principiante", "Fuerza") == 65
         and _sem_pct_reps("4-6", "Avanzado", "Fuerza") == 85
         and _sem_pct_reps("8", "Avanzado", "Fuerza") == 80)
chequear("objetivo: % por reps — Resistencia 60/50 % limitado por el "
         "cuadro; Hipertrofia igual que antes",
         _sem_pct_reps("15-20", "Intermedio", "Resistencia") == 60
         and _sem_pct_reps("10-15", "Principiante", "Resistencia") == 50
         and _sem_pct_reps("10-12", "Intermedio", "Hipertrofia") == 75
         and _sem_pct_reps("10-12") == 65
         and _sem_pct_reps("al fallo", "Intermedio", "Fuerza") is None)
_m = (1.0, 1.05, 1.1025, CIC_DELOAD_PESO)
chequear("objetivo: multiplicador por semana y modo (doble: mismo peso en "
         "S2 y un paso en S3; series/reps: carga fija; deload en la 4.ª)",
         [_sem_mult_peso("peso", _m, n) for n in (1, 2, 3, 4)] == list(_m)
         and [_sem_mult_peso("doble", _m, n) for n in (1, 2, 3)]
         == [1.0, 1.0, 1.05]
         and all(_sem_mult_peso("series", _m, n) == 1.0
                 and _sem_mult_peso("reps", _m, n) == 1.0 for n in (1, 2, 3))
         and all(_sem_mult_peso(k, _m, 4) == CIC_DELOAD_PESO
                 for k in ("peso", "series", "ambas", "doble", "reps")))
chequear("deload opcional: sin deload la Semana 4 sale NORMAL (continúa "
         "la rampa) y con deload es la fila de descarga",
         [f["n"] for f in _sem_filas_progresion("Fuerza", "Intermedio",
                                                "peso", deload=False)]
         == [1, 2, 3, 4]
         and _sem_filas_progresion("Fuerza", "Intermedio", "peso",
                                   deload=False)[3]["carga"]
         .endswith("(+15,8 %)")
         and "deload" not in _sem_filas_progresion(
             "Fuerza", "Intermedio", "peso",
             deload=False)[3]["semana"]
         and "deload" in _sem_filas_progresion(
             "Fuerza", "Intermedio", "peso")[3]["semana"]
         and _sem_filas_progresion("Fuerza", "Intermedio", "peso")[3]
         ["carga"].endswith("−10 %"))

# estado previo: el bloque trabaja con una plantilla limpia y lo devuelve
_estado_7i = {k: getattr(rt, k, None) for k in (
    "_sem_semanas", "_sem_datos", "_sem_n", "_sem_nombre", "_sem_origen",
    "_sem_guardada_id", "rm_sesion", "paciente_id", "dia_actual",
    "_sem_dia", "rutina")}
_nivel_7i = rt._sem_nivel_var.get()
_obj_7i = rt._sem_objetivo_var.get()
_nombre_7i = rt.entrada_sem_nombre.get()
_sub_7i = rt.notebook_rut.select()
rt._sem_deload_var.set(False)   # estado por defecto para el panel
_errores_7i = []
_reportar_7i = raiz.report_callback_exception
try:
    raiz.report_callback_exception = lambda *a: _errores_7i.append(a)
    chequear("objetivo: selector en el panel (3 opciones, Hipertrofia por "
             "defecto), botón 📈 PROGRESIÓN y casilla «Deload S4» "
             "apagada por defecto",
             hasattr(rt, "combo_sem_objetivo")
             and tuple(rt.combo_sem_objetivo.cget("values")) == SEM_OBJETIVOS
             and str(rt.combo_sem_objetivo.cget("state")) == "readonly"
             and rt._sem_objetivo_var.get() == "Hipertrofia"
             and rt._sem_objetivo() == "Hipertrofia"
             and str(rt.btn_sem_progresion.cget("text"))
             == "📈 PROGRESIÓN"
             and hasattr(rt, "chk_sem_deload")
             and "Deload S4" in str(rt.chk_sem_deload.cget("text"))
             and rt._sem_deload_var.get() is False)
    rt._sem_objetivo_var.set("Resistencia")
    _txt_res = str(rt.lbl_sem_objetivo.cget("text"))
    rt._sem_objetivo_var.set("Fuerza")
    _txt_fue = str(rt.lbl_sem_objetivo.cget("text"))
    rt._sem_objetivo_var.set("Hipertrofia")
    chequear("objetivo: el resumen a la derecha del selector muestra la "
             "prescripción corta del ACSM y sigue al selector",
             _txt_res == "40-60 % · 10-25 reps · <1-2 min"
             and _txt_fue == "60-70 % · 8-12 reps · 2-3 min"
             and str(rt.lbl_sem_objetivo.cget("text"))
             == "70-85 % · 8-12 reps · 1-2 min")
    # la fila nueva cabe en la ventana de 960 px (la real de la app); en
    # la mínima de 880 el resumen se oculta en vez de cortarse
    rt.notebook_rut.select(1)
    nb.select(rt.marco)
    raiz.deiconify()
    raiz.geometry("960x800+0+0")
    raiz.update_idletasks()
    raiz.update()
    _fin = (rt.btn_sem_progresion.winfo_rootx()
            + rt.btn_sem_progresion.winfo_width())
    _tope = (rt.fila_sem_objetivo.winfo_rootx()
             + rt.fila_sem_objetivo.winfo_width())
    _fin_res = (rt.lbl_sem_objetivo.winfo_rootx()
                + rt.lbl_sem_objetivo.winfo_width())
    chequear("objetivo: la fila nueva cabe en la ventana de 960 px "
             "(selector, botón y resumen dentro del panel)",
             rt.btn_sem_progresion.winfo_ismapped()
             and rt.btn_sem_progresion.winfo_width() >= 100
             and _fin <= _tope
             and rt.lbl_sem_objetivo.winfo_ismapped()
             and _fin_res <= _tope)
    # la fila de «Añadir del catálogo» (grupo ▼ y ejercicio ▼) cabe igual
    # en 960 px, junto con quitar y reordenar en su fila de abajo
    _fila_an = rt.fila_sem_anadir
    _orden_an = rt.lbl_sem_dia.master
    _fin_an = max(w.winfo_rootx() + w.winfo_width()
                  for w in _fila_an.winfo_children())
    _tope_an = _fila_an.winfo_rootx() + _fila_an.winfo_width()
    _fin_ord = max(w.winfo_rootx() + w.winfo_width()
                   for w in _orden_an.winfo_children())
    _tope_ord = _orden_an.winfo_rootx() + _orden_an.winfo_width()
    chequear("añadir del catálogo: la fila cabe en la ventana de 960 px "
             "(etiqueta, grupo ▼, ejercicio ▼ y ＋ AÑADIR AL DÍA dentro "
             "del panel) y debajo ✕ QUITAR ↑ ↓ con el día",
             len(_fila_an.winfo_children()) == 4
             and len(_orden_an.winfo_children()) == 4
             and all(w.winfo_ismapped() for w in _fila_an.winfo_children())
             and all(w.winfo_ismapped() for w in _orden_an.winfo_children())
             and _fin_an <= _tope_an and _fin_ord <= _tope_ord)
    # la lista abierta se ensancha al nombre más largo y trae el grupo
    # entero, sin salirse de la pantalla (clic real en el desplegable)
    _elegir_grupo("Hombros")
    _an.event_generate("<Button-1>", x=8, y=8)
    raiz.update()
    _lista = raiz.tk.call("ttk::combobox::PopdownWindow", str(_an))
    _lb_an = _lista + ".f.l"
    _geo_an = str(raiz.tk.call("wm", "geometry", _lista))
    _m_an = re.fullmatch(r"(\d+)x(\d+)\+(\d+)\+(\d+)", _geo_an)
    _largo_an = max(raiz.tk.call(
        "font", "measure", raiz.tk.call(_lb_an, "cget", "-font"), v)
        for v in _hombros)
    _abierta_an = False
    if _m_an is not None:
        _w_an, _h_an, _x_an, _y_an = (int(v) for v in _m_an.groups())
        _abierta_an = (
            raiz.tk.call("wm", "state", _lista) == "normal"
            and int(raiz.tk.call(_lb_an, "size")) == len(_hombros)
            # sin barra: el grupo entero cabe de una vez
            and not raiz.tk.call("grid", "info", _lista + ".f.sb")
            and _w_an >= _largo_an
            and _w_an >= _an.winfo_width()
            and 0 <= _x_an
            and _x_an + _w_an <= _an.winfo_screenwidth()
            and 0 <= _y_an
            and _y_an + _h_an <= _an.winfo_screenheight())
    raiz.tk.call("ttk::combobox::Unpost", str(_an))
    raiz.update()
    chequear("añadir del catálogo: la lista abierta se ensancha al nombre "
             "más largo, muestra el grupo entero y cabe en la pantalla",
             _abierta_an)
    _elegir_grupo("Todos")
    raiz.geometry("880x800+0+0")
    raiz.update_idletasks()
    raiz.update()
    _oculta_880 = (rt.lbl_sem_objetivo.winfo_manager() == ""
                   and rt.btn_sem_progresion.winfo_ismapped())
    _fin_btn_880 = (rt.btn_sem_anadir.winfo_rootx()
                    + rt.btn_sem_anadir.winfo_width())
    _an_880 = (rt.lbl_sem_anadir.winfo_manager() == ""
               and rt.combo_sem_anadir_grupo.winfo_ismapped()
               and rt.combo_sem_anadir.winfo_ismapped()
               and rt.btn_sem_anadir.winfo_ismapped()
               and rt.combo_sem_anadir.winfo_width() >= 180
               and _fin_btn_880
               <= rt.fila_sem_anadir.winfo_rootx()
               + rt.fila_sem_anadir.winfo_width())
    raiz.geometry("1200x800+40+40")
    raiz.update_idletasks()
    raiz.update()
    chequear("añadir del catálogo: en la ventana mínima de 880 px la "
             "etiqueta se oculta (los dos desplegables y el botón quedan "
             "enteros) y vuelve al ensanchar",
             _an_880 and rt.lbl_sem_anadir.winfo_ismapped())
    chequear("objetivo: en la ventana mínima de 880 px el resumen se oculta "
             "(no se corta) y vuelve al ensanchar",
             _oculta_880 and rt.lbl_sem_objetivo.winfo_ismapped()
             and not _errores_7i)
    raiz.withdraw()
    raiz.update_idletasks()
    raiz.update()
    rt.notebook_rut.select(_sub_7i)

    # tabla Semana 1-4 por objetivo y modo
    _f = _sem_filas_progresion("Fuerza", "Intermedio", "peso")
    chequear("progresión semanal: 4 filas (Semana 1-4) — Fuerza sube la "
             "carga 70 → 73,5 → 77,2 % y mantiene las series (S1-S3; la "
             "4.ª a la mitad)",
             [f["n"] for f in _f] == [1, 2, 3, 4]
             and _f[0]["carga"].endswith("70 %")
             and "73,5 %" in _f[1]["carga"] and "77,2 %" in _f[2]["carga"]
             and all(f["series"] == "las de la rutina" for f in _f[:3])
             and "deload" in _f[3]["semana"] and "−10 %" in _f[3]["carga"]
             and _f[3]["series"] == "mitad de series")
    _r = _sem_filas_progresion("Resistencia", "Intermedio", "reps")
    chequear("progresión semanal: Resistencia con carga fija al 60 % y "
             "+2/+4 reps",
             all("60 % (fija)" in f["carga"] for f in _r[:3])
             and [_r[i]["reps"] for i in (1, 2)] == ["+2 reps", "+4 reps"]
             and _r[1]["series"] == "las de la rutina"
             and _r[3]["reps"] == "rango base"
             and _r[3]["series"] == "mitad de series")
    _h = _sem_filas_progresion("Hipertrofia", "Intermedio", "ambas")
    _d = _sem_filas_progresion("Fuerza", "Intermedio", "doble")
    _s = _sem_filas_progresion("Hipertrofia", "Intermedio", "series")
    chequear("progresión semanal: Hipertrofia sube carga y +1 serie; "
             "doble mantiene la carga en S2 (+2 reps), la sube en S3 y "
             "la 4.ª de todos los modos a la mitad",
             [_h[i]["series"] for i in (1, 2)] == ["+1 serie", "+2 series"]
             and _h[3]["series"] == "mitad de series"
             and _d[1]["carga"] == _d[0]["carga"]
             and _d[1]["reps"] == "+2 reps" and "73,5 %" in _d[2]["carga"]
             and _d[3]["series"] == "mitad de series"
             and _s[2]["carga"] == _s[0]["carga"])
    chequear("progresión semanal: descanso, velocidad y modo recomendado "
             "por objetivo (ACSM 2009)",
             _f[0]["descanso"].startswith("2-3 min")
             and _h[0]["descanso"] == "1-2 min"
             and _r[0]["descanso"].startswith("<1 min")
             and _f[0]["velocidad"].startswith("moderada")
             and _r[0]["velocidad"].startswith("lenta")
             and [SEM_OBJETIVOS_ACSM[o]["modo"] for o in SEM_OBJETIVOS]
             == ["peso", "peso", "reps"]
             and [SEM_OBJETIVOS_ACSM[o]["volumen"] for o in SEM_OBJETIVOS]
             == ["igual", "series", "reps"])
    chequear("progresión semanal: la base es la semana que se diseña "
             "(desde la Semana 2: +1/−1) y textos que caben en la celda",
             _sem_filas_progresion("Hipertrofia", "Intermedio", "series",
                                   n_actual=2)[0]["series"] == "-1 serie"
             and max(len(f[c]) for o in SEM_OBJETIVOS
                     for mm in ("peso", "series", "ambas", "doble", "reps")
                     for f in _sem_filas_progresion(o, "Intermedio", mm)
                     for c in ("descanso", "velocidad", "que")) <= 45)
    chequear("reps: rango o número desplazado (+delta, nunca menos de 1; "
             "texto raro se queda igual)",
             rt._sem_reps_mas("10-15", 4) == "14-19"
             and rt._sem_reps_mas("12", 2) == "14"
             and rt._sem_reps_mas("3", -4) == "1"
             and rt._sem_reps_mas("12-10-8", 2) == "12-10-8"
             and rt._sem_reps_mas("", 2) == "")

    # plantilla limpia (8-12 reps) sin paciente: solo un 1RM de sesión de
    # 100 kg en la banca para leer los números redondos
    rt.paciente_id = None
    rt.rm_sesion = None
    rt._sem_nivel_var.set("Intermedio")
    rt._sem_deload_var.set(True)   # expectativas con la Semana 4
    rt._sem_cargar_plantilla_mesociclo(0)
    raiz.update()
    _banca = _ficha_semana(1, "bench")["nombre"]
    rt.rm_sesion = {"ejercicio": _banca, "metodo": "Baechle (NSCA 2000)",
                    "peso": 60.0, "rpe": None, "repeticiones": 8,
                    "resultado": 100.0}
    _series_banca = _ficha_semana(1, "bench")["series"]

    # ventana de progresión semanal
    rt._sem_objetivo_var.set("Fuerza")
    rt._sem_abrir_progresion()
    raiz.update()
    _vent = rt._sem_ventana_progresion
    _tablas_p = _treeviews_de(_vent)
    _tabla_p = _tablas_p[0]
    chequear("ventana de progresión: se abre con la tabla de las 4 "
             "semanas del objetivo (deload sombreada) y la regla del ACSM",
             _vent.winfo_exists()
             and "Progresión semanal" in str(_vent.title())
             and len(_tablas_p) == 1
             and len(_tabla_p.get_children()) == 4
             and _tabla_p.item(_tabla_p.get_children()[0],
                               "values")[1].startswith("60-70 %")
             and _tabla_p.item(_tabla_p.get_children()[3], "tags")
             == ("deload",)
             and any("2-10 %" in t for t in _textos_de(_vent))
             and any("LINEAL" in t for t in _textos_de(_vent)))
    _anchos_p = [_tabla_p.column(c, "width") for c in _tabla_p["columns"]]
    chequear("ventana de progresión: el ancho de la tabla cabe en la "
             "pantalla de 1366 px",
             sum(_anchos_p) + 40 <= _vent.winfo_screenwidth()
             and _vent.winfo_width() <= _vent.winfo_screenwidth())
    rt._sem_objetivo_var.set("Resistencia")
    raiz.update()
    _vals_r = [_tabla_p.item(i, "values")
               for i in _tabla_p.get_children()]
    chequear("ventana de progresión: al cambiar el objetivo (radio en la "
             "ventana) se repinta — Resistencia: carga fija y +2/+4 reps",
             _vals_r[1][3] == "+2 reps" and _vals_r[2][3] == "+4 reps"
             and all("fija" in v[1] for v in _vals_r[:3])
             and any(t == "📈 PROGRESIÓN SEMANAL · RESISTENCIA"
                     for t in _textos_de(_vent))
             and rt.combo_sem_objetivo.get() == "Resistencia")
    rt._sem_objetivo_var.set("Fuerza")
    rt._sem_nivel_var.set("Avanzado")
    raiz.update()
    _vals_n = [_tabla_p.item(i, "values")
               for i in _tabla_p.get_children()]
    chequear("ventana de progresión: el nivel de la ventana (mismo nivel "
             "del menú 1RM) también repinta — Fuerza avanzado 80-100 %",
             _vals_n[0][1].startswith("80-100 %") and "85 %" in _vals_n[0][1]
             and rt._sem_nivel_var.get() == "Avanzado")
    _vent.destroy()
    rt._sem_objetivo_var.set("Hipertrofia")
    rt._sem_nivel_var.set("Intermedio")
    raiz.update()
    chequear("ventana de progresión: al cerrar se retiran sus trazas "
             "(cambiar objetivo/nivel después no da error)",
             not _errores_7i)
    # la app entera se apaga con la ventana abierta (Tcl ya sin trazas):
    # la retirada falla a propósito y no debe propagar el error
    _vars_tr = (rt._sem_objetivo_var, rt._sem_nivel_var)
    _antes_tr = [[t[1] for t in v.trace_info()] for v in _vars_tr]
    rt._sem_abrir_progresion()
    raiz.update()
    _vent = rt._sem_ventana_progresion
    _tr_orig = tk.StringVar.trace_remove

    def _falla(_self, *a, **k):
        raise tk.TclError("app cerrándose")

    tk.StringVar.trace_remove = _falla
    try:
        _vent.destroy()
    finally:
        tk.StringVar.trace_remove = _tr_orig
        # las trazas de la ventana quedaron registradas: se retiran a mano
        # (la del resumen del panel, que era de antes, se queda)
        for _var, _cb_antes in zip(_vars_tr, _antes_tr):
            for _modo, _cb in _var.trace_info():
                if _cb not in _cb_antes:
                    _var.trace_remove(_modo, _cb)
    raiz.update()
    chequear("ventana de progresión: cerrarla mientras la app se apaga "
             "(Tcl ya sin trazas) no da error",
             not _errores_7i and not _vent.winfo_exists())

    # armado desde 1RM por objetivo
    rt._sem_objetivo_var.set("Fuerza")
    rt._sem_nivel_var.set("Intermedio")
    rt._sem_armar_desde_1rm("peso")
    raiz.update()
    _pesos_f = [_ficha_semana(n, "bench")["peso"] for n in (1, 2, 3, 4)]
    chequear("armar 1RM · Fuerza (intermedio): la banca sube 70 → 72,5 → "
             "77,5 kg (regla 2-10 %) y deload 62,5 kg; series sin cambio "
             "en S1-S3 y la 4.ª deloading a la mitad",
             _pesos_f == ["70 kg", "72.5 kg", "77.5 kg", "62.5 kg"]
             and all(_ficha_semana(n, "bench")["series"] == _series_banca
                     for n in (1, 2, 3))
             and int(_ficha_semana(4, "bench")["series"]) == max(1, round(
                 int(_series_banca) * CIC_DELOAD_SERIES))
             and "objetivo Fuerza" in rt.lbl_estado.cget("text"))
    _cerrar_ventanas("Pesos por semana")
    rt._sem_objetivo_var.set("Resistencia")
    rt._sem_armar_desde_1rm("reps")
    raiz.update()
    _b = [_ficha_semana(n, "bench") for n in (1, 2, 3, 4)]
    chequear("armar 1RM · Resistencia (modo reps): carga fija al 60 %, "
             "+2/+4 reps y deload con el rango base",
             [f["peso"] for f in _b] == ["60 kg", "60 kg", "60 kg", "55 kg"]
             and [f["repeticiones"] for f in _b]
             == ["8-12", "10-14", "12-16", "8-12"]
             and [f["series"] for f in _b[:3]]
             == [_series_banca] * 3
             and int(_b[3]["series"]) == max(1, round(
                 int(_series_banca) * CIC_DELOAD_SERIES))
             and "objetivo Resistencia" in rt.lbl_estado.cget("text"))
    _reportes = [w for w in rt.marco.winfo_children()
                 if isinstance(w, tk.Toplevel)
                 and str(w.title()).startswith("Pesos por semana")]
    _cols_rep = (tuple(_treeviews_de(_reportes[0])[0]["columns"])
                 if _reportes else ())
    _titulo_rep = [t for t in _textos_de(_reportes[0])
                   if "PESOS POR SEMANA" in t] if _reportes else []
    _celdas_rep = ([_treeviews_de(_reportes[0])[0].item(
        i, "values") for i in _treeviews_de(_reportes[0])[0].get_children()]
        if _reportes else [])
    chequear("armar 1RM · modo reps: el reporte trae el objetivo en el "
             "título y la columna Reps S1-S4",
             bool(_reportes) and "reps_sem" in _cols_rep
             and any("RESISTENCIA" in t for t in _titulo_rep)
             and any("8-12 · 10-14 · 12-16 · 8-12" in str(c)
                     for c in _celdas_rep))
    _cerrar_ventanas("Pesos por semana")

    # armar mesociclo (menú 1RM): el volumen progresa según el objetivo
    _vol = {}
    for _o in SEM_OBJETIVOS:
        rt._sem_objetivo_var.set(_o)
        rt._sem_armar_mesociclo_1rm(prioridad_rm=True)
        raiz.update()
        _cerrar_ventanas("Pesos por semana")
        _vol[_o] = (int(_ficha_semana(3, "bench")["series"]),
                    [_ficha_semana(n, "bench")["repeticiones"]
                     for n in (1, 2, 3)],
                    [_ficha_semana(n, "bench")["peso"] for n in (1, 2, 3)])
    _mults_h = _sem_rampa_nivel("Intermedio", "Hipertrofia")[1]
    _esperado_h = [f"{_discos_2_5(100.0 * 75 / 100.0 * m):g} kg"
                   for m in _mults_h[:3]]
    rt._sem_objetivo_var.set("Hipertrofia")
    rt._sem_nivel_var.set("Intermedio")
    chequear("armar mesociclo: Fuerza mantiene las series; Hipertrofia "
             "+1 serie en la 3.ª (como siempre); Resistencia carga fija "
             "y +2/+4 reps",
             _vol["Fuerza"][0] == int(_series_banca)
             and _vol["Hipertrofia"][0] == int(_series_banca) + 1
             and _vol["Hipertrofia"][2] == _esperado_h
             and _esperado_h[0] == "75 kg"
             and _vol["Resistencia"][1] == ["8-12", "10-14", "12-16"]
             and _vol["Resistencia"][2] == ["60 kg", "60 kg", "60 kg"]
             and _vol["Resistencia"][0] == int(_series_banca))
    # plantilla limpia otra vez (reps 8-12 en las 4 semanas) para las
    # pruebas del descanso y de los pesos
    rt._sem_cargar_plantilla_mesociclo(0)
    raiz.update()
    _cerrar_ventanas("Pesos por semana")

    # descanso entre series del objetivo
    rt._sem_objetivo_var.set("Fuerza")
    rt._sem_aplicar_descanso_objetivo()
    _desc_f = {e.get("descanso_series") for n in (1, 2, 3, 4)
               for d in rt._sem_semanas[n].values()
               for e in d.get("ejercicios") or []}
    rt._sem_objetivo_var.set("Hipertrofia")
    rt._sem_aplicar_descanso_objetivo()
    _desc_h = {e.get("descanso_series") for n in (1, 2, 3, 4)
               for d in rt._sem_semanas[n].values()
               for e in d.get("ejercicios") or []}
    rt._sem_objetivo_var.set("Resistencia")
    _ficha_semana(2, "bench")["repeticiones"] = "15-20"
    rt._sem_aplicar_descanso_objetivo()
    _desc_r = {e.get("descanso_series") for n in (1, 2, 3, 4)
               for d in rt._sem_semanas[n].values()
               for e in d.get("ejercicios") or []}
    chequear("descanso del objetivo: 2-3 min en fuerza, 1-2 min en "
             "hipertrofia y en resistencia <1 min (1-2 min si la serie "
             "pasa de 15 reps) en las Semana 1-4",
             _desc_f == {"120-180"} and _desc_h == {"60-120"}
             and _desc_r == {"30-60", "60-120"}
             and _ficha_semana(2, "bench")["descanso_series"] == "60-120"
             and _ficha_semana(1, "bench")["descanso_series"] == "30-60"
             and "Descanso del objetivo (Resistencia" in rt.lbl_estado.cget(
                 "text"))
    _ficha_semana(2, "bench")["repeticiones"] = "10-14"
    _sem_s = rt._sem_semanas
    rt._sem_semanas = {}
    rt._sem_aplicar_descanso_objetivo()
    _aviso_vacio = rt.lbl_estado.cget("text")
    rt._sem_semanas = _sem_s
    chequear("descanso del objetivo: sin ejercicios en Semana 1-4 avisa "
             "y no toca nada",
             "No hay ejercicios en Semana 1-4" in _aviso_vacio)

    # pesos desde 1RM y 1RM guardado con objetivo
    rt._sem_n = 1
    rt._sem_datos = rt._sem_semanas[1]
    rt._sem_elegir_semana(2)
    rt._sem_objetivo_var.set("Resistencia")
    rt._sem_pesos_desde_1rm(False)
    raiz.update()
    chequear("pesos desde 1RM · Semana actual: con Resistencia la banca "
             "queda al 60 % (60 kg) y la barra nombra el objetivo",
             _ficha_semana(2, "bench")["peso"] == "60 kg"
             and "objetivo Resistencia" in rt.lbl_estado.cget("text"))
    rt._sem_objetivo_var.set("Fuerza")
    rt._sem_aplicar_rm_guardado({
        "ejercicio": _banca, "metodo": "Baechle (NSCA 2000)", "peso": 60.0,
        "rpe": None, "repeticiones": 8, "resultado": 100.0,
    })
    raiz.update()
    chequear("1RM guardado · Fuerza: aplicado a las 4 semanas "
             "(70 · 72,5 · 77,5 kg y deload 62,5 kg)",
             [_ficha_semana(n, "bench")["peso"] for n in (1, 2, 3, 4)]
             == ["70 kg", "72.5 kg", "77.5 kg", "62.5 kg"]
             and "objetivo Fuerza" in rt.lbl_estado.cget("text"))
    rt._sem_elegir_semana(1)

    # cuestionario ARMAR: tabla del objetivo, 5 modos, recomendado primero
    _tk_wait_7i = tk.Toplevel.wait_window
    _dlg = {}

    def _wait_dialogo_7i(self, *a, **k):
        tops_p = []

        def _tops_de(w):
            for h in w.winfo_children():
                if isinstance(h, tk.Toplevel):
                    tops_p.append(h)
                _tops_de(h)

        _tops_de(raiz)
        tops_p = [w for w in tops_p if "cómo progresar" in str(w.title())]
        if not tops_p:
            return
        top = tops_p[0]
        radios = []

        def _rbs(w):
            for h in w.winfo_children():
                if isinstance(h, tk.Radiobutton):
                    radios.append(h)
                _rbs(h)

        _rbs(top)
        _dlg["radios"] = [str(r.cget("value")) for r in radios]
        _dlg["sel"] = next((str(r.cget("value")) for r in radios
                            if str(self.tk.globalgetvar(
                                str(r.cget("variable"))))
                            == str(r.cget("value"))), None)
        if _dlg.get("marcar"):
            for r in radios:
                if str(r.cget("value")) == _dlg["marcar"]:
                    r.invoke()
                    break
        self.update_idletasks()
        self.update()
        # la tabla se lee AQUÍ: al pulsar ARMAR el diálogo se destruye
        _dlg["tablas"] = _treeviews_de(top)
        _dlg["filas"] = ([
            [str(c) for c in _dlg["tablas"][0].item(i, "values")]
            for i in _dlg["tablas"][0].get_children()]
            if _dlg["tablas"] else [])
        _dlg["textos"] = _textos_de(top)
        _dlg["alto"] = (self.winfo_height(), self.winfo_screenheight())
        # casilla de deload: alterna y mide la tabla (4 filas con deload,
        # 3 sin) y deja la variable como estaba
        _cbs_d = []

        def _cbs_de(w):
            for h in w.winfo_children():
                if isinstance(h, tk.Checkbutton):
                    _cbs_d.append(h)
                _cbs_de(h)

        _cbs_de(top)
        _dlg["checks"] = [str(c.cget("text")) for c in _cbs_d]
        if _cbs_d:
            _estado_cb = rt._sem_deload_var.get()
            _tab_dl = _dlg["tablas"][0]
            _dlg["s4_dl"] = str(_tab_dl.item(_tab_dl.get_children()[3],
                                             "values")[1])
            _cbs_d[0].invoke()          # alterna el deloading
            self.update()
            _dlg["s4_alt"] = str(_tab_dl.item(_tab_dl.get_children()[3],
                                              "values")[1])
            _cbs_d[0].invoke()          # vuelve al estado previo
            self.update()
            if rt._sem_deload_var.get() is not _estado_cb:
                _cbs_d[0].invoke()
        _dlg["deload_al_entrar"] = rt._sem_deload_var.get()

        def _armar(w):
            for h in w.winfo_children():
                if isinstance(h, tk.Button) and "ARMAR" in str(
                        h.cget("text")):
                    h.invoke()
                    return True
                if _armar(h):
                    return True
            return False

        _armar(top)

    try:
        tk.Toplevel.wait_window = _wait_dialogo_7i
        rt._sem_objetivo_var.set("Resistencia")
        _modo_r = rt._sem_preguntas_armar()
        chequear("ARMAR: con Resistencia el cuestionario preselecciona "
                 "«En repeticiones» (recomendado) y lista 5 modos",
                 _modo_r == "reps" and _dlg.get("sel") == "reps"
                 and _dlg.get("radios")
                 == ["reps", "peso", "series", "ambas", "doble"])
        _filas_d = _dlg.get("filas") or []
        chequear("ARMAR: el cuestionario trae la tabla de las 4 semanas "
                 "del objetivo, su línea y el modo recomendado marcado",
                 len(_dlg.get("tablas") or []) == 1
                 and len(_filas_d) == 4
                 and any("recomendado para resistencia" in t
                         for t in _dlg["textos"])
                 and any(t.startswith("Objetivo Resistencia")
                         for t in _dlg["textos"])
                 and any(t.startswith("Nivel Intermedio")
                         for t in _dlg["textos"])
                 and _filas_d[1][3] == "+2 reps"
                 and _filas_d[3][2] == "mitad de series")
        chequear("ARMAR: el cuestionario cabe en la pantalla (alto ≤ "
                 "pantalla − 60)",
                 _dlg["alto"][0] <= _dlg["alto"][1] - 60)
        _dlg["marcar"] = "series"
        _modo_s = rt._sem_preguntas_armar()
        _filas_d = _dlg.get("filas") or []
        chequear("ARMAR: al marcar otro modo la tabla se actualiza (En "
                 "series: +1 serie en la Semana 2)",
                 _modo_s == "series" and _filas_d[1][2] == "+1 serie"
                 and _filas_d[1][3] == "las de la rutina")
        _dlg.pop("marcar", None)
        rt._sem_objetivo_var.set("Fuerza")
        _modo_f = rt._sem_preguntas_armar()
        chequear("ARMAR: con Fuerza preselecciona «En peso» "
                 "(recomendado) primero",
                 _modo_f == "peso" and _dlg.get("radios", [None])[0] == "peso"
                 and _dlg.get("sel") == "peso"
                 and any(t.startswith("Objetivo Fuerza")
                         for t in _dlg["textos"]))
        rt._sem_objetivo_var.set("Hipertrofia")
        _modo_h = rt._sem_preguntas_armar()
        chequear("ARMAR: con Hipertrofia el orden y el recomendado son los "
                 "de siempre («En peso» primero)",
                 _modo_h == "peso"
                 and _dlg.get("radios")
                 == ["peso", "series", "ambas", "doble", "reps"]
                 and _dlg.get("sel") == "peso")
        chequear("ARMAR: la casilla «Deload S4» del cuestionario comparte "
                 "la variable del panel y vuelve la S4 normal↔descarga",
                 any("Semana 4 · deload" in t
                     for t in _dlg.get("checks") or [])
                 and _dlg.get("s4_dl") == "70-85 % 1RM · −10 %"
                 and "−10 %" not in str(_dlg.get("s4_alt"))
                 and rt._sem_deload_var.get() is True)
    finally:
        tk.Toplevel.wait_window = _tk_wait_7i
    _cerrar_ventanas("Armar desde 1RM")
    chequear("objetivo: sin errores de Tcl en todo el bloque (trazas y "
             "ventanas cerradas limpias)",
             not _errores_7i)
    chequear("objetivo: el menú 🏋 1RM ▾ no cambió (nivel + opciones) y "
             "la calculadora cita el objetivo",
             rt.menu_sem_1rm.index("end") == 11
             and "Objetivo {objetivo}" in fuente
             and "al_guardar=self._sem_aplicar_rm_guardado" in fuente)

    # 7j) Deloading OPCIONAL (pedido del autor: en principiantes,
    # intermedios y avanzados «el deloading casi no aplica»): la Semana 4
    # se arma SIEMPRE — normal por defecto y de descarga solo con la
    # casilla «Deload S4»
    rt._sem_deload_var.set(False)
    rt._sem_cargar_plantilla_mesociclo(0)
    raiz.update()
    _cerrar_ventanas("Pesos por semana")
    chequear("deload opcional: sin deload se arman las 4 semanas y la "
             "Semana 4 sale normal (lo dice la barra)",
             all(rt._sem_semanas.get(n) and any(
                 d.get("ejercicios")
                 for d in rt._sem_semanas[n].values()) for n in (1, 2, 3, 4))
             and "Semana 4 normal" in rt.lbl_estado.cget("text"))
    _rm_d = rt._rm_mapa()[rutinas_tab._normalizar(_banca)]
    _pct_d = rutinas_tab._sem_pct_reps(
        _ficha_semana(1, "bench")["repeticiones"], "Intermedio",
        "Hipertrofia")
    _kg1_d = rutinas_tab._discos_2_5(_rm_d * _pct_d / 100.0)
    _mults_d = _sem_rampa_nivel("Intermedio", "Hipertrofia")[1]
    _b_nd = [_ficha_semana(n, "bench") for n in (1, 2, 3, 4)]
    chequear("deload opcional: S1-S3 con la rampa normal del nivel y la "
             "S4 continuándola (paso³, +2 series de volumen)",
             _b_nd[0]["peso"] == f"{_kg1_d:g} kg"
             and _b_nd[1]["peso"]
             == f"{rutinas_tab._discos_2_5(_kg1_d * _mults_d[1]):g} kg"
             and _b_nd[2]["peso"]
             == f"{rutinas_tab._discos_2_5(_kg1_d * _mults_d[2]):g} kg"
             and _b_nd[3]["peso"] == f"{rutinas_tab._discos_2_5(
                 _kg1_d * _mults_d[2] * _mults_d[1]):g} kg"
             and _b_nd[1]["series"] == _b_nd[0]["series"]
             and int(_b_nd[2]["series"]) == int(_b_nd[0]["series"]) + 1
             and int(_b_nd[3]["series"]) == int(_b_nd[0]["series"]) + 2)
    rt._sem_deload_var.set(True)
    rt._sem_armar_mesociclo_1rm(prioridad_rm=True)
    raiz.update()
    _cerrar_ventanas("Pesos por semana")
    _b_d4 = _ficha_semana(4, "bench")
    chequear("deload opcional: activar la casilla convierte la Semana 4 "
             "en descarga (mitad de series y -10 %) sin mover S1-S3",
             int(_b_d4["series"]) == max(1, round(
                 int(_b_nd[0]["series"]) * CIC_DELOAD_SERIES))
             and _b_d4["peso"] == f"{rutinas_tab._discos_2_5(
                 _kg1_d * _mults_d[3]):g} kg"
             and [_ficha_semana(n, "bench")["peso"] for n in (1, 2, 3)]
             == [f["peso"] for f in _b_nd[:3]]
             and "Semana 4 de descarga" in rt.lbl_estado.cget("text"))
    # ventana de progresión: la fila de la Semana 4 cambia en vivo
    # (rampa normal sin deload · descarga −10 % al activar la casilla)
    rt._sem_deload_var.set(False)
    rt._sem_abrir_progresion()
    raiz.update()
    _v_nd = rt._sem_ventana_progresion
    _t_nd = _treeviews_de(_v_nd)[0]
    _carga_nd = str(_t_nd.item(_t_nd.get_children()[3], "values")[1])
    rt._sem_deload_var.set(True)
    raiz.update()
    _carga_d = str(_t_nd.item(_t_nd.get_children()[3], "values")[1])
    _v_nd.destroy()
    raiz.update()
    chequear("deload opcional: en la ventana, la Semana 4 pasa de rampa "
             "normal a descarga (−10 %) al activar «Deload S4»",
             "−10 %" not in _carga_nd and "−10 %" in _carga_d)
finally:
    raiz.report_callback_exception = _reportar_7i
    for _k, _v in _estado_7i.items():
        setattr(rt, _k, _v)
    rt._sem_nivel_var.set(_nivel_7i)
    rt._sem_objetivo_var.set(_obj_7i)
    rt._sem_deload_var.set(False)
    rt.entrada_sem_nombre.delete(0, tk.END)
    rt.entrada_sem_nombre.insert(0, _nombre_7i)
    _cerrar_ventanas("Progresión semanal")
    _cerrar_ventanas("Pesos por semana")
    rt._sem_marcar_boton_semana()
    rt._sem_pintar_semana()
    rt._sem_pintar_ejercicios()

# 8) PDF del ciclo (sin abrirlo en pantalla: se intercepta abrir_para_imprimir)
rutas_pdf = []
_abrir_rut_orig = rutinas_tab.rutina_print.abrir_para_imprimir
rutinas_tab.rutina_print.abrir_para_imprimir = (
    lambda ruta: rutas_pdf.append(ruta))
try:
    rt._cic_imprimir()
    raiz.update()
    pdf_ok = bool(rutas_pdf) and os.path.exists(rutas_pdf[0])
    if pdf_ok:
        os.remove(rutas_pdf[0])
except Exception as error:
    pdf_ok = False
    print("   error PDF:", error)
finally:
    rutinas_tab.rutina_print.abrir_para_imprimir = _abrir_rut_orig
chequear("PDF del ciclo generado sin errores", pdf_ok)

# 8b) Documento ACSM 2009 accesible desde Ciclos
ruta_acsm = os.path.abspath(os.path.join(
    os.path.dirname(rutinas_tab.__file__), "ACSM_2009_progresion.pdf"))
chequear("ACSM: el documento viaja con la app", os.path.exists(ruta_acsm))
rutas_acsm = []
os_startfile_orig = os.startfile
os.startfile = lambda r: rutas_acsm.append(r)
try:
    rt._cic_abrir_acsm()
finally:
    os.startfile = os_startfile_orig
chequear("ACSM: el botón abre el documento", rutas_acsm == [ruta_acsm])

# 9) Barra de estado se restablece al cambiar de sub-pestaña
rt.lbl_estado.configure(text="Ciclo aplicado: 8 semanas en el historial")
rt._al_cambiar_subpestana()
chequear("barra de estado: vuelve al texto base al cambiar de sub-pestaña",
         rt.lbl_estado.cget("text") == rt._estado_base)

# 10) Ciclos quedó en el índice 3 y su título/bases responden al cambio
rt.notebook_rut.select(0)
raiz.update_idletasks()
raiz.update()
rt.notebook_rut.select(3)
raiz.update_idletasks()
raiz.update()
chequear("ciclos: entrar al subtab refresca bases y pone título CICLOS",
         rt.titulo.cget("text") == "RUTINAS · CICLOS")
# el subtab 3 contiene la tabla de Ciclos (árbol de semanas del ciclo)
tab_cic = rt.notebook_rut.nametowidget(rt.notebook_rut.tabs()[3])
ancestro = rt.tree_cic.master
en_tab = False
while ancestro is not None:
    if ancestro is tab_cic:
        en_tab = True
        break
    ancestro = ancestro.master
chequear("ciclos: su tabla vive en la 4ª sub-pestaña", en_tab)

# 11) La calculadora de 1RM muestra los guardados del paciente en una
# tabla (con el registro de la BD); doble clic carga el ejercicio y hay
# eliminado con confirmación
App.id_paciente_antro = id_pac
app_dlg = App()
_tk_wait_original = tk.Toplevel.wait_window
tk.Toplevel.wait_window = lambda self, *a, **k: None


def _arbolitos(widget):
    salida = []
    for hijo in widget.winfo_children():
        if isinstance(hijo, ttk.Treeview):
            salida.append(hijo)
        salida.extend(_arbolitos(hijo))
    return salida


calculadora_1rm.abrir_dialogo_1rm(raiz, app_dlg, ejercicio="Sentadilla",
                                  ejercicios_rutina=[
                                      ("Press de banco plano "
                                       "(o «bench press»)", 140.0),
                                      ("Tracción pecho en polea alta", None),
                                  ],
                                  nivel_info="Nivel Principiante: "
                                             "Semana 1 al 65 %")
raiz.update()
tops = [w for w in raiz.winfo_children()
        if isinstance(w, tk.Toplevel)
        and "Calculadora de fuerza" in str(w.title())]
tablas_g = [tv for t in tops for tv in _arbolitos(t)
            if "metodo" in str(tv["columns"])
            and "fecha" in str(tv["columns"])]
chequear("calculadora 1RM: tabla «1RM guardados del paciente» presente",
         bool(tablas_g))
filas_g = [tv.item(i, "values") for tv in tablas_g
           for i in tv.get_children()]
chequear("calculadora 1RM: la tabla muestra el registro de la BD "
         "(banca 140 kg con fecha y método)",
         any(len(f) == 7
             and "bench" in rutinas_tab._normalizar(f[1])
             and f[3] == "140"
             and f[0].count("/") == 2
             for f in filas_g))
tablas_r = [tv for t in tops for tv in _arbolitos(t)
            if "ejercicio" in str(tv["columns"])
            and "rm" in str(tv["columns"])
            and "fecha" not in str(tv["columns"])]
chequear("calculadora 1RM: lista de los ejercicios de la rutina cargada",
         bool(tablas_r) and any(
             any("bench" in rutinas_tab._normalizar(tv.item(i, "values")[0])
                 and tv.item(i, "values")[1] == "140 kg"
                 for i in tv.get_children())
             for tv in tablas_r))
def _etiquetas(widget):
    salida = []
    for hijo in widget.winfo_children():
        if isinstance(hijo, tk.Label):
            salida.append(str(hijo.cget("text")))
        salida.extend(_etiquetas(hijo))
    return salida


etiquetas_dlg = []
for t in tops:
    etiquetas_dlg.extend(_etiquetas(t))
chequear("calculadora 1RM: el nivel del paciente se muestra en el diálogo",
         any(txt.startswith("Nivel Principiante") for txt in etiquetas_dlg))
combos_dlg = []


def _combos(widget):
    for hijo in widget.winfo_children():
        if isinstance(hijo, ttk.Combobox):
            combos_dlg.append(hijo)
        _combos(hijo)


for t in tops:
    _combos(t)
combo_ej = next((c for c in combos_dlg
                 if len(c.cget("values") or ()) == 2), None)
chequear("calculadora 1RM: con rutina cargada el selector trae SOLO sus "
         "ejercicios (2)",
         combo_ej is not None
         and "bench" in rutinas_tab._normalizar(combo_ej.cget("values")[0]))
fuente_calc = Path(calculadora_1rm.__file__).read_text(encoding="utf-8")
chequear("calculadora 1RM: campos en fondo negro con letras blancas",
         "bg=NEGRO, fg=BLANCO" in fuente_calc
         and fuente_calc.count('style="R1.TCombobox"') == 3
         and "TCombobox*Listbox.background" in fuente_calc)


def _canvases(widget):
    salida = []
    for hijo in widget.winfo_children():
        if isinstance(hijo, tk.Canvas):
            salida.append(hijo)
        salida.extend(_canvases(hijo))
    return salida


def _alto_region(lienzo):
    partes = str(lienzo.cget("scrollregion")).split()
    return int(partes[3]) if len(partes) == 4 else -1


lienzos_dlg = [c for t in tops for c in _canvases(t)]
chequear("calculadora 1RM: contenido en lienzo con barra vertical",
         bool(lienzos_dlg))
chequear("calculadora 1RM: todo el contenido registrado en el scroll "
         "(se llega hasta abajo)",
         any(_alto_region(c) >= c.winfo_children()[0].winfo_reqheight() - 2
             for c in lienzos_dlg if c.winfo_children()))
chequear("calculadora 1RM: el lienzo no crece más allá de la pantalla",
         all(int(c.cget("height") or 0) <= c.winfo_screenheight() - 110
             for c in lienzos_dlg))
chequear("calculadora 1RM: rueda del mouse desplaza el diálogo",
         'bind_all("<MouseWheel>", _al_rueda' in fuente_calc
         and "yview_scroll" in fuente_calc)
def _botones_todos(widget):
    salida = []
    for hijo in widget.winfo_children():
        if isinstance(hijo, tk.Button):
            salida.append(str(hijo.cget("text")))
        salida.extend(_botones_todos(hijo))
    return salida


chequear("calculadora 1RM: botón ⛶ MAXIMIZAR en el encabezado",
         any("MAXIMIZAR" in txt for t in tops
             for txt in _botones_todos(t)))
chequear("calculadora 1RM: ventana con minimizar y maximizar nativos",
         "dialogo.resizable(True, True)" in fuente_calc
         and "dialogo.minsize(720, 520)" in fuente_calc
         # transient deja solo-cerrar en Windows: estilos forzados Y
         # marco refrescado (sin SWP_FRAMECHANGED no se pintan los
         # botones aunque los estilos queden guardados)
         and "GetWindowLongW" in fuente_calc
         and "SetWindowLongW" in fuente_calc
         and "SetWindowPos" in fuente_calc
         and "0x0020" in fuente_calc)
# el botón — MINIMIZAR del membrete vive en la app completa (el test usa
# un App ligero): se verifica por fuente, como los campos negros
fuente_app = (Path(os.path.dirname(os.path.abspath(__file__)))
              / "nutricion_deportiva.py").read_text(encoding="utf-8")
chequear("pantalla: botón — MINIMIZAR en el membrete (iconify)",
         '"— MINIMIZAR"' in fuente_app and "command=self.iconify" in fuente_app)
for t in tops:
    t.destroy()
tk.Toplevel.wait_window = _tk_wait_original
App.id_paciente_antro = None

# 11b) El botón 🏋 1RM de la vista diaria TAMBIÉN limita el selector a
# los ejercicios de la rutina cargada (no el catálogo completo)
tk.Toplevel.wait_window = lambda self, *a, **k: None
rt._abrir_1rm()
raiz.update()
tops_b = [w for w in list(raiz.winfo_children())
          + list(rt.marco.winfo_children())
          if isinstance(w, tk.Toplevel)
          and "Calculadora de fuerza" in str(w.title())]
combos_b = []


def _combos_b(widget):
    for hijo in widget.winfo_children():
        if isinstance(hijo, ttk.Combobox):
            combos_b.append(hijo)
        _combos_b(hijo)


for t in tops_b:
    _combos_b(t)
combo_ej_b = next((c for c in combos_b
                   if c.cget("values") and len(c.cget("values")) < 20
                   and len(str(c.cget("values")[0])) > 8), None)
valores_b = list(combo_ej_b.cget("values") or ()) if combo_ej_b else []
chequear("botón 🏋 1RM (vista diaria): selector SOLO con los ejercicios "
         "de la rutina cargada (9, no el catálogo)",
         combo_ej_b is not None and len(valores_b) == 9
         and all("polea" in rutinas_tab._normalizar(v)
                 or "bench" in rutinas_tab._normalizar(v)
                 or "piernas" in rutinas_tab._normalizar(v)
                 or "rodillas" in rutinas_tab._normalizar(v)
                 or "pelvis" in rutinas_tab._normalizar(v)
                 for v in valores_b))
for t in tops_b:
    t.destroy()
tk.Toplevel.wait_window = _tk_wait_original
App.id_paciente_antro = None

# 12) Eliminar rutinas guardadas simples (★ del combo del día)
rt._sem_guardar_dia_simple()
raiz.update()
simples = database.get_rutinas_guardadas(semanal=0)
chequear("rutina simple: GUARDAR DÍA crea una rutina simple en la biblioteca",
         len(simples) >= 1 and len(rt._sem_simples) >= 1)
rt.combo_sem_simple.set(rt._sem_simples[0]["nombre"])
_askyesno_original = rutinas_tab.messagebox.askyesno
try:
    rutinas_tab.messagebox.askyesno = lambda *a, **k: False
    rt._sem_eliminar_simple()
    chequear("rutina simple: cancelar la confirmación conserva la rutina",
             len(database.get_rutinas_guardadas(semanal=0))
             == len(simples))
    rutinas_tab.messagebox.askyesno = lambda *a, **k: True
    rt._sem_eliminar_simple()
    raiz.update()
    chequear("rutina simple: confirmada se elimina de la biblioteca",
             len(database.get_rutinas_guardadas(semanal=0))
             == len(simples) - 1
             and "guardada eliminada" in rt.lbl_estado.cget("text"))
finally:
    rutinas_tab.messagebox.askyesno = _askyesno_original

# 13) Antecedentes: barra GUARDAR · EDITAR · IMPRIMIR · LIMPIAR al pie
# de la pestaña (fuera de los paneles: el contenido ya no la comprime)
# y EDITAR que trae de la BD lo guardado del paciente
import antecedentes_print  # noqa: E402
import antecedentes_tab  # noqa: E402

_info_ant = []
_warn_ant = []
antecedentes_tab.messagebox.showinfo = lambda *a, **k: _info_ant.append(a)
antecedentes_tab.messagebox.showwarning = (
    lambda *a, **k: _warn_ant.append(a))

at = antecedentes_tab.AntecedentesTab(App())
at.create(nb)
nb.select(at.marco)
raiz.update_idletasks()
raiz.update()

botones_ant = {}


def _botones_ant(widget):
    for hijo in widget.winfo_children():
        if isinstance(hijo, tk.Button):
            botones_ant[str(hijo.cget("text"))] = hijo
        _botones_ant(hijo)


_botones_ant(at.marco)
chequear("antecedentes: barra con 💾 GUARDAR, ✏ EDITAR, 🖨 IMPRIMIR y "
         "🧹 LIMPIAR en la pestaña",
         all(n in botones_ant for n in (
             "💾 GUARDAR", "✏ EDITAR", "🖨 IMPRIMIR", "🧹 LIMPIAR")))
barra_ant = botones_ant["💾 GUARDAR"].master
chequear("antecedentes: la barra cuelga del marco de la pestaña al pie "
         "(side=bottom, empaquetada antes que los paneles)",
         barra_ant.master is at.marco
         and barra_ant.pack_info().get("side") == "bottom")

# ventana chica (900x600): la barra del pie debe seguir completa
raiz.geometry("900x600+40+40")
raiz.deiconify()
raiz.update_idletasks()
raiz.update()
chequear("antecedentes: con ventana de 900x600 los 4 botones SIGUEN "
         "visibles (los paneles ya no los tapan)",
         all(botones_ant[n].winfo_ismapped()
             and botones_ant[n].winfo_height() >= 20
             for n in ("💾 GUARDAR", "✏ EDITAR", "🖨 IMPRIMIR",
                       "🧹 LIMPIAR"))
         and barra_ant.winfo_rooty() + barra_ant.winfo_height()
         <= raiz.winfo_rooty() + raiz.winfo_height())
raiz.withdraw()
raiz.geometry("1200x800+40+40")
raiz.update_idletasks()
raiz.update()

# sin paciente: EDITAR e IMPRIMIR avisan y no tocan la BD ni generan PDF
at_sin = antecedentes_tab.AntecedentesTab(App())
at_sin.editar()
at_sin.imprimir()
chequear("antecedentes: EDITAR e IMPRIMIR sin paciente solo avisan "
         "(2 avisos)",
         len(_warn_ant) == 2)

# flujo completo con paciente de la BD temporal
pid_ant = database.guardar_paciente({"nombre": "Humo Antecedentes"})
at.paciente_id = pid_ant
at.textos["pat_familiares"].insert("1.0", "Diabetes tipo 2 (madre)")
at.habitos["nopat_tabaco"].set("A diario")
at.desplegables["estilo_lugar_entrenamiento"].set("Gimnasio")
for opcion, var in at.selecciones["eval_condiciones_medicas"].items():
    var.set(opcion == "Ninguna")
at.guardar()
guardados = database.get_antecedentes(pid_ant) or {}
chequear("antecedentes: GUARDAR manda los 4 tipos de campo a la BD "
         "(texto, hábito, desplegable y selección múltiple)",
         guardados.get("pat_familiares") == "Diabetes tipo 2 (madre)"
         and guardados.get("nopat_tabaco") == "A diario"
         and guardados.get("estilo_lugar_entrenamiento") == "Gimnasio"
         and guardados.get("eval_condiciones_medicas") == "Ninguna")
at.limpiar()
chequear("antecedentes: LIMPIAR vacía el formulario",
         at.textos["pat_familiares"].get("1.0", "end").strip() == ""
         and at.habitos["nopat_tabaco"].get() == "")
at.editar()
chequear("antecedentes: EDITAR trae de la BD lo guardado al formulario",
         at.textos["pat_familiares"].get("1.0", "end").strip()
         == "Diabetes tipo 2 (madre)"
         and at.habitos["nopat_tabaco"].get() == "A diario"
         and "Editando antecedentes" in at.lbl_estado.cget("text")
         and len(_info_ant) >= 1)

# IMPRIMIR: PDF real en TMP y sin abrir el visor externo
impresas = []
antecedentes_print.abrir_para_imprimir = (
    lambda ruta: impresas.append(ruta))
antecedentes_print.ruta_temporal_pdf = lambda nombre: str(
    TMP / "humo_antecedentes.pdf")
at.imprimir()
pdf_ant = TMP / "humo_antecedentes.pdf"
chequear("antecedentes: IMPRIMIR genera el PDF (membrete, paciente y "
         "secciones) y lo manda a abrir",
         pdf_ant.is_file() and pdf_ant.stat().st_size > 10000
         and impresas == [str(pdf_ant)])

# 14) Fórmulas predictivas: al elegir Schofield-METs la fila Actividad
# se QUITA de Datos del sujeto (su GET sale del Compendio METs + PAL);
# con Valencia/Mifflin vuelve, cada una con su factor propio
import formulas_tab  # noqa: E402

ft = formulas_tab.FormulasTab(App())
ft.create(nb)
nb.select(nb.tabs()[-1])
raiz.update_idletasks()
raiz.update()


def _manejada(widget):
    """'' si el widget no está en la grilla (grid_remove), 'grid' si sí."""
    return widget.winfo_manager()


chequear("fórmulas: con Schofield-METs (inicial) la fila Actividad NO "
         "está en Datos del sujeto",
         _manejada(ft.lbl_actividad_sujeto) == ""
         and _manejada(ft.combo_actividad_sujeto) == "")
ft.formula_var.set("Valencia")
raiz.update()
chequear("fórmulas: con Valencia la fila Actividad VUELVE (y METs+PAL "
         "siguen contraídos)",
         _manejada(ft.lbl_actividad_sujeto) == "grid"
         and _manejada(ft.combo_actividad_sujeto) == "grid"
         and _manejada(ft.frame_mets) == ""
         and _manejada(ft.frame_pal) == "")
ft.combo_actividad_sujeto.set("Actividad ligera (1.375)")
ft._guardar_factor_formula()
ft.formula_var.set(formulas_tab.FORMULA_MIFFLIN)
raiz.update()
chequear("fórmulas: con Mifflin la fila Actividad está y recupera SU "
         "propio factor (moderada)",
         _manejada(ft.combo_actividad_sujeto) == "grid"
         and ft.actividad_var.get() == "Actividad moderada (1.55)")
ft.formula_var.set("Valencia")
raiz.update()
chequear("fórmulas: Valencia recuerda su factor (ligera) al volver",
         ft.actividad_var.get() == "Actividad ligera (1.375)")
ft.formula_var.set("Schofield-METs")
raiz.update()
chequear("fórmulas: volver a Schofield-METs QUITA la fila Actividad de "
         "Datos del sujeto otra vez",
         _manejada(ft.lbl_actividad_sujeto) == ""
         and _manejada(ft.combo_actividad_sujeto) == "")

# ==================================================================
# 14b) Impresión de la rutina (10 dic; pedido del autor: «cuando
# imprima la rutina en la descripción revisa que los ejercicios se
# impriman una vez y no se repitan tanto en imprimir descripción o
# imprimir ambos»). El PDF de la rutina —la del paciente y la semanal de
# las tablas usan el mismo generador— describe cada ejercicio UNA vez, la
# primera vez que aparece, aunque la rutina lo repita otro día o en la
# misma tabla; las tablas por día siguen trayendo todas sus filas.
# ==================================================================
import rutina_print  # noqa: E402
from pypdf import PdfReader  # noqa: E402


def rp_ej(dia, nombre, series, reps, peso="", descanso="120", catalogo=None):
    """Fila de rutina como las arma la app al imprimir (con la ficha del
    catálogo cuando viene de ahí)."""
    return {
        "dia": dia, "orden": 1, "descanso": 0,
        "grupo": catalogo[0] if catalogo else None,
        "num": catalogo[1] if catalogo else None,
        "nombre": nombre, "equipo": "BARRA", "series": series,
        "repeticiones": reps, "descanso_rep": "",
        "descanso_series": descanso, "peso": peso, "notas": "Tren",
        "descripcion": f"DESCRUTINA{nombre.upper()} cómo se realiza",
        "imagen_blob": None, "imagen_nombre": None,
    }


def rp_texto(ruta):
    """Texto del PDF en una sola línea y con espacios sencillos."""
    return " ".join(" ".join(
        pagina.extract_text() for pagina in PdfReader(str(ruta)).pages
    ).split())


def rp_veces(modo):
    """Cuántas veces se describe cada ejercicio en ese modo."""
    return {
        n: rp_textos[modo].count("DESCRUTINA" + n.upper())
        for n in rp_nombres
    }


def rp_chequear(nombre, condicion, extra=""):
    """chequear que además enseña `extra` si no se cumple."""
    if not condicion:
        print("     <<<", extra)
    chequear(nombre, condicion)


rp_nombres = ("Sentadilla", "Press banca", "Remo", "Plancha", "Zancada",
              "Peso muerto", "Farmer")
rp_plan = [
    # sentadilla y press banca tres días; remo un solo día; plancha dos
    # veces el mismo día; zancada con distinto descanso según el día;
    # farmer sin catálogo repetido otro día
    rp_ej("Lunes", "Sentadilla", "4", "8", "60 kg",
          catalogo=("piernas", "10")),
    rp_ej("Lunes", "Press banca", "3", "10", catalogo=("pectorales", "03")),
    rp_ej("Lunes", "Remo", "3", "12", catalogo=("espalda", "05")),
    rp_ej("Lunes", "Plancha", "3", "30 s"),
    rp_ej("Lunes", "Plancha", "3", "45 s"),
    rp_ej("Lunes", "Zancada", "3", "10", descanso="60",
          catalogo=("piernas", "07")),
    rp_ej("Lunes", "Farmer", "3", "40 s"),
    {"dia": "Martes", "orden": 1, "descanso": 1, "nombre": "Descanso"},
    rp_ej("Miércoles", "Sentadilla", "4", "8", "60 kg",
          catalogo=("piernas", "10")),
    rp_ej("Miércoles", "Press banca", "3", "10",
          catalogo=("pectorales", "03")),
    rp_ej("Miércoles", "Peso muerto", "3", "5", catalogo=("espalda", "01")),
    rp_ej("Miércoles", "Zancada", "3", "10", descanso="90",
          catalogo=("piernas", "07")),
    {"dia": "Jueves", "orden": 1, "descanso": 1, "nombre": "Descanso"},
    # el viernes la sentadilla llega con OTRO nombre: es el mismo
    # ejercicio del catálogo y no se vuelve a describir
    rp_ej("Viernes", "Sentadilla (variante)", "5", "5", "80 kg",
          catalogo=("piernas", "10")),
    rp_ej("Viernes", "Press banca", "3", "10",
          catalogo=("pectorales", "03")),
    rp_ej("Viernes", "Farmer", "3", "40 s"),
]
rp_paciente = {"nombre": "Ana García", "fecha_nacimiento": "1990-05-01"}
rp_textos = {}
for rp_modo in ("descripcion", "todo", "tabla"):
    rp_ruta = TMP / f"humo_rutina_{rp_modo}.pdf"
    rutina_print.generar_pdf_rutina(
        str(rp_ruta), rp_paciente, rp_plan, modo=rp_modo
    )
    rp_textos[rp_modo] = rp_texto(rp_ruta)

rp_dias = ("LUNES", "MARTES", "MIÉRCOLES", "JUEVES", "VIERNES")
rp_chequear("impresión · DESCRIPCIÓN: cada ejercicio se describe una sola vez "
         "(aunque la rutina lo repita otro día, en la misma tabla o con "
         "otro nombre)",
         all(v == 1 for v in rp_veces("descripcion").values()),
         f"{rp_veces('descripcion')}")
rp_chequear("impresión · DESCRIPCIÓN: no sale el título de un día cuyos "
         "ejercicios ya están descritos (viernes), y sí los días de descanso",
         "VIERNES" not in rp_textos["descripcion"]
         and all(d in rp_textos["descripcion"] for d in rp_dias[:4]),
         [d for d in rp_dias if d not in rp_textos["descripcion"]])
rp_sentadilla = rp_textos["descripcion"][
    rp_textos["descripcion"].find("1. Sentadilla"):
    rp_textos["descripcion"].find("DESCRUTINASENTADILLA")]
rp_chequear("impresión · el ejercicio de varios días anota sus días, y si "
         "cambia la prescripción se agrupa por prescripción en vez de "
         "repetir cada día",
         # press banca: igual todos los días → anota sus días
         "Días: Lunes, Miércoles, Viernes" in rp_textos["descripcion"]
         # sentadilla: lunes y miércoles comparten prescripción, viernes no
         # (miércoles no trae línea propia: va con lunes)
         and "Lunes, Miércoles: 4 series" in rp_sentadilla
         and "Viernes: 5 series" in rp_sentadilla
         and "| Miércoles:" not in rp_sentadilla
         # zancada: cambia el descanso según el día → una línea por día
         and "Lunes: 3 series" in rp_textos["descripcion"]
         and "Miércoles: 3 series" in rp_textos["descripcion"]
         and "Descanso entre series: 60 s" in rp_textos["descripcion"]
         and "Descanso entre series: 90 s" in rp_textos["descripcion"],
         rp_sentadilla)
rp_chequear("impresión · el ejercicio de un solo día conserva su formato de "
         "siempre, y el repetido sin catálogo se describe una vez con sus días",
         "Prescripción: 3 series" in rp_textos["descripcion"]
         and "Días: Lunes, Viernes" in rp_textos["descripcion"]
         and rp_textos["descripcion"].count("Días:") == 2,
         rp_textos["descripcion"].count("Días:"))
rp_chequear("impresión · AMBOS: también una sola vez, con los cinco días y "
         "todas las filas en las tablas",
         all(v == 1 for v in rp_veces("todo").values())
         and all(d in rp_textos["todo"] for d in rp_dias)
         and rp_textos["todo"].count("80 kg") >= 2
         and rp_textos["todo"].count("Días: Lunes, Miércoles, Viernes") == 1,
         f"{rp_veces('todo')} 80 kg x{rp_textos['todo'].count('80 kg')}")
rp_chequear("impresión · TABLA: no describe ningún ejercicio",
         all(v == 0 for v in rp_veces("tabla").values())
         and all(d in rp_textos["tabla"] for d in rp_dias),
         f"{rp_veces('tabla')}")

# ==================================================================
# 15) Cierre con cambios sin guardar (8 dic; pedido del autor: «cuando
# intente cerrar el programa verifica si hubo algún cambio y pregunta si
# quieres guardar los cambios; si dice sí permite guardar, si dice no no
# guardes los cambios realizados»). Se prueba la app COMPLETA —la ✕ es
# de la ventana entera, no de una pestaña— sobre esta misma BD temporal,
# con una segunda raíz Tk real (app). Cada pestaña que guarda con botón
# toma una FOTO de su estado al cargar, guardar y limpiar y se compara
# al cerrar: cualquier edición queda detectada por donde entre.
# ==================================================================
import cambios  # noqa: E402
import nutricion_deportiva as nd  # noqa: E402
from tkinter import messagebox  # noqa: E402

# los avisos (GUARDADO, validaciones) se recogen en vez de mostrarse
AVISOS = []
_ORIGINALES_AVISO = {
    nombre: getattr(messagebox, nombre)
    for nombre in ("showinfo", "showwarning", "showerror")
}
_ORIGINAL_ASK = messagebox.askyesno
for _nombre in ("showinfo", "showwarning", "showerror"):
    setattr(messagebox, _nombre,
            lambda *a, _n=_nombre, **k: AVISOS.append((_n, a)))
messagebox.askyesno = lambda *a, **k: True

# la pregunta al cerrar se simula: se anota lo que preguntó y se responde
# lo que diga RESPUESTAS (vacía = se cerró la pregunta: vuelve a la app)
PREGUNTAR_REAL = cambios.preguntar
PREGUNTAS = []
RESPUESTAS = []


def preguntar_falsa(parent, pendientes):
    PREGUNTAS.append([(p.seccion, p.detalle, p.bloqueo()) for p in pendientes])
    return RESPUESTAS.pop(0) if RESPUESTAS else None


cambios.preguntar = preguntar_falsa
CERRADOS = []


def c_cerrar():
    """Pulsa la ✕ y devuelve (lo que preguntó, nº de veces que se cerró)."""
    PREGUNTAS.clear()
    AVISOS.clear()
    CERRADOS.clear()
    app._al_cerrar()
    app.update()
    return (list(PREGUNTAS[-1]) if PREGUNTAS else []), len(CERRADOS)


def secciones_preguntadas():
    return [s for s, _d, _b in PREGUNTAS[-1]]


def c_descendientes(widget):
    for hijo in widget.winfo_children():
        yield hijo
        yield from c_descendientes(hijo)


def chequear_cierre(nombre, condicion, extra=""):
    if not condicion:
        print("     <<<", extra)
    chequear(nombre, condicion)


# Tk solo toma como raíz por defecto la PRIMERA ventana del proceso (van
# ahí las variables y las imágenes creadas sin dueño): la raíz de las
# pruebas por pestaña ya terminó y se cierra para que la app completa sea
# esa raíz, igual que al abrir el programa.
raiz.destroy()
app = nd.App()   # la ventana principal de verdad
app.geometry("960x800+40+40")
app.destroy = lambda: CERRADOS.append(1)   # que no se cierre de verdad
app.update()

c_rt = app.tab_rutinas
c_at = app.tab_antecedentes
eq = app.tab_equivalentes
mn = app.tab_menus
sp = app.tab_suplementos

pid_a = database.guardar_paciente({"nombre": "Ana García", "peso": "60"})
pid_b = database.guardar_paciente({"nombre": "Beto López", "peso": "80"})
pac_a = database.obtener_paciente(pid_a)
pac_b = database.obtener_paciente(pid_b)


def c_escribir(entry, texto, con_foco=False):
    """Escribe como el teclado: inserta y suelta una tecla. Vale para cajas
    de una línea (Entry) y de varias (Text). Con con_foco=True se asegura
    de que el campo tenga el foco: Tk entrega las teclas al widget con
    foco y a la vista, y así es como la impedancia y el ISAK apuntan al
    paciente dueño (<KeyRelease>)."""
    multi = isinstance(entry, tk.Text)
    entry.delete("1.0", "end") if multi else entry.delete(0, "end")
    entry.insert("1.0", texto) if multi else entry.insert(0, texto)
    if con_foco:
        # focus_force: el proceso de prueba corre en segundo plano y Tk
        # aplaza el foco hasta que la ventana sea la activa
        entry.focus_force()
        app.update()
        for _intento in range(30):
            if app.focus_get() is entry:
                break
            entry.focus_force()
            app.update()
        assert app.focus_get() is entry, "el campo no tomó el foco"
    entry.event_generate("<KeyRelease>", keysym="a")
    app.update()


def c_escribir_antro(entry, texto):
    c_en_pestana(app.marco_antro)
    c_escribir(entry, texto, con_foco=True)


def c_escribir_isak(entry, texto):
    c_en_pestana(app.marco_antro)
    c_escribir(entry, texto, con_foco=True)


def c_en_pestana(marco):
    """Abre la pestaña donde está el campo (solo se teclea donde se mira:
    Tk entrega las teclas al widget con foco y a la vista)."""
    app.notebook.select(marco)
    app.update()


def c_limpiar():
    """Deja la app sin nada pendiente (los pasos que «NO cierra» dejan
    los cambios en pantalla porque aquí destroy está simulado)."""
    app._limpiar(app.entries_antro)
    app._dueno_impedancia = None
    for clave, entry in app.entries_isak.items():
        if clave != "id_paciente":
            entry.delete(0, "end")
    app._dueno_isak = None
    c_at._escribir({})
    c_at._foto = c_at._estado()
    sp.seleccion = database.get_suplementos_paciente(sp.paciente_id) \
        if sp.paciente_id else []
    sp._render_seleccion()
    sp._foto = sp._estado()
    c_rt._sem_cargar_paciente()


# ---------------------------------------------------------------- 1) limpio
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
p, c = c_cerrar()
chequear_cierre("1. sin cambios: la ✕ cierra directo, sin preguntar",
         p == [] and c == 1, f"{p} {c}")

# ---------------------------------------------------------------- 2) SÍ guarda
c_escribir(c_at.textos["pat_familiares"], "Diabetes tipo 2 (madre)")
sp.seleccion.append({
    "paciente_id": pid_a, "id_suplemento": 1, "nombre": "Creatina",
    "categoria": "x", "posologia": "y", "momento": "Diario",
    "dosis": "5 g", "notas": "",
})
sp._render_seleccion()
eq.equivalentes[2].set("7")
mn.datos["Lunes"]["alimentos"][0] = [
    {"subgrupo_idx": 0, "eq_cantidad": 1, "alimento": "Zanahoria"}]
mn._actualizar_totales()
c_escribir_antro(app.entries_antro["fecha"], "08/12/2026")
c_escribir_antro(app.entries_antro["peso"], "61.5")
c_escribir_isak(app.entries_isak["triceps_1"], "12")
p, c = c_cerrar()
chequear_cierre("2a. con cambios: pregunta, nombra cada pestaña y no cierra aún",
         secciones_preguntadas() == ["Antropometría", "Antropometría", "Antecedentes",
                         "Equivalentes", "Menús", "Suplementos"]
         and c == 0 and all(b == "" for _s, _d, b in p), f"{p} {c}")
RESPUESTAS.append("guardar")
p, c = c_cerrar()
guardados = database.get_antecedentes(pid_a) or {}
eq_db = database.get_equivalentes(pid_a)
menu_db = database.get_menu(pid_a)
sup_db = database.get_suplementos_paciente(pid_a)
antro_db = [r for r in database.obtener_antropometria()
            if r["paciente_id"] == pid_a]
isak_db = database.obtener_perfil_isak(pid_a)
chequear_cierre("2b. SÍ guarda todo: antecedentes, equivalentes, menú, suplementos, "
         "impedancia y perfil ISAK en la BD",
         guardados.get("pat_familiares") == "Diabetes tipo 2 (madre)"
         and len(eq_db) == 1 and json.loads(eq_db[0]["detalle"])
         ["equivalentes"][2]["equivalentes"] == 7
         and menu_db is not None and "Zanahoria" in menu_db["detalle"]
         and len(sup_db) == 1 and sup_db[0]["dosis"] == "5 g"
         and len(antro_db) == 1 and antro_db[0]["peso"] == "61.5"
         and len(isak_db) == 1
         and json.loads(isak_db[0]["datos"])["triceps_1"] == "12",
         f"{guardados.get('pat_familiares')} {eq_db} {sup_db} {antro_db} {isak_db}")
chequear_cierre("2c. tras guardar cierra, sin avisos y sin nada pendiente",
         c == 1 and AVISOS == [] and app._cambios_pendientes() == [],
         f"c={c} avisos={AVISOS} pend={app._cambios_pendientes()}")
chequear_cierre("2d. la impedancia y el ISAK guardados dejan el formulario limpio",
         all(e.get() == "" for e in app.entries_antro.values())
         and app.entries_isak["triceps_1"].get() == "")

# ---------------------------------------------------------------- 3) NO descarta
c_escribir(c_at.textos["pat_personales"], "Hipotiroidismo")
RESPUESTAS.append("descartar")
p, c = c_cerrar()
chequear_cierre("3a. NO cierra sin guardar: la ventana se cierra",
         secciones_preguntadas() == ["Antecedentes"] and c == 1, f"{p} {c}")
guardados = database.get_antecedentes(pid_a) or {}
chequear_cierre("3b. NO cierra sin guardar: nada llegó a la BD",
         guardados.get("pat_personales", "") == "" and AVISOS == [],
         f"{guardados.get('pat_personales')!r}")
c_limpiar()

# ---------------------------------------------------------------- 4) Escape vuelve
c_escribir(c_at.textos["pat_personales"], "Hipotiroidismo")
RESPUESTAS.append(None)
p, c = c_cerrar()
chequear_cierre("4. cerrar la pregunta (Escape/✕) vuelve a la app: no se cierra "
         "y el cambio sigue en pantalla",
         secciones_preguntadas() == ["Antecedentes"] and c == 0
         and c_at.textos["pat_personales"].get("1.0", "end").strip()
         == "Hipotiroidismo", f"{p} {c}")
c_limpiar()

# ---------------------------------------------------------------- 5) bloqueos
c_escribir_antro(app.entries_antro["peso"], "62")        # sin fecha
c_escribir(c_at.textos["pat_personales"], "x")
RESPUESTAS.append("guardar")
p, c = c_cerrar()
chequear_cierre("5a. lo que no se puede guardar se marca con su motivo (impedancia "
         "sin fecha)",
         [b for s, _d, b in p if s == "Antropometría"]
         == ["falta la fecha de la impedancia"] and c == 0, f"{p} {c}")
chequear_cierre("5b. con algo bloqueado: guarda lo que puede, NO cierra y avisa",
         (database.get_antecedentes(pid_a) or {}).get("pat_personales") == "x"
         and not [r for r in database.obtener_antropometria()
                  if r["paciente_id"] == pid_a and r["peso"] == "62"]
         and len(AVISOS) == 1 and AVISOS[0][0] == "showwarning"
         and "falta la fecha" in AVISOS[0][1][1]
         and "NO se cerró" in AVISOS[0][1][1], f"{AVISOS}")
p, c = c_cerrar()
chequear_cierre("5c. al volver a cerrar solo queda lo que faltaba",
         secciones_preguntadas() == ["Antropometría"]
         and [b for _s, _d, b in p] == ["falta la fecha de la impedancia"],
         f"{p}")

# sin paciente: se avisa, y NUNCA se guarda sin paciente
app._limpiar(app.entries_antro)
app._dueno_impedancia = None
app.nuevo_paciente()
app.update()
c_escribir(c_at.textos["pat_personales"], "sin paciente")
p, c = c_cerrar()
chequear_cierre("5d. cambio sin paciente seleccionado: se marca y no se cierra solo",
         [b for _s, _d, b in p] == [cambios.SIN_PACIENTE] and c == 0, f"{p} {c}")
RESPUESTAS.append("guardar")
p, c = c_cerrar()
nulos = database.get_connection().execute(
    "SELECT COUNT(*) FROM antecedentes WHERE paciente_id IS NULL"
).fetchone()[0]
chequear_cierre("5e. nunca se guarda un registro sin paciente",
         nulos == 0 and c == 0 and len(AVISOS) == 1, f"{nulos} {AVISOS}")
c_at._escribir({})
c_at._foto = c_at._estado()

# ---------------------------------------------------------------- 6) paciente NUEVO
# ficha nueva + datos en otras pestañas sin paciente: SÍ crea al paciente
# y guarda lo demás bajo él
app.nuevo_paciente()
app.update()
c_escribir(app.entries["nombre"], "Carla Nueva")
c_escribir(app.entries["peso"], "55")
c_escribir(c_at.textos["pat_familiares"], "Familiar de Carla")
p, c = c_cerrar()
chequear_cierre("6a. paciente nuevo sin guardar + antecedentes escritos: pregunta, "
         "y los antecedentes no salen bloqueados (irán bajo el paciente nuevo)",
         secciones_preguntadas()[0] == "Paciente"
         and "ficha de paciente nuevo" in p[0][1]
         and all(b == "" for _s, _d, b in p) and c == 0, f"{p}")
RESPUESTAS.append("guardar")
p, c = c_cerrar()
nueva = [x for x in database.obtener_pacientes()
         if x["nombre"] == "Carla Nueva"]
chequear_cierre("6b. SÍ crea el paciente nuevo y guarda lo demás bajo él",
         len(nueva) == 1 and c == 1 and AVISOS == []
         and (database.get_antecedentes(nueva[0]["id"]) or {})
         .get("pat_familiares") == "Familiar de Carla", f"{nueva} {AVISOS}")
c_limpiar()

# paciente nuevo SIN nombre: no se puede crear; avisa y no cierra
app.nuevo_paciente()
app.update()
c_escribir(app.entries["nombre"], "")
c_escribir(app.entries["peso"], "70")
RESPUESTAS.append("guardar")
p, c = c_cerrar()
chequear_cierre("6c. paciente nuevo sin nombre: marcado, no se crea y no se cierra",
         [b for s, _d, b in p if s == "Paciente"]
         == ["falta el nombre del paciente"]
         and c == 0
         and not [x for x in database.obtener_pacientes()
                  if x.get("peso") == "70" and not x.get("nombre")], f"{p} {c}")
app.nuevo_paciente()
app.update()

# ---------------------------------------------------------------- 7) dueño
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
c_escribir_antro(app.entries_antro["fecha"], "08/12/2026")
c_escribir_antro(app.entries_antro["peso"], "63")
app._asignar_paciente_activo(pac_b, "seguimiento")   # cambia de paciente
app.update()
p, c = c_cerrar()
item = [x for x in p if x[0] == "Antropometría"]
chequear_cierre("7a. impedancia escrita con Ana y cambio a Beto: la pregunta "
         "nombra a Ana",
         len(item) == 1 and "paciente" in item[0][1]
         and "Ana García" in item[0][1] and "Beto" not in item[0][1]
         and c == 0, f"{p}")
RESPUESTAS.append("guardar")
c_cerrar()
de_a = [r for r in database.obtener_antropometria()
        if r["paciente_id"] == pid_a and r["peso"] == "63"]
de_b = [r for r in database.obtener_antropometria()
        if r["paciente_id"] == pid_b]
print("   [7b] de_a:", [tuple(r) for r in de_a], "de_b:", [tuple(r) for r in de_b])
chequear_cierre("7b. se guarda bajo Ana (su dueña), nunca bajo Beto",
         len(de_a) == 1 and de_b == [], f"{de_a} {de_b}")

# lo escrito DESPUÉS del cambio de paciente es del paciente nuevo
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
c_escribir_antro(app.entries_antro["fecha"], "08/12/2026")
c_escribir_antro(app.entries_antro["peso"], "64")
app._asignar_paciente_activo(pac_b, "seguimiento")
app.update()
c_escribir_antro(app.entries_antro["peso"], "81")       # sigue escribiendo en Beto
RESPUESTAS.append("guardar")
c_cerrar()
chequear_cierre("7c. si sigue escribiendo con el paciente nuevo, es de él",
         not [r for r in database.obtener_antropometria()
              if r["paciente_id"] == pid_a and r["peso"] in ("64", "81")]
         and len([r for r in database.obtener_antropometria()
                  if r["paciente_id"] == pid_b and r["peso"] == "81"]) == 1)

# perfil ISAK escrito con Ana: se guarda bajo Ana
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
c_escribir_isak(app.entries_isak["triceps_1"], "11")
app._asignar_paciente_activo(pac_b, "seguimiento")
app.update()
RESPUESTAS.append("guardar")
c_cerrar()
isak_a = database.obtener_perfil_isak(pid_a)
chequear_cierre("7d. perfil ISAK escrito con Ana: se guarda bajo Ana y no bajo Beto",
         len(isak_a) >= 1
         and json.loads(isak_a[0]["datos"])["triceps_1"] == "11"
         and not [x for x in database.obtener_perfil_isak(pid_b)
                  if json.loads(x["datos"]).get("triceps_1") == "11"])

# ---------------------------------------------------------------- 8) falsos positivos
app.nuevo_paciente()
app.update()
app.entries["nombre"].insert(0, "ana gar")
app._al_escribir()
app.update()
chequear_cierre("8a. (preparación) el autocompletado encuentra a Ana",
         len(app._sugerencias) == 1
         and app._sugerencias[0]["id"] == pid_a, f"{app._sugerencias}")
def c_elegir_paciente(accion):
    """Responde la pregunta «¿Qué deseas hacer con este paciente?»."""
    _elegir = nd.DialogoAccion._elegir
    hechas = []

    def tarea():
        abiertos = [w for w in app.winfo_children()
                    if isinstance(w, nd.DialogoAccion)]
        if abiertos and not hechas:
            hechas.append(1)
            _elegir(abiertos[0], accion)
        elif not hechas:
            app.after(120, tarea)
    app.after(120, tarea)
    try:
        app.lista_popup.selection_set(0)
        app._clic_sugerencia()
    finally:
        pass
    app.update()
    return bool(hechas)


chequear_cierre("8b0. (preparación) la pregunta EDICIÓN / SEGUIMIENTO se respondió",
         c_elegir_paciente("seguimiento"))
app.update()
p, c = c_cerrar()
chequear_cierre("8b. buscar con el nombre y elegir a Ana en SEGUIMIENTO no cuenta "
         "como ficha sin guardar (crearía un paciente duplicado)",
         p == [] and c == 1 and app.id_paciente_antro == pid_a
         and len([x for x in database.obtener_pacientes()
                  if x["nombre"] == "Ana García"]) == 1, f"{p} {c}")

# y con la pregunta CANCELADA (la app también escribió el nombre ahí)
app.nuevo_paciente()
app.update()
app.entries["nombre"].insert(0, "ana")
app._al_escribir()
app.update()
c_elegir_paciente(None)
app.update()
p, c = c_cerrar()
chequear_cierre("8b1. ...y si la pregunta se cancela, tampoco",
         p == [] and c == 1, f"{p} {c}")

# mismo caso por la tabla de pacientes (el nombre escrito queda en la ficha)
app.nuevo_paciente()
app.update()
app.entries["nombre"].insert(0, "beto")
app._iniciar_seguimiento(pac_b)
app.update()
p, c = c_cerrar()
chequear_cierre("8b2. escribir un nombre para buscar y abrir a Beto por la tabla "
         "en SEGUIMIENTO: sin cambios",
         p == [] and c == 1, f"{p} {c}")

# en cambio, de verdad, una ficha nueva con datos sí cuenta
app.nuevo_paciente()
app.update()
c_escribir(app.entries["nombre"], "Paciente De Verdad")
c_escribir(app.entries["peso"], "90")
p, c = c_cerrar()
chequear_cierre("8b3. una ficha nueva escrita de verdad sí se pregunta (con su "
         "nombre) y SÍ la crea",
         secciones_preguntadas() == ["Paciente"]
         and p[0][1] == "ficha de paciente nuevo «Paciente De Verdad»"
         and c == 0, f"{p} {c}")
RESPUESTAS.append("guardar")
c_cerrar()
chequear_cierre("8b4. ...el paciente nuevo queda en la BD",
         len([x for x in database.obtener_pacientes()
              if x["nombre"] == "Paciente De Verdad"]) == 1)
app.nuevo_paciente()
app.update()

app._cargar_para_edicion(pac_a)
app.update()
for _ in range(2):
    app._asignar_paciente_activo(pac_b, "seguimiento")
    app.update()
    app._asignar_paciente_activo(pac_a, "edicion")
    app.update()
for marco in (c_at.marco, app.tab_formulas._pestana, eq.marco_canvas,
              mn.marco, sp.marco, c_rt.marco):
    app.notebook.select(marco)
    app.update()
p, c = c_cerrar()
chequear_cierre("8c. cambiar de paciente varias veces y recorrer todas las "
         "pestañas no deja nada pendiente", p == [] and c == 1, f"{p}")

c_rt._sem_cargar_paciente()
c_rt._sem_elegir_semana(2)
c_rt._sem_elegir_semana(1)
c_rt._sem_dia = "Miércoles"
c_rt._sem_pintar_ejercicios()
p, c = c_cerrar()
chequear_cierre("8d. rutina semanal cargada y solo mirada (cambiar de día y de "
         "ranura): sin cambios", p == [] and c == 1, f"{p}")

# ---------------------------------------------------------------- 9) rutina semanal
c_rt._sem_nueva()
c_rt.entrada_sem_nombre.delete(0, "end")
c_rt.entrada_sem_nombre.insert(0, "Prueba de cierre")
c_rt._sem_datos["Lunes"]["sesion"] = "Tren inferior"
c_rt._sem_datos["Lunes"]["ejercicios"].append(
    c_rt._sem_ficha_con_prescripcion({"nombre": "Sentadilla"}))
c_rt._sem_pintar_semana()
c_rt._sem_pintar_ejercicios()
p, c = c_cerrar()
item = [x for x in p if x[0] == "Rutinas"]
chequear_cierre("9a. semana diseñada en las tablas sin aplicar: pregunta",
         len(item) == 1 and "semana diseñada" in item[0][1]
         and item[0][2] == "" and c == 0, f"{p}")
RESPUESTAS.append("guardar")
c_cerrar()
filas = database.get_rutinas_paciente(pid_a)
hist = database.get_rutinas_historial(pid_a)
chequear_cierre("9b. SÍ aplica la semana al paciente (rutina activa + historial)",
         [f["nombre"] for f in filas if not f.get("descanso")]
         == ["Sentadilla"]
         and any(h["nombre_semana"] == "Prueba de cierre" for h in hist),
         f"{filas} {hist}")
chequear_cierre("9c. tras aplicar, la semana queda sin cambios pendientes",
         app._cambios_pendientes() == [])

# celda a medio editar al cerrar (sin pulsar Enter)
c_rt._sem_cargar_paciente()
app.notebook.select(c_rt.marco)
c_rt.notebook_rut.select(1)
app.update()
if not getattr(c_rt, "_sem_visible", False):
    c_rt._alternar_panel_semana()
app.update()
c_rt._sem_pintar_ejercicios()
c_rt.tree_sem_ej.selection_set("0")
app.update()
chequear_cierre("9d0. (preparación) la tabla de ejercicios está a la vista",
         bool(c_rt.tree_sem_ej.bbox("0", "peso")), f"{c_rt.tree_sem_ej.bbox('0', 'peso')}")
caja = c_rt.tree_sem_ej.bbox("0", "peso")


class _E:
    # al centro de la columna: en el borde identify_column da la anterior
    x = caja[0] + caja[2] // 2


c_rt._sem_editar_celda_evento(_E())
app.update()
c_rt._sem_editor.delete(0, "end")
c_rt._sem_editor.insert(0, "100 kg")
p = app._cambios_pendientes()
chequear_cierre("9d. celda abierta al cerrar (sin pulsar Enter): su edición cuenta",
         len(p) == 1 and p[0].seccion == "Rutinas"
         and c_rt._sem_datos["Lunes"]["ejercicios"][0].get("peso") == "100 kg",
         f"{[(x.seccion, x.detalle) for x in p]}")
RESPUESTAS.append("guardar")
c_cerrar()
chequear_cierre("9e. ...y se aplica al paciente",
         [f["peso"] for f in database.get_rutinas_paciente(pid_a)
          if not f.get("descanso")] == ["100 kg"])

# mesociclo: varias ranuras con ejercicios → se aplica como mesociclo
c_rt._sem_cargar_paciente()
c_rt._sem_armar_desde_1rm(modo="peso", deload=False)
p = app._cambios_pendientes()
n_hist_antes = len(database.get_rutinas_historial(pid_a))
RESPUESTAS.append("guardar")
c_cerrar()
n_hist = len(database.get_rutinas_historial(pid_a))
chequear_cierre("9f. armar el mesociclo y cerrar: pregunta «mesociclo de 4 "
         "semanas» y SÍ deja las 4 en el historial",
         len(p) == 1 and "mesociclo de 4 semanas" in p[0].detalle
         and n_hist - n_hist_antes == 4, f"{[x.detalle for x in p]} {n_hist - n_hist_antes}")
chequear_cierre("9g. tras aplicar el mesociclo nada queda pendiente",
         app._cambios_pendientes() == [])

# GUARDAR en la biblioteca deja la semana sin cambios pendientes
c_rt._sem_cargar_paciente()
c_rt.entrada_sem_nombre.insert(0, "Biblio ")
c_rt._sem_guardar()
p = app._cambios_pendientes()
chequear_cierre("9h. GUARDAR la semana en la biblioteca la deja sin cambios "
         "pendientes", not [x for x in p if x.seccion == "Rutinas"], f"{p}")

# ranuras vaciadas por completo: no se aplican solas (borraría la rutina)
c_rt._sem_cargar_paciente()
c_rt._sem_definir_datos(c_rt._sem_semana_vacia())
p = app._cambios_pendientes()
RESPUESTAS.append("guardar")
p2, c = c_cerrar()
chequear_cierre("9i. ranuras vaciadas del todo: marcadas, NO se cierra y la rutina "
         "del paciente sigue intacta",
         len(p) == 1 and p[0].seccion == "Rutinas" and "ranuras" in p[0].bloqueo()
         and c == 0
         and len([f for f in database.get_rutinas_paciente(pid_a)
                  if not f.get("descanso")]) > 0, f"{p} {c}")
RESPUESTAS.append("descartar")
c_cerrar()
c_rt._sem_cargar_paciente()

# lo diseñado con Ana activa y luego cambio de paciente sin aplicar: se
# aplica a Ana, no al que esté activo al cerrar
c_rt._sem_nueva()
c_rt.entrada_sem_nombre.delete(0, "end")
c_rt.entrada_sem_nombre.insert(0, "Semana de Ana")
c_rt._sem_datos["Martes"]["sesion"] = "Fuerza"
c_rt._sem_datos["Martes"]["ejercicios"].append(
    c_rt._sem_ficha_con_prescripcion({"nombre": "Peso muerto"}))
app._asignar_paciente_activo(pac_b, "seguimiento")   # cambia de paciente
app.update()
p, c = c_cerrar()
item = [x for x in p if x[0] == "Rutinas"]
chequear_cierre("9j. semana diseñada con Ana y cambio a Beto: la pregunta "
         "nombra a Ana", len(item) == 1 and "Ana García" in item[0][1]
         and "Beto" not in item[0][1] and c == 0, f"{p} {c}")
RESPUESTAS.append("guardar")
c_cerrar()
nombres_a = [f["nombre"] for f in database.get_rutinas_paciente(pid_a)
             if not f.get("descanso")]
nombres_b = [f["nombre"] for f in database.get_rutinas_paciente(pid_b)
             if not f.get("descanso")]
chequear_cierre("9k. se aplica a Ana (su dueña) y no a Beto",
         nombres_a == ["Peso muerto"] and nombres_b == [],
         f"{nombres_a} {nombres_b}")
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
c_rt._sem_cargar_paciente()

# ---------------------------------------------------------------- 10) calentamiento
# La selección del paciente con la lógica de estiramientos (pedido del
# autor: «permite seleccionar los ejercicios de la rutina de calentamiento
# y los colocas en una tabla propios del paciente los cuales son los que
# se guardan y se imprimen como en la logica de estiramiento»): se elige
# del catálogo, va a la tabla del paciente y se guarda al momento —igual
# que estiramientos, ya no deja nada pendiente al cerrar— y solo eso se
# imprime.
import calentamiento_print  # noqa: E402

c_sub_calent = c_rt.notebook_rut.nametowidget(c_rt.notebook_rut.tabs()[0])
c_botones_calent = {}


def _c_botones_calent(widget):
    for hijo in widget.winfo_children():
        if isinstance(hijo, (tk.Button, ttk.Button)):
            c_botones_calent[str(hijo.cget("text"))] = hijo
        _c_botones_calent(hijo)


def c_elegir_calent(num):
    """Elige en la lista del catálogo el ejercicio con ese número."""
    idx = next(i for i, f in enumerate(c_rt.calent_catalogo)
               if str(f["num"]) == str(num))
    c_rt.calent_combo.current(idx)
    c_rt._al_seleccionar_calent()


def c_filas_calent():
    """Renglones de la tabla del calentamiento del paciente."""
    return [c_rt.calent_tree.item(i, "values")
            for i in c_rt.calent_tree.get_children()]


_c_botones_calent(c_sub_calent)
chequear_cierre(
    "10a. calentamiento: filtro de zona, lista con el catálogo y la tabla "
    "del paciente (#, Ejercicio, Zona, Duración)",
    list(c_rt.calent_zona_combo["values"])
    == ["Todos", "Movilidad", "Activación", "Activación neural"]
    and len(c_rt.calent_combo["values"]) == len(c_rt.calent_items) == 11
    and [c_rt.calent_tree.heading(c, "text")
         for c in c_rt.calent_tree["columns"]]
    == ["#", "Ejercicio", "Zona", "Duración"],
    f"{list(c_rt.calent_zona_combo['values'])} {c_rt.calent_tree['columns']}")
chequear_cierre(
    "10b. calentamiento: botones Quitar, Vaciar, IMPRIMIR, GUARDAR PDF y "
    "+ AÑADIR; sin el GUARDAR ni la caja de orden de antes",
    all(nombre in c_botones_calent for nombre in (
        "Quitar seleccionado", "Vaciar selección",
        "IMPRIMIR CALENTAMIENTO", "GUARDAR PDF", "+ AÑADIR CALENTAMIENTO"))
    and "GUARDAR" not in c_botones_calent
    and not hasattr(c_rt, "calent_orden_var"),
    f"{list(c_botones_calent)}")

# el filtro de zona deja en la lista solo los de esa zona (en el catálogo
# la zona está escrita con acento: «activación»)
c_rt.calent_zona_var.set("Activación")
c_rt._al_cambiar_zona_calent()
chequear_cierre(
    "10c. calentamiento: el filtro de zona deja en la lista solo los de esa zona",
    [str(f["num"]) for f in c_rt.calent_catalogo]
    == [str(f["num"]) for f in c_rt.calent_items
        if str(f.get("zona")).lower().startswith("activaci")]
    and 0 < len(c_rt.calent_catalogo) < len(c_rt.calent_items),
    f"{c_rt.calent_combo['values']}")
c_rt.calent_zona_var.set("Todos")
c_rt._al_cambiar_zona_calent()

# sin paciente: añadir e imprimir solo avisan
c_rt._paciente_actual = lambda: None
try:
    AVISOS.clear()
    c_rt._anadir_calent()
    c_rt._imprimir_calent()
    c_avisos_sin = [args[1] for _n, args in AVISOS]
finally:
    del c_rt._paciente_actual
chequear_cierre(
    "10d. calentamiento: sin paciente, añadir e imprimir solo avisan",
    len(c_avisos_sin) == 2
    and database.get_calentamiento_seleccion(pid_a) == [],
    f"{c_avisos_sin}")

# alta con Ana: primero el ÚLTIMO del catálogo y después el primero, para
# ver que manda el orden en que se añaden y no el del catálogo
c_pri = str(c_rt.calent_items[0]["num"])
c_ult = str(c_rt.calent_items[-1]["num"])
c_dur_ult = str(c_rt.calent_items[-1]["duracion"])
c_ter = str(c_rt.calent_items[1]["num"])
c_elegir_calent(c_ult)
chequear_cierre(
    "10e. calentamiento: al elegir un ejercicio queda seleccionada su "
    "duración sugerida",
    str(c_rt.calent_actual["num"]) == c_ult
    and c_rt.calent_dur_var.get() == c_dur_ult,
    f"{c_rt.calent_dur_var.get()}")
c_rt._anadir_calent()
c_elegir_calent(c_pri)
c_rt.calent_dur_var.set("60 s")
c_rt._anadir_calent()
c_sel_a = database.get_calentamiento_seleccion(pid_a)
chequear_cierre(
    "10f. + AÑADIR guarda al momento bajo el paciente activo, en el orden "
    "en que se añaden, y la tabla los muestra",
    [(str(f["num"]), f["duracion"]) for f in c_sel_a]
    == [(c_ult, c_dur_ult), (c_pri, "60 s")]
    and [str(f["id_seleccion"]) for f in c_sel_a]
    == list(c_rt.calent_tree.get_children())
    and [fila[0] for fila in c_filas_calent()] == ["1", "2"]
    and c_filas_calent()[0][1] == c_rt.calent_items[-1]["nombre"]
    and c_filas_calent()[0][3] == c_dur_ult
    and c_rt.calent_lbl_total.cget("text") == "2 ejercicios",
    f"{[(f['num'], f['duracion']) for f in c_sel_a]} {c_filas_calent()}")

AVISOS.clear()
c_rt._anadir_calent()
chequear_cierre(
    "10g. un ejercicio no se añade dos veces",
    len(AVISOS) == 1
    and len(database.get_calentamiento_seleccion(pid_a)) == 2,
    f"{[args[1] for _n, args in AVISOS]}")

p, c = c_cerrar()
chequear_cierre(
    "10h. el calentamiento se guarda en cada acción (como estiramientos): "
    "al cerrar no queda nada pendiente", p == [] and c == 1, f"{p} {c}")

# cada paciente tiene su tabla
app._asignar_paciente_activo(pac_b, "seguimiento")
app.update()
chequear_cierre(
    "10i. cada paciente tiene su tabla: Beto empieza vacío",
    c_filas_calent() == []
    and c_rt.calent_lbl_total.cget("text") == "0 ejercicios",
    f"{c_filas_calent()}")
c_elegir_calent(c_ter)
c_rt._anadir_calent()
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
chequear_cierre(
    "10j. lo añadido con Beto queda bajo Beto y Ana conserva lo suyo",
    [str(f["num"]) for f in database.get_calentamiento_seleccion(pid_b)]
    == [c_ter]
    and [(str(f["num"]), f["duracion"])
         for f in database.get_calentamiento_seleccion(pid_a)]
    == [(c_ult, c_dur_ult), (c_pri, "60 s")]
    and [fila[1] for fila in c_filas_calent()]
    == [c_rt.calent_items[-1]["nombre"], c_rt.calent_items[0]["nombre"]],
    f"{c_filas_calent()}")

# plan y PDF: solo lo seleccionado, en el orden de la tabla
c_plan = c_rt._plan_calentamiento()
chequear_cierre(
    "10k. el plan trae solo lo seleccionado, en el orden de la tabla, con "
    "la ficha del catálogo (descripción e ilustración)",
    [(f["orden"], str(f["num"]), f["duracion"]) for f in c_plan]
    == [(1, c_ult, c_dur_ult), (2, c_pri, "60 s")]
    and all(f["descripcion"] and f["imagen"] for f in c_plan),
    f"{[(f['orden'], f['num'], f['duracion']) for f in c_plan]}")

c_abiertos_calent = []
c_abrir_calent = calentamiento_print.abrir_para_imprimir
c_ruta_calent = calentamiento_print.ruta_temporal_pdf
c_pdf_calent = TMP / "humo_calentamiento.pdf"


def c_imprimir_calent_capturado(guardar=False):
    """IMPRIMIR (o GUARDAR PDF con guardar=True) con el visor interceptado:
    anota la ruta y no lo abre."""
    c_abiertos_calent.clear()
    calentamiento_print.abrir_para_imprimir = c_abiertos_calent.append
    calentamiento_print.ruta_temporal_pdf = (
        lambda nombre: str(c_pdf_calent))
    AVISOS.clear()
    try:
        c_rt._imprimir_calent(guardar=guardar)
    finally:
        calentamiento_print.abrir_para_imprimir = c_abrir_calent
        calentamiento_print.ruta_temporal_pdf = c_ruta_calent


c_imprimir_calent_capturado()
chequear_cierre(
    "10l. IMPRIMIR genera el PDF del calentamiento y lo manda a abrir",
    c_pdf_calent.is_file() and c_pdf_calent.stat().st_size > 10000
    and c_abiertos_calent == [str(c_pdf_calent)] and AVISOS == [],
    f"{c_abiertos_calent} {AVISOS}")

# GUARDAR PDF (pedido del autor: «en calentamiento guardar pdf guarda los
# seleccionados»): el mismo PDF, escrito donde elija el usuario; y si
# cancela el diálogo no se guarda nada
import tkinter.filedialog as c_filedialog  # noqa: E402

c_dialogo_guardar = c_filedialog.asksaveasfilename
c_elegida = []
c_filedialog.asksaveasfilename = lambda **k: c_elegida[-1]
try:
    c_pdf_guardado = TMP / "humo_calentamiento_guardado.pdf"
    if c_pdf_guardado.exists():
        c_pdf_guardado.unlink()
    c_elegida.append(str(c_pdf_guardado))
    c_imprimir_calent_capturado(guardar=True)
    # el texto sin espacios: los nombres pueden partirse en el renglón
    c_texto_pdf = "".join("".join(
        pagina.extract_text()
        for pagina in PdfReader(str(c_pdf_guardado)).pages
    ).split())
    c_nombres = ["".join(str(f["nombre"]).split()) for f in c_rt.calent_items]
    chequear_cierre(
        "10l1. GUARDAR PDF guarda, donde elija el usuario, un PDF que trae "
        "solo los ejercicios seleccionados",
        c_pdf_guardado.is_file() and c_pdf_guardado.stat().st_size > 10000
        and c_abiertos_calent == [str(c_pdf_guardado)] and AVISOS == []
        and c_nombres[-1] in c_texto_pdf      # añadido por Ana
        and c_nombres[0] in c_texto_pdf       # añadido por Ana
        and c_nombres[1] not in c_texto_pdf,  # solo lo tiene Beto
        f"{c_abiertos_calent} {AVISOS} {c_rt.calent_lbl_total.cget('text')}")
    c_elegida.append("")   # se cancela el diálogo Guardar como
    c_imprimir_calent_capturado(guardar=True)
    chequear_cierre(
        "10l2. ...y cancelar el diálogo Guardar como no guarda nada ni abre nada",
        c_abiertos_calent == [] and AVISOS == [],
        f"{c_abiertos_calent} {AVISOS}")
finally:
    c_filedialog.asksaveasfilename = c_dialogo_guardar

# quitar: se borra y la tabla se renumera
c_rt.calent_tree.selection_set(c_rt.calent_tree.get_children()[0])
c_rt._quitar_calent()
chequear_cierre(
    "10m. Quitar seleccionado lo borra y la tabla se renumera",
    [str(f["num"]) for f in database.get_calentamiento_seleccion(pid_a)]
    == [c_pri]
    and [fila[0] for fila in c_filas_calent()] == ["1"]
    and c_rt.calent_lbl_total.cget("text") == "1 ejercicio",
    f"{c_filas_calent()}")

# vaciar: pregunta; con NO no se borra nada y con SÍ se vacía
c_ask = messagebox.askyesno
try:
    messagebox.askyesno = lambda *a, **k: False
    c_rt._vaciar_calent()
    c_queda = len(database.get_calentamiento_seleccion(pid_a))
    messagebox.askyesno = lambda *a, **k: True
    c_rt._vaciar_calent()
finally:
    messagebox.askyesno = c_ask
chequear_cierre(
    "10n. Vaciar selección pregunta: con NO no se borra nada y con SÍ se vacía",
    c_queda == 1 and database.get_calentamiento_seleccion(pid_a) == []
    and c_filas_calent() == []
    and c_rt.calent_lbl_total.cget("text") == "0 ejercicios",
    f"{c_queda} {c_filas_calent()}")

c_imprimir_calent_capturado()
chequear_cierre(
    "10o. con la tabla vacía IMPRIMIR avisa y no genera PDF",
    len(AVISOS) == 1 and "seleccionados" in AVISOS[0][1][1]
    and c_abiertos_calent == [],
    f"{[args[1] for _n, args in AVISOS]} {c_abiertos_calent}")

# conversión: quien ya tenía orden o duración ajustados (modelo viejo:
# catálogo completo con ajustes) conserva su rutina completa
pid_c = database.guardar_paciente({"nombre": "Carla Ruiz", "peso": "70"})
database.guardar_calentamiento_item(pid_c, c_ult, 1, "30 s")
database.guardar_calentamiento_item(pid_c, c_pri, 9, "60 s")
app._asignar_paciente_activo(database.obtener_paciente(pid_c), "seguimiento")
app.update()
c_sel_c = database.get_calentamiento_seleccion(pid_c)
c_orden_c = [str(f["num"]) for f in c_sel_c]
c_dur_c = {str(f["num"]): f["duracion"] for f in c_sel_c}
# el orden que imprimía el modelo viejo: el ajustado si lo había, si no el
# del catálogo, y a igual orden gana el número menor
c_ajuste_viejo_c = {c_ult: 1, c_pri: 9}
c_orden_viejo_c = [
    num for _orden, num in sorted(
        (c_ajuste_viejo_c.get(str(f["num"]), int(f["orden"])), str(f["num"]))
        for f in c_rt.calent_items
    )
]
chequear_cierre(
    "10p. quien ya tenía orden o duración ajustados conserva su rutina "
    "completa al convertirse a la selección",
    len(c_sel_c) == len(c_rt.calent_items) and c_orden_c == c_orden_viejo_c
    and c_orden_c[0] == c_ult
    and c_dur_c[c_ult] == "30 s" and c_dur_c[c_pri] == "60 s"
    and all(c_dur_c[str(f["num"])] == f["duracion"]
            for f in c_rt.calent_items
            if str(f["num"]) not in (c_ult, c_pri))
    and database.get_calentamiento_paciente(pid_c) == {},
    f"{[(f['num'], f['duracion']) for f in c_sel_c]}")

# ...y tras vaciar, los ajustes viejos no vuelven a convertirse
try:
    messagebox.askyesno = lambda *a, **k: True
    c_rt._vaciar_calent()
finally:
    messagebox.askyesno = c_ask
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
app._asignar_paciente_activo(database.obtener_paciente(pid_c), "seguimiento")
app.update()
chequear_cierre(
    "10q. tras vaciar la selección, los ajustes viejos no vuelven a convertirse",
    database.get_calentamiento_seleccion(pid_c) == [] and c_filas_calent() == [],
    f"{c_filas_calent()}")

# ventana chica (900x600): los botones del calentamiento siguen visibles
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
c_pestana_antes = app.notebook.select()
c_sub_antes = c_rt._subpestana_actual()
c_rt.notebook_rut.select(0)
app.notebook.select(c_rt.marco)
app.geometry("900x600+40+40")
app.update_idletasks()
app.update()
chequear_cierre(
    "10r. calentamiento: con ventana de 900x600 los 5 botones SIGUEN "
    "visibles y dentro de la ventana",
    all(c_botones_calent[nombre].winfo_ismapped()
        and c_botones_calent[nombre].winfo_height() >= 20
        and c_botones_calent[nombre].winfo_rooty()
        + c_botones_calent[nombre].winfo_height()
        <= app.winfo_rooty() + app.winfo_height()
        and c_botones_calent[nombre].winfo_rootx()
        + c_botones_calent[nombre].winfo_width()
        <= app.winfo_rootx() + app.winfo_width()
        for nombre in c_botones_calent),
    [(nombre, c_botones_calent[nombre].winfo_ismapped(),
      c_botones_calent[nombre].winfo_rooty()
      + c_botones_calent[nombre].winfo_height() - app.winfo_rooty(),
      c_botones_calent[nombre].winfo_rootx()
      + c_botones_calent[nombre].winfo_width() - app.winfo_rootx())
     for nombre in c_botones_calent])
app.geometry("960x800+40+40")
c_rt.notebook_rut.select(c_sub_antes)
app.notebook.select(c_pestana_antes)
app.update()
c_rt._sem_cargar_paciente()

# ---------------------------------------------------------------- 11) menús
biblio = {"tiempos": ["Desayuno", "Comida"],
          "dias": {"Martes": {"platillos": {"0": "Avena", "1": ""},
                              "alimentos": {"0": [{"subgrupo_idx": 2,
                                                   "eq_cantidad": 2,
                                                   "alimento": "Avena"}]}}}}
id_biblio = database.guardar_menu_guardado(
    "Menú biblioteca", 1500, json.dumps(biblio, ensure_ascii=False))
mn._cargar_menu_guardado(
    m={"id_menu_guardado": id_biblio, "nombre": "Menú biblioteca",
       "detalle": json.dumps(biblio, ensure_ascii=False)},
    confirmar=False)
p = app._cambios_pendientes()
chequear_cierre("11a. menú de la biblioteca cargado en la semana: pendiente hasta "
         "pulsar CARGAR MENÚ", [x.seccion for x in p] == ["Menús"], f"{p}")
for dia in mn.dia_buttons:
    mn._cambiar_dia(dia)
app.update()
p = app._cambios_pendientes()
chequear_cierre("11b. recorrer los 7 días del menú cargado no añade cambios falsos",
         [x.seccion for x in p] == ["Menús"], f"{p}")
RESPUESTAS.append("guardar")
c_cerrar()
chequear_cierre("11c. SÍ guarda el menú de la semana",
         "Avena" in (database.get_menu(pid_a) or {}).get("detalle", "")
         and app._cambios_pendientes() == [])

# menú antiguo con platillo combinado «A + B» y renglones sin subgrupo:
# abrirlo y cambiar de día no es un cambio
viejo = {"tiempos": ["Desayuno"],
         "dias": {dia: {"platillos": {}, "alimentos": {}} for dia in DIAS_SEMANA}}
viejo["dias"]["Miércoles"] = {
    "platillos": {"0": "Café de olla + Huevos revueltos"},
    "alimentos": {"0": [{"alimento": "Café de olla", "eq_cantidad": 1,
                         "subgrupo_idx": None},
                        {"alimento": "Huevos revueltos", "eq_cantidad": 1,
                         "subgrupo_idx": None}]},
}
database.guardar_menu(pid_b, json.dumps(viejo, ensure_ascii=False))
app._asignar_paciente_activo(pac_b, "seguimiento")
app.update()
mn._cambiar_dia("Miércoles")
app.update()
mn.sincronizar_distribucion()
app.update()
p = app._cambios_pendientes()
chequear_cierre("11d. menú antiguo con platillo combinado: abrirlo y cambiar de día "
         "no cuenta como cambio", not [x for x in p if x.seccion == "Menús"], f"{p}")

# ---------------------------------------------------------------- 12) equivalentes
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()
for dia in ("Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo",
            "Lunes"):
    eq._cambiar_dia(dia)
app.update()
p = app._cambios_pendientes()
chequear_cierre("12a. recorrer los 7 días de Equivalentes no cuenta como cambio",
         not [x for x in p if x.seccion == "Equivalentes"], f"{p}")
eq.tomar_de_formulas(silencioso=True)
eq.tee_var.set("2500")
eq.peso_var.set("70")
p = app._cambios_pendientes()
chequear_cierre("12b. TEE y peso (los copia TOMAR DE FÓRMULAS al entrar en la "
         "pestaña) no son cambio del usuario",
         not [x for x in p if x.seccion == "Equivalentes"], f"{p}")
eq.dist_vars[0][0].set("3")
p = app._cambios_pendientes()
chequear_cierre("12c. una celda del día visible (sin cambiar de día) sí cuenta",
         [x.seccion for x in p] == ["Equivalentes"], f"{p}")
RESPUESTAS.append("guardar")
c_cerrar()
chequear_cierre("12d. SÍ guarda el plan y queda limpio",
         len(database.get_equivalentes(pid_a)) >= 2
         and app._cambios_pendientes() == [])

# ---------------------------------------------------------------- 13) botones
c_at.habitos["nopat_tabaco"].set("A diario")
c_at.guardar()
chequear_cierre("13a. GUARDAR de Antecedentes deja el formulario sin cambios",
         app._cambios_pendientes() == [], f"{app._cambios_pendientes()}")
c_at.limpiar()
chequear_cierre("13b. LIMPIAR de Antecedentes no cuenta como cambio pendiente "
         "(no debe borrar lo guardado)",
         app._cambios_pendientes() == [], f"{app._cambios_pendientes()}")
sp.seleccion.append({"paciente_id": pid_a, "id_suplemento": 2,
                     "nombre": "Cafeína",
                     "momento": "Antes del entrenamiento",
                     "dosis": "200 mg", "notas": ""})
sp.dosis_var.set("999")
sp.notas_var.set("borrador")
p = app._cambios_pendientes()
chequear_cierre("13c. suplementos: un suplemento añadido sin GUARDAR cuenta; "
         "dosis y notas del panel de alta (sin añadir) no",
         [x.seccion for x in p] == ["Suplementos"], f"{p}")
sp.guardar()
chequear_cierre("13d. GUARDAR de Suplementos deja la selección sin cambios",
         app._cambios_pendientes() == [], f"{app._cambios_pendientes()}")

# ---------------------------------------------------------------- 14) diálogo real
chequear_cierre("14a. la ✕ de la ventana llama a _al_cerrar",
         "_al_cerrar" in app.protocol("WM_DELETE_WINDOW"),
         app.protocol("WM_DELETE_WINDOW"))


def c_dialogo_real(respuesta):
    """Cierra con el diálogo de verdad y pulsa un botón (o lo cierra con
    su ✕). Devuelve (medidas y textos del diálogo, se cerró la app)."""
    camb = cambios.preguntar
    cambios.preguntar = PREGUNTAR_REAL
    visto = []
    CERRADOS.clear()

    def tarea():
        dialogos = [w for w in app.winfo_children()
                    if isinstance(w, tk.Toplevel)
                    and w.title() == "Cambios sin guardar"
                    and w.winfo_exists()]
        if not dialogos or dialogos[0].winfo_height() < 50:
            app.after(120, tarea)
            return
        d = dialogos[0]
        app.update()
        x, y = d.winfo_rootx(), d.winfo_rooty()
        visto.append((d.winfo_width(), d.winfo_height(), x, y, [
            w.cget("text") for w in c_descendientes(d)
            if isinstance(w, (tk.Label, tk.Button))], [
            (str(w.cget("state")), w.winfo_width()) for w in c_descendientes(d)
            if isinstance(w, tk.Button)]))
        if respuesta is None:
            # la ✕ de la ventana: lo que Windows manda al protocolo
            d.tk.call(d.protocol("WM_DELETE_WINDOW"))
        else:
            botones = [w for w in c_descendientes(d) if isinstance(w, tk.Button)]
            (botones[0] if respuesta == "guardar"
             else botones[1]).invoke()
    app.after(250, tarea)
    app._al_cerrar()
    app.update()
    cambios.preguntar = camb
    return visto[0] if visto else None, len(CERRADOS)


c_escribir(c_at.textos["pat_personales"], "Con diálogo real")
visto, c = c_dialogo_real(None)
chequear_cierre("14b. diálogo real: se muestra con título, lista y los dos botones",
         visto is not None and visto[4][:2] == ["CAMBIOS SIN GUARDAR",
         "Antes de cerrar: estos cambios todavía no están guardados."]
         and visto[4][2].startswith("•  Antecedentes · formulario con cambios")
         and visto[5] == [("normal", visto[5][0][1]), ("normal", visto[5][1][1])]
         and visto[4][-2:] == ["SÍ, GUARDAR", "NO, SALIR SIN GUARDAR"]
         and 420 <= visto[0] <= 600 and 200 <= visto[1] <= 420, f"{visto}")
chequear_cierre("14c. diálogo real: su ✕ (o Escape) vuelve a la app sin cerrar "
         "y sin guardar",
         c == 0 and (database.get_antecedentes(pid_a) or {}).get(
             "pat_personales", "") != "Con diálogo real", f"{c}")
visto, c = c_dialogo_real("descartar")
chequear_cierre("14d. diálogo real · NO: cierra y no guarda",
         c == 1 and (database.get_antecedentes(pid_a) or {}).get(
             "pat_personales", "") != "Con diálogo real", f"{c}")
c_escribir(c_at.textos["pat_personales"], "Con diálogo real SÍ")
visto, c = c_dialogo_real("guardar")
chequear_cierre("14e. diálogo real · SÍ: guarda y cierra",
         c == 1 and (database.get_antecedentes(pid_a) or {}).get(
             "pat_personales") == "Con diálogo real SÍ"
         and app._cambios_pendientes() == [], f"{c} {AVISOS}")

# con un cambio bloqueado: lo marca, SÍ sigue disponible y explica que no
# se cerrará
app._limpiar(app.entries_antro)
app._dueno_impedancia = None
c_escribir_antro(app.entries_antro["peso"], "70")
c_escribir(c_at.textos["pat_personales"], "mixto")
visto, c = c_dialogo_real(None)
chequear_cierre("14f. diálogo real con un cambio bloqueado: lo marca con ⚠ y su "
         "motivo, SÍ sigue disponible y avisa que no se cerrará",
         visto is not None
         and any("⚠" in t and "falta la fecha de la impedancia" in t
                 for t in visto[4])
         and any("NO se cerrará" in t for t in visto[4])
         and visto[5][0][0] == "normal", f"{visto}")
# con TODO bloqueado: SÍ deshabilitado (antes se quita el cambio que se
# pudo guardar en el paso anterior, para que solo quede lo bloqueado)
RESPUESTAS.clear()
c_at._escribir({})
c_at._foto = c_at._estado()
app._limpiar(app.entries_antro)
app._dueno_impedancia = None
c_escribir_antro(app.entries_antro["peso"], "71")
visto, c = c_dialogo_real(None)
chequear_cierre("14g. diálogo real con todo bloqueado: SÍ deshabilitado y dice "
         "que vuelva a la app",
         visto is not None and visto[5][0][0] == "disabled"
         and any("vuelve a la aplicación" in t for t in visto[4]), f"{visto}")
app._limpiar(app.entries_antro)
app._dueno_impedancia = None
c_at._escribir({})
c_at._foto = c_at._estado()

# ---------------------------------------------------------------- 15) si falla algo
# una pestaña que no se puede revisar no deja cerrar en silencio: se avisa
_origen_rt = c_rt.cambios_pendientes
c_rt.cambios_pendientes = lambda: (_ for _ in ()).throw(RuntimeError("fallo de prueba"))
RESPUESTAS.append("descartar")
p, c = c_cerrar()
chequear_cierre("15a. si una pestaña no se puede revisar, aparece en la pregunta "
         "(bloqueada) en vez de cerrarse sin avisar",
         len(p) == 1 and p[0][0] == "RutinasTab"
         and p[0][1] == "no se pudo revisar la pestaña"
         and "fallo de prueba" in p[0][2] and c == 1, f"{p} {c}")
c_rt.cambios_pendientes = _origen_rt

# y si falla la propia pregunta, la app no queda sin poder cerrarse
for responde, esperado in ((True, 1), (False, 0)):
    CERRADOS.clear()
    _ask = messagebox.askyesno
    _preg = cambios.preguntar
    try:
        messagebox.askyesno = lambda *a, **k: responde
        cambios.preguntar = lambda parent, pend: (_ for _ in ()).throw(
            RuntimeError("fallo de la pregunta"))
        c_escribir(c_at.textos["pat_personales"], "x")
        app._al_cerrar()
        app.update()
    finally:
        messagebox.askyesno = _ask
        cambios.preguntar = _preg
    chequear_cierre(f"15b. si falla la pregunta al cerrar: pregunta si cerrar de "
             f"todas formas y hace lo que se responde ({responde})",
             len(CERRADOS) == esperado and app._cambios_pendientes() != [],
             f"{CERRADOS}")
c_at._escribir({})
c_at._foto = c_at._estado()

# ---------------------------------------------------------------- 16) GUARDAR PDF de la rutina
# (pedido del autor: «en guardar pdf de rutina guarda los creados tablas
# descripcion o ambos»): los menús de GUARDAR PDF (el de la rutina del
# paciente y el de la rutina semanal) guardan, donde elija el usuario, un
# PDF con lo de la opción elegida —tabla semanal, descripciones de
# ejercicios o ambas—, con cada ejercicio descrito una sola vez aunque la
# rutina lo repita otro día.
database.delete_rutinas_paciente(pid_a)
c_ej_guardar = database.get_rutinas_ejercicios("espalda")[0]
for c_dia_guardar in ("Lunes", "Miércoles"):
    database.insert_rutina_paciente({
        "paciente_id": pid_a, "dia": c_dia_guardar, "grupo": "espalda",
        "num": c_ej_guardar["num"], "nombre": c_ej_guardar["nombre"],
        "equipo": c_ej_guardar.get("equipo"), "series": "3",
        "repeticiones": "5", "descanso_rep": "", "descanso_series": "120",
        "peso": "", "notas": "Peso muerto",
    })
app._asignar_paciente_activo(pac_a, "seguimiento")
app.update()

c_pedir_guardar_rut = rutina_print.pedir_guardar_pdf
c_abrir_rut = rutina_print.abrir_para_imprimir
c_guardados_rut = []
c_elegida_rut = [""]
rutina_print.abrir_para_imprimir = c_guardados_rut.append
rutina_print.pedir_guardar_pdf = (
    lambda prefijo, nombre, parent=None: c_elegida_rut[0])
def c_guardar_opciones(menu, etiqueta):
    """Elige una por una las opciones de un menú de GUARDAR PDF (como al
    elegirlas con el ratón) y devuelve lo que trae cada PDF guardado."""
    resultados = {}
    for opcion, modo in enumerate(("tabla", "descripcion", "todo")):
        pdf = TMP / f"humo_rutina_guardada_{etiqueta}_{modo}.pdf"
        if pdf.exists():
            pdf.unlink()
        c_elegida_rut[0] = str(pdf)
        c_guardados_rut.clear()
        AVISOS.clear()
        menu.invoke(opcion)
        app.update()
        texto = ""
        dibujos = 0
        if pdf.is_file():
            for pagina in PdfReader(str(pdf)).pages:
                texto += " " + pagina.extract_text() + " "
                if pagina.get_contents() is not None:
                    # solo los trazos de imagen («/Nombre Do»): contar " Do" a
                    # secas también cuenta el texto de una descripción que
                    # traiga esas letras (p. ej. «…inferior; Dominadas…»)
                    dibujos += len(re.findall(
                        rb"/\S+\s+Do\b", pagina.get_contents().get_data()))
        texto = " ".join(texto.split())
        resultados[modo] = {
            "guardado": pdf.is_file(),
            "abierto": list(c_guardados_rut) == [str(pdf)],
            "avisos": len(AVISOS),
            "plan": "PLAN SEMANAL" in texto,
            "lunes": "LUNES" in texto,
            "miercoles": "MIÉRCOLES" in texto,
            "dibujos": dibujos,   # ilustraciones de ejercicios + el membrete
        }
    return resultados


c_resultados_rut = {}
c_resultados_sem = {}
try:
    c_resultados_rut = c_guardar_opciones(c_rt.menu_guardar_rutina, "rutina")
    # la semana del paciente, cargada en la tabla de la rutina semanal
    c_rt._sem_cargar_paciente()
    app.update()
    c_resultados_sem = c_guardar_opciones(c_rt.menu_sem_guardar, "semanal")
finally:
    rutina_print.abrir_para_imprimir = c_abrir_rut
    rutina_print.pedir_guardar_pdf = c_pedir_guardar_rut

c_base_rut = c_resultados_rut["tabla"]["dibujos"]   # lo que pinta el membrete
chequear_cierre(
    "16a. GUARDAR PDF de la rutina ofrece las tres opciones: tabla semanal, "
    "descripciones o ambas",
    [c_rt.menu_guardar_rutina.entrycget(i, "label") for i in range(3)]
    == ["Tabla semanal", "Descripciones de ejercicios",
        "Tabla + descripciones (todo)"],
    [c_rt.menu_guardar_rutina.entrycget(i, "label") for i in range(3)])
chequear_cierre(
    "16b. ...«Tabla semanal» guarda el plan y las tablas de los días, sin descripciones",
    c_resultados_rut["tabla"]["guardado"] and c_resultados_rut["tabla"]["abierto"]
    and c_resultados_rut["tabla"]["avisos"] == 0
    and c_resultados_rut["tabla"]["plan"]
    and c_resultados_rut["tabla"]["lunes"] and c_resultados_rut["tabla"]["miercoles"]
    and c_resultados_rut["tabla"]["dibujos"] == c_base_rut,
    f"{c_resultados_rut['tabla']}")
chequear_cierre(
    "16c. ...«Descripciones de ejercicios» guarda solo las descripciones, "
    "y el ejercicio repetido dos días una sola vez",
    c_resultados_rut["descripcion"]["guardado"]
    and c_resultados_rut["descripcion"]["abierto"]
    and c_resultados_rut["descripcion"]["avisos"] == 0
    and not c_resultados_rut["descripcion"]["plan"]
    and c_resultados_rut["descripcion"]["lunes"]
    and not c_resultados_rut["descripcion"]["miercoles"]
    and c_resultados_rut["descripcion"]["dibujos"] == c_base_rut + 1,
    f"{c_resultados_rut['descripcion']}")
chequear_cierre(
    "16d. ...«Tabla + descripciones (todo)» guarda ambas cosas",
    c_resultados_rut["todo"]["guardado"] and c_resultados_rut["todo"]["abierto"]
    and c_resultados_rut["todo"]["avisos"] == 0
    and c_resultados_rut["todo"]["plan"]
    and c_resultados_rut["todo"]["lunes"] and c_resultados_rut["todo"]["miercoles"]
    and c_resultados_rut["todo"]["dibujos"] == c_base_rut + 1,
    f"{c_resultados_rut['todo']}")
# lo mismo en la rutina semanal
chequear_cierre(
    "16e. El menú de GUARDAR PDF de la rutina semanal ofrece las mismas "
    "tres opciones",
    [c_rt.menu_sem_guardar.entrycget(i, "label") for i in range(3)]
    == ["Tabla semanal", "Descripciones de ejercicios",
        "Tabla + descripciones (todo)"],
    [c_rt.menu_sem_guardar.entrycget(i, "label") for i in range(3)])
chequear_cierre(
    "16f. Rutina semanal: «Tabla semanal» guarda el plan y las tablas de "
    "los días, sin descripciones",
    c_resultados_sem["tabla"]["guardado"] and c_resultados_sem["tabla"]["abierto"]
    and c_resultados_sem["tabla"]["avisos"] == 0
    and c_resultados_sem["tabla"]["plan"]
    and c_resultados_sem["tabla"]["lunes"] and c_resultados_sem["tabla"]["miercoles"]
    and c_resultados_sem["tabla"]["dibujos"] == c_base_rut,
    f"{c_resultados_sem['tabla']}")
chequear_cierre(
    "16g. Rutina semanal: «Descripciones de ejercicios» guarda solo las "
    "descripciones, y el ejercicio repetido dos días una sola vez",
    c_resultados_sem["descripcion"]["guardado"]
    and c_resultados_sem["descripcion"]["abierto"]
    and c_resultados_sem["descripcion"]["avisos"] == 0
    and not c_resultados_sem["descripcion"]["plan"]
    and c_resultados_sem["descripcion"]["lunes"]
    and not c_resultados_sem["descripcion"]["miercoles"]
    and c_resultados_sem["descripcion"]["dibujos"] == c_base_rut + 1,
    f"{c_resultados_sem['descripcion']}")
chequear_cierre(
    "16h. Rutina semanal: «Tabla + descripciones (todo)» guarda ambas cosas",
    c_resultados_sem["todo"]["guardado"] and c_resultados_sem["todo"]["abierto"]
    and c_resultados_sem["todo"]["avisos"] == 0
    and c_resultados_sem["todo"]["plan"]
    and c_resultados_sem["todo"]["lunes"] and c_resultados_sem["todo"]["miercoles"]
    and c_resultados_sem["todo"]["dibujos"] == c_base_rut + 1,
    f"{c_resultados_sem['todo']}")

# ---------------------------------------------------------------- 17) GUARDAR PDF del estiramiento
# (pedido del autor: «revisa si guardar pdf en estiramiento guarda los
# ejercicios seleccionados»): el botón GUARDAR PDF de la pestaña
# Estiramiento guarda, donde elija el usuario, un PDF con SOLO los
# estiramientos de la tabla del paciente —en su orden, con el momento y la
# duración elegidos— y ninguno más del catálogo. Sin paciente o sin
# selección solo avisa, y cancelar el diálogo no guarda nada.
import estiramientos_print  # noqa: E402

c_sub_est = c_rt.notebook_rut.nametowidget(c_rt.notebook_rut.tabs()[2])
c_botones_est = {}


def _c_botones_est(widget):
    for hijo in widget.winfo_children():
        if isinstance(hijo, (tk.Button, ttk.Button)):
            c_botones_est[str(hijo.cget("text"))] = hijo
        _c_botones_est(hijo)


def c_anadir_est(numero, momento, duracion):
    """Como el usuario: elige el estiramiento en la lista, el momento y la
    duración y pulsa + AÑADIR ESTIRAMIENTO."""
    idx = next(i for i, f in enumerate(c_rt.est_catalogo)
               if int(f["numero"]) == numero)
    c_rt.est_combo.current(idx)
    c_rt._al_seleccionar_est()
    c_rt.est_momento_var.set(momento)
    c_rt.est_duracion_var.set(duracion)
    AVISOS.clear()
    c_botones_est["+ AÑADIR ESTIRAMIENTO"].invoke()


def c_filas_est():
    """Renglones de la tabla de estiramientos del paciente."""
    return [c_rt.est_tree.item(i, "values")
            for i in c_rt.est_tree.get_children()]


def c_leer_pdf_est(pdf):
    """(resumen, detalle, dibujos) de un PDF de estiramientos: los textos
    sin espacios (los nombres se parten en el renglón) y las imágenes que
    pinta (ilustraciones + el logo del membrete)."""
    paginas = PdfReader(str(pdf)).pages
    texto = " ".join(" ".join(p.extract_text() for p in paginas).split())
    i = texto.find("ESTIRAMIENTOS SELECCIONADOS")
    j = texto.find("DETALLE Y FORMA DE REALIZACIÓN")
    dibujos = 0
    for pagina in paginas:
        if pagina.get_contents() is not None:
            dibujos += len(re.findall(
                rb"/\S+\s+Do\b", pagina.get_contents().get_data()))
    return "".join(texto[i:j].split()), "".join(texto[j:].split()), dibujos


_c_botones_est(c_sub_est)
database.delete_estiramientos_paciente(pid_a)
database.delete_estiramientos_paciente(pid_b)
c_rt.est_grupo_var.set("Todos")
c_rt._cargar_catalogo_est()
c_ficha_est = {int(f["numero"]): f for f in c_rt.est_catalogo}
# los nombres tal como salen en el texto del PDF
c_letras_est = ["".join(f["nombre"].split()) for f in c_rt.est_catalogo]
c_num_est = {int(f["numero"]): n for f, n in zip(c_rt.est_catalogo, c_letras_est)}


def c_en_resumen_est(resumen):
    """Nombres del catálogo que salen en el resumen del PDF, en el orden en
    que aparecen (la tabla del PDF va en el orden de la tabla del paciente)."""
    return sorted((n for n in c_letras_est if n in resumen), key=resumen.index)

chequear_cierre(
    "17a. estiramiento: botones Quitar, Vaciar, IMPRIMIR, GUARDAR PDF y "
    "+ AÑADIR, y la lista con el catálogo entero",
    all(nombre in c_botones_est for nombre in (
        "Quitar seleccionado", "Vaciar selección", "IMPRIMIR ESTIRAMIENTOS",
        "GUARDAR PDF", "+ AÑADIR ESTIRAMIENTO"))
    and len(c_rt.est_catalogo) == len(database.get_estiramientos()) > 5,
    f"{list(c_botones_est)} {len(c_rt.est_catalogo)}")

# el visor no se abre; el diálogo Guardar como devuelve la ruta que diga la
# prueba (vacía = se cancela) y anota el nombre que sugirió
c_abrir_est = estiramientos_print.abrir_para_imprimir
c_abiertos_est = []
c_ruta_est = [""]
c_sugerido_est = []


def c_dialogo_est(**kwargs):
    c_sugerido_est.append(kwargs.get("initialfile"))
    return c_ruta_est[0]


def c_guardar_est():
    """Pulsa el botón GUARDAR PDF de verdad: (avisos, nombres sugeridos,
    rutas que se mandaron abrir)."""
    c_abiertos_est.clear()
    c_sugerido_est.clear()
    AVISOS.clear()
    estiramientos_print.abrir_para_imprimir = c_abiertos_est.append
    try:
        c_botones_est["GUARDAR PDF"].invoke()
        app.update()
    finally:
        estiramientos_print.abrir_para_imprimir = c_abrir_est
    return ([args[1] for _n, args in AVISOS], list(c_sugerido_est),
            list(c_abiertos_est))


c_pdf_est = TMP / "humo_estiramientos_guardado.pdf"


def c_borrar_pdf_est():
    if c_pdf_est.exists():
        c_pdf_est.unlink()


c_dialogo_real_est = c_filedialog.asksaveasfilename
c_filedialog.asksaveasfilename = c_dialogo_est
try:
    # sin paciente: GUARDAR PDF solo avisa
    c_rt._paciente_actual = lambda: None
    try:
        c_borrar_pdf_est()
        c_ruta_est[0] = str(c_pdf_est)
        c_avisos_est, c_sugeridos_est, c_abiertos_17 = c_guardar_est()
    finally:
        del c_rt._paciente_actual
    c_quedo_est = c_pdf_est.exists()
    chequear_cierre(
        "17b. estiramiento: sin paciente, GUARDAR PDF solo avisa (no abre "
        "el diálogo ni guarda nada)",
        c_avisos_est == ["Selecciona un paciente antes de imprimir."]
        and c_sugeridos_est == [] and c_abiertos_17 == [] and not c_quedo_est,
        f"{c_avisos_est} {c_sugeridos_est} {c_abiertos_17} {c_quedo_est}")

    # con paciente y sin selección: solo avisa
    app._asignar_paciente_activo(pac_b, "seguimiento")
    app.update()
    c_borrar_pdf_est()
    c_ruta_est[0] = str(c_pdf_est)
    c_avisos_est, c_sugeridos_est, c_abiertos_17 = c_guardar_est()
    c_quedo_est = c_pdf_est.exists()
    chequear_cierre(
        "17c. estiramiento: con el paciente sin selección, GUARDAR PDF solo "
        "avisa (no abre el diálogo ni guarda nada)",
        c_filas_est() == []
        and c_avisos_est == ["No hay estiramientos seleccionados para imprimir."]
        and c_sugeridos_est == [] and c_abiertos_17 == [] and not c_quedo_est,
        f"{c_filas_est()} {c_avisos_est} {c_sugeridos_est} {c_abiertos_17}")

    # Ana elige tres (11, 2 y 5, en ese orden) por el camino real
    app._asignar_paciente_activo(pac_a, "seguimiento")
    app.update()
    c_elige_a = [(11, 1, 4), (2, 6, 0), (5, 0, 3)]   # (número, momento, duración)
    for c_num, c_m, c_d in c_elige_a:
        c_anadir_est(c_num, rutinas_tab.MOMENTOS[c_m], rutinas_tab.DURACIONES[c_d])
    c_nombres_a = [c_num_est[n] for n, _m, _d in c_elige_a]
    chequear_cierre(
        "17d. estiramiento: lo añadido va a la tabla del paciente, en orden, "
        "con su momento y su duración",
        [(fila[0], fila[2], fila[3]) for fila in c_filas_est()]
        == [(c_ficha_est[n]["nombre"], rutinas_tab.MOMENTOS[m], rutinas_tab.DURACIONES[d])
            for n, m, d in c_elige_a]
        and c_rt.est_lbl_total.cget("text") == "3 estiramientos"
        and len(database.get_estiramientos_paciente(pid_a)) == 3,
        f"{c_filas_est()}")

    c_borrar_pdf_est()
    c_ruta_est[0] = str(c_pdf_est)
    c_avisos_est, c_sugeridos_est, c_abiertos_17 = c_guardar_est()
    c_resumen_est, c_detalle_est, c_dibujos_est = c_leer_pdf_est(c_pdf_est)
    chequear_cierre(
        "17e. estiramiento: GUARDAR PDF guarda, donde elija el usuario, un "
        "PDF que trae SOLO los estiramientos seleccionados (resumen y "
        "detalle de cada uno, con su momento, su duración y su ilustración)",
        c_pdf_est.is_file() and c_pdf_est.stat().st_size > 10000
        and c_abiertos_17 == [str(c_pdf_est)] and c_avisos_est == []
        and c_sugeridos_est
        == [estiramientos_print.nombre_pdf("Estiramientos", pac_a["nombre"])]
        and c_sugeridos_est[0].startswith("Estiramientos_Ana")
        and c_sugeridos_est[0].endswith(".pdf")
        # en el resumen salen esos tres, en el orden de la tabla, y ningún otro
        and c_en_resumen_est(c_resumen_est) == c_nombres_a
        # en el detalle cada uno sale una vez y ninguno más del catálogo
        and [c_detalle_est.count(n) for n in c_letras_est]
        == [1 if n in c_nombres_a else 0 for n in c_letras_est]
        and all("".join(rutinas_tab.MOMENTOS[m].split()) in c_resumen_est
                and "".join(rutinas_tab.DURACIONES[d].split()) in c_resumen_est
                for _n, m, d in c_elige_a)
        # el membrete pinta lo mismo que en la rutina (c_base_rut, bloque 16)
        and c_dibujos_est == c_base_rut + 3,
        f"{c_avisos_est} {c_sugeridos_est} {c_abiertos_17} {c_dibujos_est} "
        f"{c_en_resumen_est(c_resumen_est)} "
        f"{[(i, c_detalle_est.count(x)) for i, x in enumerate(c_letras_est, 1) if c_detalle_est.count(x)]}")

    # cancelar el diálogo: no se guarda nada nuevo ni se abre nada
    c_antes_est = sorted(p.name for p in TMP.iterdir())
    c_ruta_est[0] = ""
    c_avisos_est, _c_sug, c_abiertos_17 = c_guardar_est()
    chequear_cierre(
        "17f. estiramiento: ...y cancelar el diálogo Guardar como no guarda "
        "nada ni abre nada",
        c_abiertos_17 == [] and c_avisos_est == []
        and sorted(p.name for p in TMP.iterdir()) == c_antes_est,
        f"{c_abiertos_17} {c_avisos_est}")

    # se quita uno de la tabla y el PDF ya no lo trae
    c_rt.est_tree.selection_set(c_rt.est_tree.get_children()[0])
    c_botones_est["Quitar seleccionado"].invoke()
    c_borrar_pdf_est()
    c_ruta_est[0] = str(c_pdf_est)
    c_avisos_est, _c_sug, c_abiertos_17 = c_guardar_est()
    c_resumen_est, c_detalle_est, c_dibujos_est = c_leer_pdf_est(c_pdf_est)
    chequear_cierre(
        "17g. estiramiento: tras Quitar uno de la tabla, el PDF ya no lo trae",
        len(c_filas_est()) == 2
        and c_en_resumen_est(c_resumen_est) == c_nombres_a[1:]
        and [c_detalle_est.count(n) for n in c_letras_est]
        == [1 if n in c_nombres_a[1:] else 0 for n in c_letras_est]
        and c_dibujos_est == c_base_rut + 2
        and c_abiertos_17 == [str(c_pdf_est)] and c_avisos_est == [],
        f"{c_filas_est()} {c_en_resumen_est(c_resumen_est)} "
        f"{c_dibujos_est} {c_avisos_est}")

    # cada paciente guarda lo suyo
    app._asignar_paciente_activo(pac_b, "seguimiento")
    app.update()
    c_anadir_est(17, rutinas_tab.MOMENTOS[6], rutinas_tab.DURACIONES[2])
    c_borrar_pdf_est()
    c_ruta_est[0] = str(c_pdf_est)
    c_avisos_est, c_sugeridos_est, c_abiertos_17 = c_guardar_est()
    c_resumen_est, c_detalle_est, c_dibujos_est = c_leer_pdf_est(c_pdf_est)
    chequear_cierre(
        "17h. estiramiento: cada paciente guarda lo suyo —el PDF de Beto "
        "trae solo su selección y ninguno de Ana",
        [fila[0] for fila in c_filas_est()] == [c_ficha_est[17]["nombre"]]
        and c_en_resumen_est(c_resumen_est) == [c_num_est[17]]
        and [c_detalle_est.count(n) for n in c_letras_est]
        == [1 if n == c_num_est[17] else 0 for n in c_letras_est]
        and c_dibujos_est == c_base_rut + 1
        and c_sugeridos_est[0].startswith("Estiramientos_Beto")
        and c_abiertos_17 == [str(c_pdf_est)] and c_avisos_est == [],
        f"{c_filas_est()} {c_sugeridos_est} "
        f"{c_en_resumen_est(c_resumen_est)} {c_dibujos_est}")
finally:
    c_filedialog.asksaveasfilename = c_dialogo_real_est

# IMPRIMIR ESTIRAMIENTOS: el mismo PDF, en la carpeta de reportes (que aquí
# se dirige a la carpeta temporal de la prueba)
c_ruta_temp_est = estiramientos_print.ruta_temporal_pdf
c_pdf_imprimir_est = TMP / "humo_estiramientos_imprimir.pdf"
try:
    if c_pdf_imprimir_est.exists():
        c_pdf_imprimir_est.unlink()
    estiramientos_print.ruta_temporal_pdf = lambda nombre: str(c_pdf_imprimir_est)
    c_abiertos_est.clear()
    AVISOS.clear()
    estiramientos_print.abrir_para_imprimir = c_abiertos_est.append
    try:
        c_botones_est["IMPRIMIR ESTIRAMIENTOS"].invoke()
        app.update()
    finally:
        estiramientos_print.abrir_para_imprimir = c_abrir_est
finally:
    estiramientos_print.ruta_temporal_pdf = c_ruta_temp_est
c_resumen_est, _c_det, c_dibujos_est = c_leer_pdf_est(c_pdf_imprimir_est)
chequear_cierre(
    "17i. estiramiento: IMPRIMIR ESTIRAMIENTOS genera el mismo PDF (solo lo "
    "seleccionado) y lo manda a abrir",
    c_pdf_imprimir_est.is_file() and c_pdf_imprimir_est.stat().st_size > 10000
    and c_abiertos_est == [str(c_pdf_imprimir_est)] and AVISOS == []
    and c_en_resumen_est(c_resumen_est) == [c_num_est[17]]
    and c_dibujos_est == c_base_rut + 1,
    f"{c_abiertos_est} {AVISOS} {c_dibujos_est}")

# ---------------------------------------------------------------- 18) Etiquetas legibles
# (pedido del autor: «arregla las etiquetas»): en la caja de datos del
# paciente de TODOS los PDF las etiquetas (Nombre, Edad…) van en blanco
# sobre la columna oscura —antes eran gris oscuro y no se leían—; el
# renglón TOTAL de equivalentes va oscuro sobre su fondo claro —antes era
# blanco—; y las etiquetas de las filas claras de antropometría siguen
# oscuras, como deben.
import antropometria_print  # noqa: E402
import equivalentes_print  # noqa: E402
import suplementos_print  # noqa: E402


def c_color_de_texto(pdf, texto):
    """Color de relleno (r, g, b) con que se imprime un texto en el PDF la
    primera vez que sale; None si el texto no está."""
    for pagina in PdfReader(str(pdf)).pages:
        if pagina.get_contents() is None:
            continue
        datos = pagina.get_contents().get_data()
        for hallazgo in re.finditer(
                rb"\(" + re.escape(texto.encode()) + rb"\)\s*Tj", datos):
            previos = re.findall(rb"([\d.]+) ([\d.]+) ([\d.]+) rg",
                                 datos[:hallazgo.start()])
            if previos:
                return tuple(round(float(v), 3) for v in previos[-1])
    return None


def c_es_color(color, referencia):
    return (color is not None
            and all(abs(a - b) < 0.01 for a, b in zip(color, referencia)))


c_blanco, c_gris = (1.0, 1.0, 1.0), (0.267, 0.267, 0.267)
c_etiquetas = {}
for c_pdf_nombre, c_pdf_etiqueta in (
    ("rutina", TMP / "humo_rutina_guardada_rutina_todo.pdf"),   # bloque 16
    ("calentamiento", c_pdf_calent),                            # bloque 10
    ("estiramiento", c_pdf_imprimir_est),                       # bloque 17
):
    c_etiquetas[c_pdf_nombre] = (
        c_color_de_texto(c_pdf_etiqueta, "Nombre:"),
        c_color_de_texto(c_pdf_etiqueta, "Edad:"))
chequear_cierre(
    "18a. rutina, calentamiento y estiramiento: las etiquetas de la caja "
    "de datos del paciente se imprimen en blanco (se leen sobre lo oscuro)",
    all(c_es_color(a, c_blanco) and c_es_color(b, c_blanco)
        for a, b in c_etiquetas.values()),
    f"{c_etiquetas}")

# los demás, con datos mínimos: la caja de datos sale siempre
c_pdf_somato = TMP / "humo_etiquetas_somatotipo.pdf"
c_pdf_compo = TMP / "humo_etiquetas_componentes.pdf"
c_pdf_equiv = TMP / "humo_etiquetas_equivalentes.pdf"
c_pdf_supl = TMP / "humo_etiquetas_suplementos.pdf"
c_pdf_ante = TMP / "humo_etiquetas_antecedentes.pdf"
antropometria_print.generar_pdf_somatotipo(str(c_pdf_somato), pac_a, {
    "endo": 4.1, "meso": 5.2, "ecto": 2.3, "x": 1.2, "y": -0.5, "hwr": 1.52,
    "rama": "central", "sum3": 62.0, "xc": 55.0, "cag": 30.4, "ccg": 35.1,
    "clasificacion": "mesomorfo", "nivel_endo": "medio", "nivel_meso": "alto",
    "nivel_ecto": "bajo",
    "medidas": [("Peso corporal", "70.0"), ("Talla", "170.0")],
})
antropometria_print.generar_pdf_componentes(str(c_pdf_compo), pac_a, {
    "piel": 4.9, "adiposa": 14.2, "muscular": 31.5, "osea": 9.8,
    "residual": 9.6, "total": 70.0,
})
equivalentes_print.generar_pdf_equivalentes(str(c_pdf_equiv), pac_a, {})
suplementos_print.generar_pdf_suplementos(str(c_pdf_supl), pac_a, [])
antecedentes_print.generar_pdf_antecedentes(str(c_pdf_ante), pac_a, {})
c_etiquetas = {}
for c_pdf_etiqueta in (c_pdf_ante, c_pdf_somato, c_pdf_compo,
                       c_pdf_equiv, c_pdf_supl):
    c_etiquetas[c_pdf_etiqueta.stem] = (
        c_color_de_texto(c_pdf_etiqueta, "Nombre:"),
        c_color_de_texto(c_pdf_etiqueta, "Edad:"))
chequear_cierre(
    "18b. antecedentes, somatotipo, composición corporal, equivalentes y "
    "suplementos: las etiquetas de la caja de datos se imprimen en blanco",
    all(c_es_color(a, c_blanco) and c_es_color(b, c_blanco)
        for a, b in c_etiquetas.values()),
    f"{c_etiquetas}")
c_color_total = c_color_de_texto(c_pdf_equiv, "TOTAL")
chequear_cierre(
    "18c. equivalentes: el renglón TOTAL se imprime en oscuro y se lee "
    "sobre su fondo claro (antes era blanco y no se veía)",
    c_color_total is not None and max(c_color_total) < 0.2,
    f"{c_color_total}")
c_color_medida = c_color_de_texto(c_pdf_somato, "Peso corporal")
chequear_cierre(
    "18d. antropometría: las etiquetas de las filas claras (medidas "
    "registradas) siguen en gris oscuro",
    c_es_color(c_color_medida, c_gris),
    f"{c_color_medida}")


# restaurar avisos y la pregunta real; cerrar la app
for _nombre, _funcion in _ORIGINALES_AVISO.items():
    setattr(messagebox, _nombre, _funcion)
messagebox.askyesno = _ORIGINAL_ASK
cambios.preguntar = PREGUNTAR_REAL
tk.Tk.destroy(app)

fallos = [n for n, ok in chequeos if not ok]
print("\n=== %d/%d CHEQUEOS TODO OK ===" % (
    len(chequeos) - len(fallos), len(chequeos)))
if fallos:
    print("FALLOS:")
    for f in fallos:
        print(" -", f)
sys.exit(1 if fallos else 0)
