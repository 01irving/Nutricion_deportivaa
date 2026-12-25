# -*- coding: utf-8 -*-
"""Prueba de humo de verificación final (14 dic): RutinasTab real en BD
temporal SIN semanales guardadas (el caso de la BD de uso diario).
Y lo nuevo (17 dic; calentamiento con láminas propias y rutinas
predefinidas):
  - el catálogo de calentamiento pasa a 27 ejercicios en 5 zonas (nueva
    zona Dinámico), con descripciones respaldadas por la literatura y una
    ilustración propia por ejercicio;
  - rutinas predefinidas en calentamiento_rutinas.json, solo de gimnasio
    (el 18 dic salen las que venían del fútbol —FIFA 11+, Ayala 2017 y
    PEP— y la dinámica general): un desplegable muestra su ficha con
    miniaturas y CARGAR RUTINA las añade al paciente;
    si su selección es una rutina, el PDF la presenta con descripción y
    fuente, y cada ejercicio va entero en su página;
  - lo guardado con el catálogo anterior se muestra con los datos de ahora,
    y al convertir a quien aún tenía el modelo viejo se le dan solo los 11
    ejercicios de entonces.
Y lo nuevo (21 dic; pedido del autor: «puedes quitar los ejercicios de
calentamiento de la Fifa y sus relaciones»):
  - salen del catálogo las 7 fichas que tenían al FIFA 11+ por fuente (02
    círculos de cadera caminando, 10 plancha lateral, 16 trote suave, 21
    carrera hacia atrás, 25 zancada caminando, 26 sentadilla con elevación
    de talones y 27 salto vertical), con sus láminas: quedan 32, sin
    renumerar;
  - las 4 rutinas pierden esos ejercicios y sus descripciones se ajustan; la
    ficha 12 pierde el aviso que la comparaba con el FIFA 11+;
  - al convertir a quien aún tenía el modelo viejo le quedan 9 de los 11
    ejercicios de entonces (el 02 y el 10 ya no están).
Y lo nuevo (14 dic; pedido del autor: «quita la pestaña de ciclos y sus
relaciones dentro de rutina»):
  - Rutinas queda con 3 sub-pestañas: Calentamiento, Rutina y
    Estiramiento. Salió la pestaña Ciclos completa (bases, GENERAR,
    GUARDAR/CARGAR/ELIMINAR, APLICAR AL PACIENTE, su PDF y el documento
    ACSM) y de la rutina semanal salió todo el mesociclo: las ranuras
    Semana 1-4, APLICAR MESOCICLO, ARMAR DESDE 1RM, PROGRESIÓN, la
    casilla «Deload S4» y el submenú de rutinas del nivel;
  - database.py queda sin la tabla rutinas_ciclos ni sus cuatro
    funciones; la BD de uso diario NO se toca (los ciclos ya guardados
    siguen ahí, solo dejan de verse desde la app);
  - la rutina semanal es UNA sola semana: NUEVA, SEMANA DEL PACIENTE,
    GUARDAR, APLICAR AL PACIENTE, IMPRIMIR SEMANA, GUARDAR PDF y el
    selector con su filtro por nivel, igual que antes; al cerrar con
    una semana diseñada sin aplicar, la pregunta la aplica (una semana
    vaciada no se aplica sola);
  - el menú «🏋 1RM ▾» queda con el Nivel del paciente (ACSM 2009),
    «Pesos desde 1RM · Semana actual» y «Abrir calculadora 1RM»;
    llenan el peso de la semana con el % base del nivel y el objetivo,
    ya sin rampa semanal ni semana de descarga; al GUARDAR un 1RM se
    aplica al ejercicio en toda la semana;
  - el Objetivo (Fuerza / Hipertrofia / Resistencia) sigue decidiendo
    el % del 1RM, con su resumen corto del ACSM al lado.
Y lo nuevo (22 dic; pedido del autor: «puedes encontrar el monohidrato de
creatina birdman y poner la porcionde 5 gramos como en lista de alimentos
que es nuevo y se llama suplemento pues en este caso como no tiene energía
pues solo agregas en el conteo del tiempo de comida creatina y cuyo
equivalente son 5 gramos»):
  - grupo «Suplemento» en la lista de alimentos con «Creatina monohidratada
    (Birdman)», porción de 5 g y sin energía (_agregar_suplemento_bd.py lo
    pone en la BD y en una hoja nueva de SMAE-5.xlsx);
  - en Menús aparece siempre en la lista, se agrega al tiempo de comida con
    porción 1 = 5 g, no entra en la distribución ni en los platillos y se
    cuenta como «Creatina» (porciones y gramos) aunque el tiempo tenga un
    platillo cargado; en la impresión lleva fila propia.
Y lo nuevo (23 dic; pedido del autor: «agrega las proteinas whey de GNC
lee las etiquetas ve la porcion y sumale las calorias y las proteinas al
tiempo del comida y al día ve si tiene lactosa o es aislada» — y luego «no
solo calorias y proteinas sino que todos suma todos sus ingredientes en
una porcion»):
  - el grupo «Suplemento» trae también las 8 proteínas whey de GNC que
    cargó el autor (100% Whey en 4 sabores, AMP Gold 100% y AMP Wheybolic,
    cada una con su porción y el aviso «no aislada, con lactosa» en el
    nombre; la línea 100% Whey quedó verificada contra la etiqueta
    mexicana del envase);
  - todos sus nutrientes por porción suman al tiempo de comida y al día;
    la etiqueta del selector dice «1 porción = 33 g · 121 kcal» (o «no
    aporta energía» si no tiene), y la congruencia, la tabla del menú y
    la impresión las traen con sus porciones y gramos;
  - el desplegable de Subgrupo ya no se limita a los grupos con
    presupuesto: trae siempre los 17 subgrupos SMAE (cada uno con sus
    alimentos) y al final «Suplemento»; antes, sin distribución cargada,
    solo aparecía «Suplemento». Sin presupuesto la etiqueta dice «Sin
    equivalentes» y con distribución muestra lo disponible.
Y lo nuevo (23 dic; pedido del autor: «busca un suplemento de omega 3 basado
en pescado o de 1.6 de venta en mexico cargalo en suplemnto consulta la
pagina de GNC» y luego «Agrega los omega 3 cercanos a 2 gramos de origen de
aceite de pescado de GNC»):
  - el grupo «Suplemento» trae 5 omega 3 de pescado vendidos en GNC México
    (_agregar_omega3_gnc_bd.py, leídos de las fotos de etiqueta de
    gnc.com.mx): el DHA Xtra de Nordic Naturals fresa (2 cápsulas = 1,6 g;
    11 kcal · 1,1 g de lípidos · 0,15 g de HC · 0,27 g de proteína; 830 mg
    de omega 3 con 480 mg de DHA y 205 mg de EPA) y los cuatro Triple
    Strength Fish Oil de GNC con porción cercana a 2 g: 60 cápsulas (1,8 g;
    15 kcal), 120 cápsulas (1,9 g; 13,5 kcal), Mini 120 softgels (2,15 g;
    13,5 kcal) y Flex 60 cápsulas (2,14 g; 13,5 kcal), todos con 1,5 g de
    lípidos y 1 065 mg de omega 3 (734 de EPA · 266/267 de DHA · 65 otros);
  - todos suman su energía y sus macros al tiempo de comida y al día; la
    congruencia y las dos impresiones los traen con su porción («2
    cápsulas», «1 cápsula»…) y su nombre corto (DHA Xtra (Nordic
    Naturals), Triple Strength 60 cáps (GNC)…).
Y lo nuevo (24 dic; pedidos del autor: «verifica si incluiste las proteinas
isolated de GNC», «incluye 2 marcas más de monohidrato de creatina de venta
en Mexico» y «en el despliegue de suplemento solo es el despliegue no crear
subgrupos de proteína creatina y omega 3 eso es por que es muy grande la
lista»):
  - el despliegue del grupo «Suplemento» se abre en tres listas —Proteína ▸,
    Creatina ▸ y Omega 3 ▸— porque la completa es muy larga; «Suplemento»
    sigue siendo una sola entrada del subgrupo (no se crean subgrupos);
    elegir una lista la reabre sola con sus suplementos y arriba las otras
    dos, escribir en el campo busca en todos y volver a elegir «Suplemento»
    regresa a las listas;
  - dos marcas más de creatina monohidrato de venta en México
    (_agregar_suplemento_bd.py): GNC Pro Performance 5000 mg (porción de
    5,1 g con 5 g de creatina) y MuscleTech (5 g), ambas sin energía; en
    los conteos la de Birdman ahora se llama «Creatina Birdman»;
  - 23 proteínas aisladas que vende GNC México (_agregar_aisladas_gnc_bd.py,
    leídas de las fotos de etiqueta de gnc.com.mx; GNC no vende aisladas de
    marca propia): Isopure Zero Carb (5), Low Carb (3), Infusions (2) y
    Clear con electrolitos (2), Dymatize ISO 100 (8 sabores), Optimum
    Nutrition Gold Standard 100 % Isolate vainilla y Platinum Hydrowhey
    vainilla, y CBUM Itholate vainilla — con todos los nutrientes de su
    etiqueta, incluidas las vitaminas A y C, que ahora tienen columna en la
    hoja «Suplemento» del xlsx; quedan fuera las dos que no publican
    etiqueta propia (Gold Standard 100 % Isolate chocolate y ISO 100 dona
    glaseada).
Y lo nuevo (25 dic; pedido del autor: «creatina proteina y aomega 3 ponlos
como subgrupos en las pestañas equivalentes proteina 25 g creatina 5 g
omega 3 2 gramos ve cuantas kcal, carbohidratos, proteinas y grasas tienen
y usalo como el smae los valores que te dí son de porcion o equivalente»):
  - la pestaña Equivalentes trae 3 subgrupos más después de los 17 del
    SMAE, con el mismo uso (se reparten por tiempo, suman al total del día,
    IMPRIMIR los trae y SUGERIR no los toca): «Suplemento (Proteína 25 g)»
    con 114 kcal · 25 g de proteína · 0.7 g de lípidos · 1.9 g de HC,
    «Suplemento (Creatina 5 g)» sin energía y «Suplemento (Omega 3 2 g)»
    con 14 kcal · 1.5 g de lípidos —promedio de las etiquetas cargadas en el
    grupo «Suplemento», llevado a esa porción—; una porción es un
    equivalente;
  - los planes guardados antes de esto (17 renglones) abren con los tres en
    cero y sin contar como cambio;
  - en Menús el desplegable sigue con 17 + «Suplemento», pero cada
    suplemento cuenta para el subgrupo de su categoría: si la distribución
    le dio equivalentes a ese tiempo, la etiqueta dice lo que queda, no
    deja pasarse del presupuesto (con aviso), la congruencia lo lista como
    a los del SMAE (Falta / Completo / Sobra) y el aviso al guardar lo
    revisa; sin equivalentes distribuidos se agrega como siempre, sin
    límite; cada celda escrita en la distribución de Equivalentes queda
    registrada desde el momento (Menús e Intercambiables la ven al abrirse),
    y DISTRIBUIR ya no pierde equivalentes al repartir (1 equivalente va
    entero al tiempo de mayor porcentaje; redondeando tiempo por tiempo
    quedaba en 0 en todos);
  - Alimentos intercambiables lista los tres subgrupos con los
    suplementos de su categoría (31 proteínas, 3 creatinas y 5 omega 3);
  - IMPRIMIR y GUARDAR PDF de Menús (formato SMAE) cuentan las porciones de
    los suplementos en la gráfica TOTAL EQUIVALENTES por su subgrupo (un
    menú sin suplementos conserva la gráfica de los 17), y al cargar un menú
    cada suplemento recibe el subgrupo de su categoría.
Y lo que se sigue checando de antes:
  - % del 1RM por repeticiones (cuadro 18.8 del NSCA dentro de los
    rangos del ACSM 2009); catálogo completo en la calculadora de 1RM,
    que muestra los guardados del paciente y elimina con confirmación;
  - 12 plantillas del estudio etiquetadas por nivel y «Añadir del
    catálogo» con lista de GRUPO muscular y filtro «Filtrar nivel»;
  - impresión de la rutina: cada ejercicio descrito UNA vez; los menús
    de GUARDAR PDF (rutina y semanal) guardan la tabla, las
    descripciones o ambas; GUARDAR PDF del estiramiento solo lo
    seleccionado; etiquetas legibles en los PDF; calentamiento con
    selección del paciente; antecedentes y fórmulas predictivas.
"""
import json
import os
import re
import sys
import tempfile
import time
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
    DIAS_SEMANA, PLANTILLAS_SEMANA, SEM_NIVELES_ACSM, SEM_OBJETIVOS,
    SEM_OBJETIVOS_ACSM, _sem_pct_reps,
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


def chequear(nombre, condicion, extra=""):
    if not condicion:
        print("     <<<", extra)
    chequeos.append((nombre, bool(condicion)))
    print(("OK  " if condicion else "FALLO") + " · " + nombre)


rt = rutinas_tab.RutinasTab(App())
nb = ttk.Notebook(raiz)
rt.create(nb)
nb.pack(fill="both", expand=True)
raiz.geometry("1200x800+40+40")
raiz.update_idletasks()
raiz.update()

# 1) Sub-pestañas: Calentamiento, Rutina y Estiramiento. La pestaña
# Progresión salió hace tiempo y ahora también Ciclos (pedido del autor:
# «quita la pestaña de ciclos y sus relaciones dentro de rutina»)
nombres_sub = []
for iid in rt.notebook_rut.tabs():
    nombres_sub.append(rt.notebook_rut.tab(iid, "text").strip())
chequear("sub-pestañas: Calentamiento, Rutina y Estiramiento (sin Progresión "
         "ni Ciclos)",
         nombres_sub == ["Calentamiento", "Rutina", "Estiramiento"])
fuente = Path(rutinas_tab.__file__).read_text(encoding="utf-8")
chequear("código: sin restos del módulo de Progresión",
         "_crear_tab_progresion" not in fuente
         and "CONTENIDO_PROGRESION" not in fuente
         and "REGLAS_GENERALES_PROGRESION" not in fuente)
for _sub, _titulo in ((1, "RUTINAS"), (2, "ESTIRAMIENTOS"), (0, "RUTINAS")):
    rt.notebook_rut.select(_sub)
    raiz.update_idletasks()
    raiz.update()
    chequear(f"sub-pestaña {_sub}: el título de arriba dice {_titulo}",
             rt.titulo.cget("text") == _titulo)
# se queda en Rutina: el select(1) con que APLICAR muestra la rutina
# aplicada no debe disparar el cambio de sub-pestaña (borraría el mensaje)
rt.notebook_rut.select(1)
raiz.update_idletasks()
raiz.update()


# 1b) Lo que salió con Ciclos no está en la Rutina: ni en pantalla, ni en
# el código, ni en la base de datos temporal
def _textos_de(widget):
    """Textos de botones, etiquetas, casillas, radios y marcos del widget
    y sus hijos."""
    salida = []
    for hijo in widget.winfo_children():
        if isinstance(hijo, (tk.Button, tk.Label, tk.Checkbutton,
                             tk.Radiobutton)):
            salida.append(str(hijo.cget("text")))
        elif isinstance(hijo, (tk.LabelFrame, ttk.LabelFrame)):
            salida.append(str(hijo.cget("text")))
        salida.extend(_textos_de(hijo))
    return salida


def _entradas_menu(menu):
    """(tipo, etiqueta) de cada entrada del menú, sin los separadores."""
    salida = []
    for i in range(menu.index("end") + 1):
        if menu.type(i) != "separator":
            salida.append((menu.type(i), menu.entrycget(i, "label")))
    return salida


def _botones_de(widget, salida=None):
    """Botones del widget y sus hijos por su texto (el primero de cada
    texto): hay botones que la app crea sin guardarlos en un atributo."""
    if salida is None:
        salida = {}
    for hijo in widget.winfo_children():
        if isinstance(hijo, (tk.Button, tk.Menubutton)):
            salida.setdefault(str(hijo.cget("text")).strip(), hijo)
        _botones_de(hijo, salida)
    return salida


_fuera = ("Semana 1", "Semana 2", "Semana 3", "Semana 4", "MESOCICLO",
          "ARMAR DESDE 1RM", "Deload", "PROGRESIÓN", "Ciclos")
textos_sem = _textos_de(rt.marco_sem)
chequear("Rutina: ya no están Semana 1-4, APLICAR MESOCICLO, ARMAR DESDE "
         "1RM, Deload S4 ni PROGRESIÓN (ningún botón, etiqueta o casilla)",
         not [t for t in textos_sem if any(p in t for p in _fuera)])
chequear("Rutina: siguen NUEVA, SEMANA DEL PACIENTE, GUARDAR, APLICAR AL "
         "PACIENTE, IMPRIMIR SEMANA, GUARDAR PDF, AÑADIR y el Objetivo",
         all(any(t.strip() == n for t in textos_sem) for n in (
             "NUEVA", "⤓ SEMANA DEL PACIENTE", "💾 GUARDAR",
             "✔ APLICAR AL PACIENTE", "🖨 IMPRIMIR SEMANA", "💾 GUARDAR PDF",
             "＋ AÑADIR AL DÍA"))
         and "Objetivo:" in textos_sem
         and "🏋 1RM" in _textos_de(rt.marco))
_menu_1rm = [
    ("command", "Nivel del paciente (ACSM 2009):"),
    ("radiobutton", "Principiante"),
    ("radiobutton", "Intermedio"),
    ("radiobutton", "Avanzado"),
    ("command", "Pesos desde 1RM · Semana actual"),
    ("command", "Abrir calculadora 1RM…"),
]
chequear("menú 🏋 1RM ▾: solo el nivel del paciente, «Pesos desde 1RM · "
         "Semana actual» y la calculadora (salieron el mesociclo, la rutina "
         "del nivel y armar el mesociclo)",
         _entradas_menu(rt.menu_sem_1rm) == _menu_1rm
         and rt.menu_sem_1rm.index("end") == 7
         and rt.btn_sem_1rm.cget("text") == "🏋 1RM ▾")
rt.menu_sem_1rm.invoke(2)   # Intermedio
_nivel_menu = rt._sem_nivel_var.get()
rt.menu_sem_1rm.invoke(1)   # Principiante
chequear("menú 1RM: los niveles del menú mueven la variable del nivel",
         _nivel_menu == "Intermedio"
         and rt._sem_nivel_var.get() == "Principiante")
chequear("código: sin restos de Ciclos ni del mesociclo en rutinas_tab.py",
         all(resto not in fuente for resto in (
             "_crear_tab_ciclos", "def _cic_", "CIC_", "rutinas_ciclos",
             "_sem_aplicar_mesociclo", "_sem_armar_desde_1rm",
             "_sem_armar_mesociclo_1rm", "_sem_cargar_plantilla_mesociclo",
             "_sem_elegir_semana", "_sem_tabla_progresion",
             "_sem_abrir_progresion", "_sem_deload_var", "_sem_semanas",
             "APLICAR MESOCICLO", "ARMAR DESDE 1RM", "Deload S4")))
_bd_humo = database.get_connection()
try:
    _sin_ciclos_bd = not [r[0] for r in _bd_humo.execute(
        "SELECT name FROM sqlite_master "
        "WHERE name = 'rutinas_ciclos'").fetchall()]
finally:
    _bd_humo.close()
chequear("base de datos: ni la tabla rutinas_ciclos ni sus cuatro funciones "
         "(la BD temporal no la crea; los datos del usuario no se tocan)",
         "rutinas_ciclos" not in Path(database.__file__).read_text(
             encoding="utf-8")
         and not any(hasattr(database, n) for n in (
             "guardar_rutina_ciclo", "get_rutinas_ciclos",
             "get_rutina_ciclo", "delete_rutina_ciclo"))
         and _sin_ciclos_bd)

# 2) 1RM → pesos: % del 1RM por repeticiones (cuadro 18.8 NSCA dentro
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
_niveles = tuple(SEM_NIVELES_ACSM)
chequear("niveles ACSM: principiante 65 %, intermedio 75 % y avanzado 85 % "
         "(una sola semana: ya no hay rampa semanal ni descarga)",
         _niveles == ("Principiante", "Intermedio", "Avanzado")
         and [rutinas_tab._sem_pct_nivel(n) for n in _niveles] == [65, 75, 85]
         and all(tuple(SEM_NIVELES_ACSM[n]) == ("pct", "rir", "base")
                 for n in _niveles))
chequear("niveles ACSM: el % del 1RM queda limitado por el cuadro 18.8",
         _sem_pct_reps("10-12") == 65
         and _sem_pct_reps("10-12", "Intermedio") == 75
         and _sem_pct_reps("10-12", "Avanzado") == 75
         and _sem_pct_reps("8-12", "Avanzado") == 80
         and _sem_pct_reps("15-20", "Avanzado") == 65
         and _sem_pct_reps("al fallo") is None)
chequear("objetivo: 3 objetivos (Fuerza · Hipertrofia · Resistencia) con "
         "su prescripción por nivel, ya sin rampa ni deloading",
         SEM_OBJETIVOS == ("Fuerza", "Hipertrofia", "Resistencia")
         and tuple(SEM_OBJETIVOS_ACSM) == SEM_OBJETIVOS
         and all(set(SEM_OBJETIVOS_ACSM[o][c]) == set(_niveles)
                 and all(SEM_OBJETIVOS_ACSM[o][c][n]
                         for n in _niveles)
                 for o in SEM_OBJETIVOS
                 for c in ("pct", "carga", "base", "reps",
                           "series", "descanso", "velocidad", "frecuencia"))
         and all(SEM_OBJETIVOS_ACSM[o]["regla"]
                 and SEM_OBJETIVOS_ACSM[o]["modelos"]
                 and SEM_OBJETIVOS_ACSM[o]["resumen"]
                 for o in SEM_OBJETIVOS)
         and not {"paso", "modo", "volumen"} & set().union(
             *(set(SEM_OBJETIVOS_ACSM[o]) for o in SEM_OBJETIVOS)))
chequear("objetivo: % del 1RM por objetivo y nivel — Fuerza 65/70/85, "
         "Hipertrofia 65/75/85 y Resistencia 50/60/60",
         [SEM_OBJETIVOS_ACSM[o]["pct"] for o in SEM_OBJETIVOS]
         == [{"Principiante": 65, "Intermedio": 70, "Avanzado": 85},
             {"Principiante": 65, "Intermedio": 75, "Avanzado": 85},
             {"Principiante": 50, "Intermedio": 60, "Avanzado": 60}]
         and all(SEM_OBJETIVOS_ACSM["Hipertrofia"]["pct"][n]
                 == SEM_NIVELES_ACSM[n]["pct"] for n in _niveles))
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


def _fichas():
    """Fichas del primer día con ejercicios de la semana que se diseña."""
    return next(d for d in rt._sem_datos.values()
                if d.get("ejercicios"))["ejercicios"]


def _pesos_de(nombre):
    """Peso de cada aparición del ejercicio en la semana que se diseña."""
    clave = rutinas_tab._normalizar(nombre)
    return [e.get("peso") for d in rt._sem_datos.values()
            for e in d.get("ejercicios") or []
            if rutinas_tab._normalizar(e.get("nombre")) == clave]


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
chequear("Semana: la plantilla llega sin peso (lo escribe el usuario o el 1RM)",
         not any(e.get("peso") for d in rt._sem_datos.values()
                 for e in d["ejercicios"]))
nombre_1rm = _fichas()[0]["nombre"]
_rt_sin_1rm = {   # 1RM de un ejercicio fuera de la semana
    "ejercicio": "Ejercicio inexistente", "metodo": "x", "peso": 1,
    "rpe": None, "repeticiones": 1, "resultado": 50.0,
}

# 4) GUARDAR la semana en la biblioteca (upsert por nombre); sin paciente
# solo guarda, con paciente además se le aplica (se prueba en el bloque 8)
rt.entrada_sem_nombre.delete(0, tk.END)
rt._sem_guardar()
chequear("GUARDAR: sin nombre avisa y no guarda nada",
         "Escribe un nombre" in rt.lbl_estado.cget("text")
         and database.get_rutinas_guardadas(semanal=1) == [])
rt.entrada_sem_nombre.insert(0, "Verificación Semanal")
rt._sem_guardar()
raiz.update()
guardadas = database.get_rutinas_guardadas(semanal=1)
chequear("GUARDAR: semanal en la BD", len(guardadas) == 1)
chequear("GUARDAR: sin paciente queda en la biblioteca y lo dice la barra",
         "guardada en la biblioteca" in rt.lbl_estado.cget("text")
         and len([i for i in rt.tree_sem_selector.get_children()
                  if rt._sem_selector_map[i][0] == "guardada"]) == 1)

# 5) Pesos desde 1RM en la rutina semanal (menú «🏋 1RM ▾»): el % base del
# NIVEL y del OBJETIVO, limitado por el cuadro 18.8 del NSCA; llena la
# semana que se diseña, sobrescribe el peso que había y deja intactos los
# ejercicios sin 1RM registrado
rt._sem_nivel_var.set("Principiante")
rt._sem_objetivo_var.set("Hipertrofia")
rt.rm_sesion = {"ejercicio": nombre_1rm, "metodo": "Baechle (NSCA 2000)",
                "peso": 60.0, "rpe": None, "repeticiones": 8,
                "resultado": 100.0}
_fichas()[0]["peso"] = "50 kg"
_prescripcion_antes = [
    (e.get("series"), e.get("repeticiones"))
    for d in rt._sem_datos.values() for e in d["ejercicios"]]
rt._sem_pesos_desde_1rm()
raiz.update()
chequear("pesos desde 1RM: sobrescribe el peso que había en la semana "
         "(1RM de 100 kg → 65 kg al nivel principiante)",
         _pesos_de(nombre_1rm) and set(_pesos_de(nombre_1rm)) == {"65 kg"})
chequear("pesos desde 1RM: los ejercicios sin 1RM quedan con su peso previo",
         not any(e.get("peso") for d in rt._sem_datos.values()
                 for e in d["ejercicios"]
                 if rutinas_tab._normalizar(e.get("nombre"))
                 != rutinas_tab._normalizar(nombre_1rm)))
chequear("pesos desde 1RM: solo toca la columna Peso (series y reps iguales)",
         [(e.get("series"), e.get("repeticiones"))
          for d in rt._sem_datos.values()
          for e in d["ejercicios"]] == _prescripcion_antes)
chequear("pesos desde 1RM: la tabla del día se repinta con el peso nuevo",
         str(rt.tree_sem_ej.item(rt.tree_sem_ej.get_children()[0],
                                 "values")[6]) == "65 kg")
chequear("pesos desde 1RM: la barra de estado reporta el llenado y el nivel",
         "Pesos desde 1RM" in rt.lbl_estado.cget("text")
         and "nivel Principiante" in rt.lbl_estado.cget("text"))
_fichas()[0]["peso"] = "50 kg"
rt.menu_sem_1rm.invoke(5)   # «Pesos desde 1RM · Semana actual», del menú
raiz.update()
chequear("menú 1RM: elegir «Pesos desde 1RM · Semana actual» llena la semana",
         _fichas()[0]["peso"] == "65 kg")

# 6) Al GUARDAR un 1RM en la calculadora se aplica AL EJERCICIO en la
# semana que se diseña: el % del nivel y del objetivo en todas sus
# apariciones
rt._sem_aplicar_rm_guardado({
    "ejercicio": nombre_1rm, "metodo": "Baechle (NSCA 2000)",
    "peso": 60.0, "rpe": None, "repeticiones": 8, "resultado": 100.0,
})
raiz.update()
chequear("1RM guardado: aplicado a TODAS las apariciones en la semana "
         "(Lunes y Jueves a 65 kg)",
         len(_pesos_de(nombre_1rm)) >= 2
         and set(_pesos_de(nombre_1rm)) == {"65 kg"})
chequear("1RM guardado: la barra de estado trae el detalle (65 % para "
         "8-12 reps), sin hablar de semanas ni de descarga",
         "GUARDADO y aplicado" in rt.lbl_estado.cget("text")
         and "65 %" in rt.lbl_estado.cget("text")
         and "8-12 reps" in rt.lbl_estado.cget("text")
         and "S4 deloading" not in rt.lbl_estado.cget("text"))
rt._sem_nivel_var.set("Intermedio")
rt._sem_aplicar_rm_guardado({
    "ejercicio": nombre_1rm, "metodo": "Baechle (NSCA 2000)",
    "peso": 60.0, "rpe": None, "repeticiones": 8, "resultado": 100.0,
})
raiz.update()
chequear("1RM guardado: nivel intermedio aplica 75 %",
         set(_pesos_de(nombre_1rm)) == {"75 kg"})
rt._sem_aplicar_rm_guardado(_rt_sin_1rm)
chequear("1RM guardado: ejercicio fuera de la semana solo informa",
         "no está en la semana" in rt.lbl_estado.cget("text")
         and set(_pesos_de(nombre_1rm)) == {"75 kg"})
chequear("1RM guardado: GUARDAR dispara la aplicación desde la calculadora",
         "al_guardar(dict(datos))"
         in Path(calculadora_1rm.__file__).read_text(encoding="utf-8")
         and fuente.count("al_guardar=self._sem_aplicar_rm_guardado") == 2)
# la calculadora abierta desde la fila (sin guardar en ella): el 1RM
# calculado queda como peso recomendado de esa fila
_calcular_1rm = calculadora_1rm.abrir_dialogo_1rm
calculadora_1rm.abrir_dialogo_1rm = lambda *a, **k: {
    "ejercicio": nombre_1rm, "metodo": "1RM directo (NSCA)",
    "peso": 100.0, "rpe": None, "repeticiones": 1, "resultado": 100.0}
try:
    rt._sem_nivel_var.set("Principiante")
    rt.tree_sem_ej.selection_set("0")
    rt._sem_abrir_1rm_fila()
    raiz.update()
    _peso_fila = _fichas()[0]["peso"]
    _texto_fila = rt.lbl_estado.cget("text")
    calculadora_1rm.abrir_dialogo_1rm = lambda *a, **k: {
        "ejercicio": "Sentadilla", "metodo": "1RM directo (NSCA)",
        "peso": 120.0, "rpe": None, "repeticiones": 1, "resultado": 120.0}
    rt._sem_abrir_1rm_fila()
    raiz.update()
    _peso_otro = _fichas()[0]["peso"]
    _texto_otro = rt.lbl_estado.cget("text")
    rt._abrir_1rm()
    raiz.update()
    _texto_arriba = rt.lbl_estado.cget("text")
finally:
    calculadora_1rm.abrir_dialogo_1rm = _calcular_1rm
chequear("calculadora desde la fila: el 1RM calculado (100 kg) deja su "
         "peso recomendado en la fila (65 kg) y lo dice la barra",
         _peso_fila == "65 kg" and "1RM 100 kg × 65 %" in _texto_fila)
chequear("calculadora desde la fila: si el 1RM es de OTRO ejercicio no "
         "toca la fila (queda 65 kg) y solo lo deja activo",
         _peso_otro == "65 kg" and "1RM activo: " in _texto_otro
         and "Sentadilla" in _texto_otro)
chequear("botón 🏋 1RM de arriba: deja activo el 1RM calculado",
         "1RM activo: " in _texto_arriba
         and rt.rm_sesion["ejercicio"] == "Sentadilla")

# 7) El OBJETIVO elegido decide el % del 1RM al llenar la semana
rt.rm_sesion = {"ejercicio": nombre_1rm, "metodo": "Baechle (NSCA 2000)",
                "peso": 60.0, "rpe": None, "repeticiones": 8,
                "resultado": 100.0}
_reps_1rm = _fichas()[0]["repeticiones"]
_por_objetivo = {}
rt._sem_nivel_var.set("Intermedio")
for _objetivo in SEM_OBJETIVOS:
    rt._sem_objetivo_var.set(_objetivo)
    rt._sem_pesos_desde_1rm()
    raiz.update()
    _por_objetivo[_objetivo] = (
        _fichas()[0]["peso"], rt.lbl_estado.cget("text"))
chequear("pesos desde 1RM · objetivo: con un 1RM de 100 kg (intermedio) "
         "Fuerza carga 70 kg, Hipertrofia 75 kg y Resistencia 60 kg, y la "
         "barra nombra el objetivo",
         [v[0] for v in _por_objetivo.values()] == ["70 kg", "75 kg", "60 kg"]
         and all(f"objetivo {o}" in _por_objetivo[o][1] for o in SEM_OBJETIVOS))
# fuerza pesada: un ejercicio de 6 reps (intermedio) entra al 80-100 % del
# ACSM con Fuerza; Hipertrofia y Resistencia no cambian su regla
_fichas()[0]["repeticiones"] = "6"
_por_nivel = {}
for _objetivo in SEM_OBJETIVOS:
    rt._sem_objetivo_var.set(_objetivo)
    rt._sem_pesos_desde_1rm()
    _por_nivel[_objetivo] = (_fichas()[0]["peso"], _pesos_de(nombre_1rm)[0])
_fichas()[0]["repeticiones"] = _reps_1rm
chequear("pesos desde 1RM · fuerza pesada: en intermedio un ejercicio de 6 "
         "reps sube al 80 % con Fuerza (80 kg; 75 kg Hipertrofia y 60 kg "
         "Resistencia, cada uno con su regla)",
         _por_nivel["Fuerza"] == ("80 kg", "80 kg")
         and _por_nivel["Hipertrofia"] == ("75 kg", "75 kg")
         and _por_nivel["Resistencia"] == ("60 kg", "60 kg"))
rt._sem_nivel_var.set("Principiante")
rt._sem_objetivo_var.set("Fuerza")
_fichas()[0]["repeticiones"] = "6"
rt._sem_pesos_desde_1rm()
_principiante_6 = _fichas()[0]["peso"]
_fichas()[0]["repeticiones"] = _reps_1rm
chequear("pesos desde 1RM · fuerza pesada: en principiante manda el nivel "
         "(65 kg), aunque el ejercicio sea de 6 reps",
         _principiante_6 == "65 kg")
# el nivel intermedio se queda activo para las expectativas del bloque 9
# (base del 1RM al 75 %: 140 kg → 105 kg)
rt._sem_nivel_var.set("Intermedio")
rt._sem_objetivo_var.set("Hipertrofia")
rt._sem_pesos_desde_1rm()
raiz.update()

# 8) GUARDAR y APLICAR AL PACIENTE: la semana de las tablas pasa entera a
# la rutina del paciente (antes eran las semanas del ciclo; ahora una)
datos_pac = {c: "" for c in database.CAMPOS}
datos_pac.update({"nombre": "Paciente Prueba", "deporte": "Fisicoculturismo"})
id_pac = database.guardar_paciente(datos_pac)
rt.paciente_id = None
rt._sem_aplicar()
chequear("APLICAR sin paciente avisa y no toca ninguna BD",
         "Selecciona un paciente" in rt.lbl_estado.cget("text")
         and database.get_rutinas_historial(id_pac) == [])
rt.cargar(id_pac)
raiz.update()
rt.entrada_sem_nombre.delete(0, tk.END)
rt.entrada_sem_nombre.insert(0, "Verificación Semanal")
rt._sem_guardar()
raiz.update()
activa = database.get_rutinas_paciente(id_pac)
filas_1rm = [r["peso"] for r in activa
             if rutinas_tab._normalizar(r["nombre"])
             == rutinas_tab._normalizar(nombre_1rm)]
chequear("GUARDAR con un paciente activo: guarda en la biblioteca (sin "
         "duplicar el nombre) y además se le aplica",
         len(database.get_rutinas_guardadas(semanal=1)) == 1
         and len([r for r in activa if not r.get("descanso")]) == n_ej
         and filas_1rm == ["75 kg", "75 kg"]
         and "guardada y aplicada al paciente" in rt.lbl_estado.cget("text"))
chequear("GUARDAR con paciente: la semana queda en el historial del paciente",
         [h["nombre_semana"] for h in database.get_rutinas_historial(id_pac)]
         == ["Verificación Semanal"])
rt._sem_aplicar()
raiz.update()
historial = database.get_rutinas_historial(id_pac)
chequear("APLICAR AL PACIENTE: la semana de las tablas queda como rutina "
         "activa, con su copia en el historial, y cierra las tablas",
         [h["nombre_semana"] for h in historial]
         == ["Verificación Semanal", "Verificación Semanal"]
         and not rt._sem_visible
         and "Rutina semanal aplicada: «Verificación Semanal»."
         in rt.lbl_estado.cget("text"))
chequear("APLICAR: trae la rutina aplicada a la vista diaria",
         len([e for e in rt.rutina if not e.get("descanso")]) == n_ej)
detalle = database.get_rutina_historial(historial[0]["id_historial"])["dias"]
chequear("historial: la copia trae los 7 días con la prescripción de cada "
         "ejercicio",
         len(detalle) == 7
         and sum(len(d["ejercicios"]) for d in detalle) == n_ej)
# edición manual en las tablas: la banca pasa a 80 kg en todos sus días
for _dEdita in rt._sem_datos.values():
    for _eEdita in _dEdita["ejercicios"]:
        if (rutinas_tab._normalizar(_eEdita.get("nombre"))
                == rutinas_tab._normalizar(_fichas()[1]["nombre"])):
            _eEdita["peso"] = "80 kg"
rt.entrada_sem_nombre.delete(0, tk.END)
rt.entrada_sem_nombre.insert(0, "Segunda semana")
rt._sem_aplicar()
raiz.update()
historial = database.get_rutinas_historial(id_pac)
activa = database.get_rutinas_paciente(id_pac)
chequear("APLICAR: guarda lo editado en las tablas (80 kg) junto con los "
         "pesos desde 1RM (75 kg), y los días sin sesión como descanso",
         [h["nombre_semana"] for h in historial]
         == ["Segunda semana", "Verificación Semanal", "Verificación Semanal"]
         and [r["peso"] for r in activa if not r.get("descanso")
             and rutinas_tab._normalizar(r["nombre"])
             == rutinas_tab._normalizar(_fichas()[1]["nombre"])]
         == ["80 kg", "80 kg"]
         and [r["peso"] for r in activa if not r.get("descanso")
             and rutinas_tab._normalizar(r["nombre"])
             == rutinas_tab._normalizar(nombre_1rm)] == ["75 kg", "75 kg"]
         and sorted(r["dia"] for r in activa if r.get("descanso"))
         == ["Domingo", "Miércoles", "Sábado"],
         f"{[h['nombre_semana'] for h in historial]} · "
         f"{[(r['dia'], r['nombre'][:16], r['peso'], r.get('descanso'))
             for r in activa]}")
rt._alternar_panel_semana()   # vuelve a mostrar las tablas
rt._sem_cargar_paciente()
raiz.update()
chequear("SEMANA DEL PACIENTE: trae a las tablas la semana aplicada "
         "(ejercicios, pesos y nombre)",
         _fichas()[0]["peso"] == "75 kg" and _fichas()[1]["peso"] == "80 kg"
         and sum(len(d["ejercicios"]) for d in rt._sem_datos.values()) == n_ej
         and rt.entrada_sem_nombre.get() == "Segunda semana"
         and "Semana del paciente cargada" in rt.lbl_estado.cget("text"))

# IMPRIMIR SEMANA: el PDF de la semana tal como está en las tablas, sin
# abrirlo en pantalla (se intercepta abrir_para_imprimir)
from pypdf import PdfReader  # noqa: E402


def _texto_pdf(ruta):
    """Texto del PDF en una sola línea y con espacios sencillos."""
    return " ".join(" ".join(
        pagina.extract_text() for pagina in PdfReader(str(ruta)).pages
    ).split())


impresas_semana = []
_abrir_rut_orig = rutinas_tab.rutina_print.abrir_para_imprimir
_ruta_temp_orig = rutinas_tab.rutina_print.ruta_temporal_pdf
rutinas_tab.rutina_print.abrir_para_imprimir = (
    lambda ruta: impresas_semana.append(ruta))
rutinas_tab.rutina_print.ruta_temporal_pdf = (
    lambda nombre: str(TMP / "humo_semana.pdf"))
try:
    rt._sem_imprimir("todo")
    raiz.update()
    _abiertas = list(impresas_semana)
    pdf_semana = TMP / "humo_semana.pdf"
    texto_semana = _texto_pdf(pdf_semana) if pdf_semana.is_file() else ""
    # con la semana vacía solo avisa y no genera nada
    impresas_semana.clear()
    _datos_antes = rt._sem_datos
    rt._sem_definir_datos(rt._sem_semana_vacia())
    rt._sem_imprimir()
    _texto_vacia = rt.lbl_estado.cget("text")
    rt._sem_definir_datos(_datos_antes)
finally:
    rutinas_tab.rutina_print.abrir_para_imprimir = _abrir_rut_orig
    rutinas_tab.rutina_print.ruta_temporal_pdf = _ruta_temp_orig
rt._sem_pintar_semana()
rt._sem_pintar_ejercicios()
chequear("IMPRIMIR SEMANA: genera el PDF y lo manda a abrir",
         pdf_semana.is_file() and pdf_semana.stat().st_size > 10000
         and _abiertas == [str(pdf_semana)])
chequear("IMPRIMIR SEMANA: el PDF trae la semana tal como está en las "
         "tablas (paciente, días y los pesos de cada ejercicio)",
         "Paciente Prueba" in texto_semana
         and "LUNES" in texto_semana and "JUEVES" in texto_semana
         and texto_semana.count("75 kg") >= 2
         and texto_semana.count("80 kg") >= 2)
chequear("IMPRIMIR SEMANA: con la semana vacía solo avisa",
         "La semana está vacía" in _texto_vacia)
chequear("menú IMPRIMIR SEMANA: tabla, descripciones o ambas, y su GUARDAR "
         "PDF con las mismas tres opciones",
         _entradas_menu(rt.menu_sem_imprimir) == [
             ("command", "Tabla semanal"),
             ("command", "Descripciones de ejercicios"),
             ("command", "Tabla + descripciones (todo)"),
             ("cascade", "💾 Guardar PDF…")]
         and [m[1] for m in _entradas_menu(rt.menu_sem_guardar)]
         == ["Tabla semanal", "Descripciones de ejercicios",
             "Tabla + descripciones (todo)"])

# 9) Pesos desde 1RM con los registros de la BD del paciente
nombre_pend = _fichas()[1]["nombre"]
database.insert_uno_rm({
    "paciente_id": id_pac, "fecha": "2026-11-19",
    "ejercicio": nombre_pend, "metodo": "1RM directo (NSCA)",
    "peso": 140.0, "rpe": None, "repeticiones": 1, "resultado": 140.0,
})
rt.rm_sesion = None
rt._sem_pesos_desde_1rm()
raiz.update()
chequear("pesos desde 1RM: el registro de la BD del paciente llena su "
         "ejercicio (140 kg al 75 % para 8-12 reps → 105 kg)",
         set(_pesos_de(nombre_pend)) == {"105 kg"}
         and "2 ejercicios cargados" in rt.lbl_estado.cget("text"))
chequear("pesos desde 1RM: lo que no tiene 1RM registrado conserva el peso "
         "que tenía (75 kg el primero, vacío el resto)",
         set(_pesos_de(nombre_1rm)) == {"75 kg"}
         and not _fichas()[2]["peso"])
rt._sem_nivel_var.set("Principiante")
rt._sem_pesos_desde_1rm()
chequear("pesos desde 1RM: al cambiar el nivel se recalcula con su % "
         "(principiante: 140 kg → 90 kg)",
         set(_pesos_de(nombre_pend)) == {"90 kg"})
rt._sem_nivel_var.set("Intermedio")
rt._sem_pesos_desde_1rm()
raiz.update()
avisos = []
_showinfo_orig_9 = rutinas_tab.messagebox.showinfo
rutinas_tab.messagebox.showinfo = lambda *a, **k: avisos.append(a)
rt.rm_sesion = None
rt.paciente_id = None
_sin_1rm_antes = rt._sem_detalle_json(rt._sem_datos)
try:
    rt._sem_pesos_desde_1rm()
finally:
    rutinas_tab.messagebox.showinfo = _showinfo_orig_9
    rt.paciente_id = id_pac
chequear("pesos desde 1RM: sin ningún 1RM registrado avisa y no toca la semana",
         len(avisos) == 1
         and rt._sem_detalle_json(rt._sem_datos) == _sin_1rm_antes)

# 10) Rutinas por nivel: 12 plantillas del estudio etiquetadas (4
# principiante, 5 intermedio, 3 avanzado); el nivel del paciente ya no
# carga una rutina del nivel: solo decide el % del 1RM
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
_json_nivel = rt._sem_detalle_json(rt._sem_datos)
rt._sem_nivel_var.set("Avanzado")
raiz.update()
chequear("nivel del paciente: cambiarlo no toca la semana de las tablas "
         "(solo decide el % del 1RM) y ya no hay submenú de rutinas del nivel",
         rt._sem_detalle_json(rt._sem_datos) == _json_nivel
         and not hasattr(rt, "menu_rutinas_nivel"))
rt._sem_nivel_var.set("Intermedio")

# 10b) Filtro del selector por nivel: lista desplegable «Filtrar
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

# 10c) «Añadir del catálogo» con lista de GRUPO muscular (pedido del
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

# 10d) Eliminar rutinas guardadas con botón: del historial del paciente
# (con confirmación) y de la biblioteca (el selector también confirma)
chequear("eliminar: botón ELIMINAR DEL HISTORIAL bajo la tabla",
         hasattr(rt, "btn_sem_eliminar_historial")
         and str(rt.btn_sem_eliminar_historial.cget("text"))
         == "🗑 ELIMINAR DEL HISTORIAL")
rt._sem_eliminar_historial()
chequear("eliminar historial: sin selección avisa y no borra",
         "Elige en el historial" in rt.lbl_estado.cget("text"))
historial = database.get_rutinas_historial(id_pac)
id_sem = next(h["id_historial"] for h in historial
              if h["nombre_semana"] == "Verificación Semanal")
rt.tree_sem_historial.selection_set(str(id_sem))
_askyesno_original = rutinas_tab.messagebox.askyesno
try:
    rutinas_tab.messagebox.askyesno = lambda *a, **k: False
    rt._sem_eliminar_historial()
    chequear("eliminar historial: cancelar la confirmación conserva la rutina",
             len(database.get_rutinas_historial(id_pac)) == len(historial)
             and any(h["nombre_semana"] == "Verificación Semanal"
                     for h in database.get_rutinas_historial(id_pac)))
    rutinas_tab.messagebox.askyesno = lambda *a, **k: True
    rt._sem_eliminar_historial()
    raiz.update()
    historial_final = database.get_rutinas_historial(id_pac)
    chequear("eliminar historial: confirmada se borra de la BD (la activa intacta)",
             len(historial_final) == len(historial) - 1
             and sum(1 for h in historial_final
                     if h["nombre_semana"] == "Verificación Semanal") == 1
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

# 10e) Objetivo del paciente (ACSM 2009): selector en el panel con su
# resumen; y todo lo que queda en la Rutina cabe en la ventana de 960 px
# y en la mínima de 880 (sin ciclos las filas quedaron más cortas)
_errores_10e = []
_reportar_10e = raiz.report_callback_exception
try:
    raiz.report_callback_exception = lambda *a: _errores_10e.append(a)
    chequear("objetivo: selector en el panel (3 opciones, Hipertrofia por "
             "defecto), y ya no hay botón PROGRESIÓN ni casilla «Deload S4»",
             hasattr(rt, "combo_sem_objetivo")
             and tuple(rt.combo_sem_objetivo.cget("values")) == SEM_OBJETIVOS
             and str(rt.combo_sem_objetivo.cget("state")) == "readonly"
             and rt._sem_objetivo() == "Hipertrofia"
             and not hasattr(rt, "btn_sem_progresion")
             and not hasattr(rt, "chk_sem_deload")
             and not hasattr(rt, "_sem_deload_var"))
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
    # la Rutina cabe en la ventana de 960 px (la real de la app) y en la
    # mínima de 880: todos los botones enteros, dentro de su fila
    if not getattr(rt, "_sem_visible", False):
        rt._alternar_panel_semana()
    rt.notebook_rut.select(1)
    nb.select(rt.marco)
    raiz.deiconify()
    for _ancho in (960, 880):
        raiz.geometry(f"{_ancho}x800+0+0")
        raiz.update_idletasks()
        raiz.update()
        _bot_sem = _botones_de(rt.marco_sem)
        _mide = {}
        for _nombre in ("NUEVA", "⤓ SEMANA DEL PACIENTE", "💾 GUARDAR",
                        "✔ APLICAR AL PACIENTE", "🖨 IMPRIMIR SEMANA",
                        "💾 GUARDAR PDF", "🏋 1RM ▾", "＋ AÑADIR AL DÍA"):
            _b = _bot_sem.get(_nombre)
            _mide[_nombre] = (
                bool(_b) and _b.winfo_ismapped()
                and _b.winfo_width() >= _b.winfo_reqwidth() - 1
                and _b.winfo_rootx() >= _b.master.winfo_rootx()
                and _b.winfo_rootx() + _b.winfo_width()
                <= _b.master.winfo_rootx() + _b.master.winfo_width()
                and _b.master.winfo_rootx() + _b.master.winfo_width()
                <= rt.marco_sem.winfo_rootx() + rt.marco_sem.winfo_width())
        if _ancho == 960:
            _cabe_960 = (
                rt.lbl_sem_objetivo.winfo_ismapped()
                and rt.lbl_sem_objetivo.winfo_rootx()
                + rt.lbl_sem_objetivo.winfo_width()
                <= rt.fila_sem_objetivo.winfo_rootx()
                + rt.fila_sem_objetivo.winfo_width())
            _cabe_960_an = (
                len(rt.fila_sem_anadir.winfo_children()) == 4
                and len(rt.lbl_sem_dia.master.winfo_children()) == 4
                and all(w.winfo_ismapped()
                        for w in rt.fila_sem_anadir.winfo_children())
                and all(w.winfo_ismapped()
                        for w in rt.lbl_sem_dia.master.winfo_children())
                and max(w.winfo_rootx() + w.winfo_width()
                        for w in rt.fila_sem_anadir.winfo_children())
                <= rt.fila_sem_anadir.winfo_rootx()
                + rt.fila_sem_anadir.winfo_width()
                and max(w.winfo_rootx() + w.winfo_width()
                        for w in rt.lbl_sem_dia.master.winfo_children())
                <= rt.lbl_sem_dia.master.winfo_rootx()
                + rt.lbl_sem_dia.master.winfo_width())
        else:
            _an_880 = (
                rt.lbl_sem_anadir.winfo_manager() == ""
                and rt.combo_sem_anadir_grupo.winfo_ismapped()
                and rt.combo_sem_anadir.winfo_ismapped()
                and rt.combo_sem_anadir.winfo_width() >= 180
                and rt.btn_sem_anadir.winfo_ismapped())
            # sin el botón PROGRESIÓN la fila del Objetivo quedó más
            # corta: el resumen cabe entero hasta en la ventana mínima
            _cabe_880 = (
                rt.lbl_sem_objetivo.winfo_ismapped()
                and rt.lbl_sem_objetivo.winfo_rootx()
                + rt.lbl_sem_objetivo.winfo_width()
                <= rt.fila_sem_objetivo.winfo_rootx()
                + rt.fila_sem_objetivo.winfo_width())
            _resumen_880 = (
                "mapea" if rt.lbl_sem_objetivo.winfo_ismapped() else "oculto",
                rt.fila_sem_objetivo.winfo_width(),
                "etiqueta anadir "
                + ("oculta" if rt.lbl_sem_anadir.winfo_manager() == ""
                   else "visible"))
        chequear(f"Rutina a {_ancho} px: los 8 botones de la semana "
                 "enteros y dentro de su fila",
                 all(_mide.values()),
                 [_n for _n, _v in _mide.items() if not _v])
    # al ensanchar de vuelta las etiquetas ocultas reaparecen (por eso se
    # mide el mapa ANTES de la geometría de 880 y el estado DESPUÉS)
    raiz.geometry("960x800+0+0")
    raiz.update_idletasks()
    raiz.update()
    chequear("objetivo: el resumen cabe en la ventana de 960 px y también "
             "en la mínima de 880, sin cortarse (la fila quedó más corta "
             "sin PROGRESIÓN: ya no hace falta ocultarlo)",
             _cabe_960 and _cabe_880
             and rt.lbl_sem_objetivo.winfo_ismapped(),
             _resumen_880)
    chequear("añadir del catálogo: la fila cabe en la ventana de 960 px "
             "(etiqueta, grupo ▼, ejercicio ▼ y ＋ AÑADIR AL DÍA dentro "
             "del panel) y debajo ✕ QUITAR ↑ ↓ con el día; en la mínima "
             "de 880 la etiqueta se oculta (todo queda entero)",
             _cabe_960_an and _an_880
             and rt.lbl_sem_anadir.winfo_ismapped())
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
    raiz.withdraw()
    raiz.geometry("1200x800+40+40")
    raiz.update_idletasks()
    raiz.update()
finally:
    raiz.report_callback_exception = _reportar_10e
    rt.notebook_rut.select(1)
chequear("objetivo: sin errores de Tcl en todo el bloque (trazas y "
         "ventanas cerradas limpias)", not _errores_10e)
chequear("menú 1RM: sigue igual después de todo el bloque (nivel, pesos "
         "desde 1RM y calculadora)",
         _entradas_menu(rt.menu_sem_1rm) == _menu_1rm)

# 10f) Barra de estado y lugar de las tablas de la semana
rt.lbl_estado.configure(text="Rutina semanal aplicada: «Segunda semana».")
rt._al_cambiar_subpestana()
chequear("barra de estado: vuelve al texto base al cambiar de sub-pestaña",
         rt.lbl_estado.cget("text") == rt._estado_base)
tab_rut = rt.notebook_rut.nametowidget(rt.notebook_rut.tabs()[1])
ancestro = rt.tree_sem_ej.master
en_tab = False
while ancestro is not None:
    if ancestro is tab_rut:
        en_tab = True
        break
    ancestro = ancestro.master
chequear("semana: sus tablas viven en la sub-pestaña Rutina (la 2.ª) y "
         "Estiramiento sigue al final",
         en_tab and len(rt.notebook_rut.tabs()) == 3
         and rt.notebook_rut.tab(rt.notebook_rut.tabs()[2], "text").strip()
         == "Estiramiento")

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
c_rt._sem_dia = "Miércoles"
c_rt._sem_pintar_ejercicios()
p, c = c_cerrar()
chequear_cierre("8d. rutina semanal cargada y solo mirada (cambiar de día y "
         "recorrer las filas): sin cambios", p == [] and c == 1, f"{p}")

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

# una edición de la semana del paciente también se aplica al cerrar
c_rt._sem_cargar_paciente()
c_rt._sem_datos["Lunes"]["ejercicios"][0]["peso"] = "120 kg"
p = app._cambios_pendientes()
n_hist_antes = len(database.get_rutinas_historial(pid_a))
RESPUESTAS.append("guardar")
c_cerrar()
n_hist = len(database.get_rutinas_historial(pid_a))
chequear_cierre("9f. editar la semana del paciente (peso 120 kg) y cerrar: "
         "pregunta «semana diseñada» y SÍ la aplica (historial +1)",
         len(p) == 1 and "semana diseñada" in p[0].detalle
         and n_hist - n_hist_antes == 1, f"{[x.detalle for x in p]} {n_hist - n_hist_antes}")
chequear_cierre("9g. tras aplicar la semana nada queda pendiente",
         app._cambios_pendientes() == [])

# GUARDAR en la biblioteca deja la semana sin cambios pendientes
c_rt._sem_cargar_paciente()
c_rt.entrada_sem_nombre.insert(0, "Biblio ")
c_rt._sem_guardar()
p = app._cambios_pendientes()
chequear_cierre("9h. GUARDAR la semana en la biblioteca la deja sin cambios "
         "pendientes", not [x for x in p if x.seccion == "Rutinas"], f"{p}")

# semana vaciada por completo: no se aplica sola (borraría la rutina)
c_rt._sem_cargar_paciente()
c_rt._sem_definir_datos(c_rt._sem_semana_vacia())
p = app._cambios_pendientes()
RESPUESTAS.append("guardar")
p2, c = c_cerrar()
chequear_cierre("9i. semana vaciada del todo: marcada, NO se cierra y la rutina "
         "del paciente sigue intacta",
         len(p) == 1 and p[0].seccion == "Rutinas"
         and "sin ejercicios" in p[0].bloqueo()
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
    "10a. calentamiento: filtro de zona (con la zona Dinámico), lista con "
    "el catálogo de 32 y la tabla del paciente (#, Ejercicio, Zona, Duración)",
    list(c_rt.calent_zona_combo["values"])
    == ["Todos", "Dinámico", "Movilidad", "Activación", "Activación neural",
        "Específico con barra"]
    and len(c_rt.calent_combo["values"]) == len(c_rt.calent_items) == 32
    and [c_rt.calent_tree.heading(c, "text")
         for c in c_rt.calent_tree["columns"]]
    == ["#", "Ejercicio", "Zona", "Duración"],
    f"{list(c_rt.calent_zona_combo['values'])} {c_rt.calent_tree['columns']}")

# fuera las fichas con fuente FIFA 11+ (21 dic): ni en el catálogo, ni en las
# rutinas, ni citadas en lo que la app muestra o imprime
c_fuera_fifa = {"02", "10", "16", "21", "25", "26", "27"}
chequear_cierre(
    "10a1. calentamiento: fuera las 7 fichas con fuente FIFA 11+ (02, 10, "
    "16, 21, 25, 26, 27), sin FIFA en el catálogo ni en las rutinas, y con "
    "lámina para cada ficha que queda",
    not (c_fuera_fifa & {str(f["num"]) for f in c_rt.calent_items})
    and not any("FIFA" in (str(f.get("descripcion", "")) + str(f.get("comentarios", ""))).upper()
                for f in c_rt.calent_items)
    and not any(str(e["num"]) in c_fuera_fifa
                for r in c_rt.calent_rutinas for e in r["ejercicios"])
    and not any("FIFA" in str(r.get(k, "")).upper()
                for r in c_rt.calent_rutinas
                for k in ("nombre", "objetivo", "descripcion", "fuente"))
    and all(os.path.exists(os.path.join(
        rutinas_tab.RUTA_IMAGENES, "calentamiento", f"cal_{f['imagen']}.jpeg"))
        for f in c_rt.calent_items)
    and [str(f["num"]) for f in c_rt.calent_items] == [
        "17", "18", "19", "20", "22", "23", "24", "07", "03", "01", "04", "05",
        "06", "08", "09", "11", "12", "13", "14", "15", "28", "29", "30", "31",
        "32", "33", "34", "35", "36", "37", "38", "39"],
    f"{[str(f['num']) for f in c_rt.calent_items]}")
chequear_cierre(
    "10b. calentamiento: botones Quitar, Vaciar, IMPRIMIR, GUARDAR PDF, "
    "+ AÑADIR y CARGAR RUTINA; sin el GUARDAR ni la caja de orden de antes",
    all(nombre in c_botones_calent for nombre in (
        "Quitar seleccionado", "Vaciar selección",
        "IMPRIMIR CALENTAMIENTO", "GUARDAR PDF", "+ AÑADIR CALENTAMIENTO",
        "CARGAR RUTINA"))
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
# catálogo completo con ajustes) conserva su rutina completa —la de
# entonces: los 11 ejercicios originales, no los añadidos después al catálogo
# (el 21 dic salieron del catálogo el 02 y el 10: le quedan 9)
pid_c = database.guardar_paciente({"nombre": "Carla Ruiz", "peso": "70"})
c_origen = [f for f in c_rt.calent_items if str(f["num"]) in database.CALENT_ORIGEN]
c_viejo_ult = str(c_origen[-1]["num"])
c_viejo_pri = str(c_origen[0]["num"])
database.guardar_calentamiento_item(pid_c, c_viejo_ult, 1, "30 s")
database.guardar_calentamiento_item(pid_c, c_viejo_pri, 9, "60 s")
app._asignar_paciente_activo(database.obtener_paciente(pid_c), "seguimiento")
app.update()
c_sel_c = database.get_calentamiento_seleccion(pid_c)
c_orden_c = [str(f["num"]) for f in c_sel_c]
c_dur_c = {str(f["num"]): f["duracion"] for f in c_sel_c}
# el orden que imprimía el modelo viejo: el ajustado si lo había, si no el
# del catálogo, y a igual orden gana el número menor
c_ajuste_viejo_c = {c_viejo_ult: 1, c_viejo_pri: 9}
c_orden_viejo_c = [
    num for _orden, num in sorted(
        (c_ajuste_viejo_c.get(str(f["num"]), int(f["orden"])), str(f["num"]))
        for f in c_origen
    )
]
chequear_cierre(
    "10p. quien ya tenía orden o duración ajustados conserva su rutina "
    "completa al convertirse a la selección (solo los ejercicios de entonces "
    "que siguen en el catálogo: 9 de los 11)",
    len(c_origen) == 9
    and len(c_sel_c) == len(c_origen) and c_orden_c == c_orden_viejo_c
    and c_orden_c[0] == c_viejo_ult
    and set(c_orden_c) == database.CALENT_ORIGEN - {"02", "10"}
    and database.CALENT_ORIGEN == {
        "01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "12"}
    and c_dur_c[c_viejo_ult] == "30 s" and c_dur_c[c_viejo_pri] == "60 s"
    and all(c_dur_c[str(f["num"])] == f["duracion"]
            for f in c_origen
            if str(f["num"]) not in (c_viejo_ult, c_viejo_pri))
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
    "10r. calentamiento: con ventana de 900x600 los 6 botones SIGUEN "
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

# rutinas predefinidas (calentamiento_rutinas.json): el desplegable arranca
# en su rótulo; al elegir una se ve su ficha con las miniaturas de sus
# ejercicios, y CARGAR RUTINA se los añade al paciente en orden
from rutinas_tab import CALENT_SIN_RUTINA  # noqa: E402

c_rutinas = c_rt.calent_rutinas
chequear_cierre(
    "10s. rutinas predefinidas: el desplegable arranca en su rótulo y trae "
    "las 4 rutinas del archivo (RAMP inferior, RAMP superior, día de "
    "sentadilla y peso muerto y bodybuilding; fuera las de fútbol y la "
    "dinámica general), "
    "cada una con ejercicios, descripción y fuente",
    list(c_rt.calent_rutina_combo["values"])
    == [CALENT_SIN_RUTINA] + [r["nombre"] for r in c_rutinas]
    and len(c_rutinas) == 4 and c_rt._rutina_calent_elegida() is None
    and [r["id"] for r in c_rutinas]
    == ["ramp_inferior", "ramp_superior", "sentadilla_peso_muerto", "bodybuilding"]
    and all(r.get("descripcion") and r.get("fuente") and r.get("ejercicios")
            and all(c_rt._ficha_calentamiento(e["num"]) for e in r["ejercicios"])
            for r in c_rutinas),
    f"{list(c_rt.calent_rutina_combo['values'])}")

c_rutina = c_rutinas[0]
# con la pestaña en pantalla, para medir la ilustración en su hueco de verdad
c_pestana_rutinas = app.notebook.select()
app.notebook.select(c_rt.marco)
c_rt.notebook_rut.select(0)
app.update()
c_rt.calent_rutina_combo.current(1)
c_rt._al_elegir_rutina_calent()
app.update()
time.sleep(0.3)
app.update()
c_texto_rutina = c_rt.calent_desc.get("1.0", "end")
chequear_cierre(
    "10t. al elegir una rutina se ve su ficha (nombre, ejercicios en orden, "
    "descripción y fuente) con sus miniaturas; al elegir un ejercicio "
    "vuelve el rótulo",
    f"RUTINA: {c_rutina['nombre']}" in c_texto_rutina
    and c_rutina["descripcion"] in c_texto_rutina
    and c_rutina["fuente"] in c_texto_rutina
    and [c_rt._ficha_calentamiento(e["num"])["nombre"] for e in c_rutina["ejercicios"]]
    == [c_rt._ficha_calentamiento(e["num"])["nombre"]
        for e in c_rutina["ejercicios"]
        if c_rt._ficha_calentamiento(e["num"])["nombre"] in c_texto_rutina]
    and c_rt.calent_foto is not None
    and c_rt.calent_foto.width() <= c_rt.calent_img.winfo_width()
    and c_rt.calent_foto.height() <= c_rt.calent_img.winfo_height()
    and c_rt.calent_foto.width() > 200,
    f"{c_texto_rutina[:200]} {c_rt.calent_foto}")
c_elegir_calent(c_ter)
app.update()
time.sleep(0.3)
app.update()
chequear_cierre(
    "10t1. al volver a un ejercicio del catálogo, el desplegable de rutinas "
    "queda en el rótulo y se ve la ilustración del ejercicio, entera",
    c_rt.calent_rutina_combo.current() == 0
    and c_rt._rutina_calent_elegida() is None
    and c_rt.calent_actual["num"] == c_rt._ficha_calentamiento(c_ter)["num"]
    and c_rt.calent_foto is not None
    and c_rt.calent_foto.width() <= c_rt.calent_img.winfo_width()
    and c_rt.calent_foto.height() <= c_rt.calent_img.winfo_height()
    # aprovecha todo el alto (o todo el ancho) de su panel
    and (c_rt.calent_foto.height() >= c_rt.calent_img.winfo_height() - 1
         or c_rt.calent_foto.width() >= c_rt.calent_img.winfo_width() - 1)
    # panel bajo: se ve solo la zona del dibujo (lámina más ancha que alta,
    # sin título ni claves); panel alto: la lámina entera (1280 x 1067)
    and ((c_rt.calent_img.winfo_height() < 230
          and c_rt.calent_foto.width() / c_rt.calent_foto.height() > 1.4)
         or (c_rt.calent_img.winfo_height() >= 230
             and abs(c_rt.calent_foto.width() / c_rt.calent_foto.height()
                     - 1280 / 1067) < 0.02)),
    f"{c_rt.calent_rutina_combo.current()} {c_rt.calent_img.winfo_width()}x"
    f"{c_rt.calent_img.winfo_height()} "
    f"{c_rt.calent_foto and c_rt.calent_foto.width()}x"
    f"{c_rt.calent_foto and c_rt.calent_foto.height()}")

# con una ventana más alta, la ilustración es la que crece (la tabla del
# paciente conserva su alto) y se reencuadra entera
c_alto_app_antes = app.winfo_height()
c_alto_img_chico = c_rt.calent_img.winfo_height()
c_alto_tabla_chico = c_rt.calent_tree.winfo_height()
app.geometry("960x900+40+40")
app.update()
time.sleep(0.3)
app.update()
c_crecio = app.winfo_height() - c_alto_app_antes
if c_crecio < 40:
    print(f"     (10t2 no se puede medir en esta pantalla: la ventana no pasa "
          f"de {app.winfo_height()} px de alto)")
else:
    chequear_cierre(
        "10t2. al hacer la ventana más alta, el espacio extra va a la "
        "ilustración (entera, sin recortes) y no a la tabla del paciente",
        c_rt.calent_img.winfo_height() > c_alto_img_chico + 40
        and c_rt.calent_foto is not None
        and c_rt.calent_foto.height() <= c_rt.calent_img.winfo_height()
        and c_rt.calent_foto.width() <= c_rt.calent_img.winfo_width()
        and c_rt.calent_tree.winfo_height() == c_alto_tabla_chico,
        f"{c_alto_img_chico}->{c_rt.calent_img.winfo_height()} "
        f"tabla {c_alto_tabla_chico}->{c_rt.calent_tree.winfo_height()} "
        f"foto {c_rt.calent_foto and c_rt.calent_foto.width()}x"
        f"{c_rt.calent_foto and c_rt.calent_foto.height()}")
app.geometry("960x800+40+40")
app.update()
time.sleep(0.3)
app.update()
app.notebook.select(c_pestana_rutinas)
app.update()

# CARGAR RUTINA con Ana (su tabla está vacía)
c_nums_rutina = [str(e["num"]) for e in c_rutina["ejercicios"]]
c_rt.calent_rutina_combo.current(1)
AVISOS.clear()
c_rt._cargar_rutina_calent()
c_sel_rutina = database.get_calentamiento_seleccion(pid_a)
chequear_cierre(
    "10u. CARGAR RUTINA añade al paciente los ejercicios de la rutina, en "
    "su orden y con su duración, sin preguntar nada",
    [str(f["num"]) for f in c_sel_rutina] == c_nums_rutina
    and [f["duracion"] for f in c_sel_rutina] == [e["duracion"] for e in c_rutina["ejercicios"]]
    and [fila[0] for fila in c_filas_calent()]
    == [str(i) for i in range(1, len(c_nums_rutina) + 1)]
    and c_rt.calent_lbl_total.cget("text") == f"{len(c_nums_rutina)} ejercicios"
    and AVISOS == [],
    f"{[(f['num'], f['duracion']) for f in c_sel_rutina]} {AVISOS}")

c_plan_rutina = c_rt._plan_calentamiento()
c_imprimir_calent_capturado()
c_paginas_rut = PdfReader(str(c_pdf_calent)).pages
c_texto_rut = "".join("".join(p.extract_text() for p in c_paginas_rut).split())
chequear_cierre(
    "10v. si lo que tiene el paciente es una rutina, el PDF trae su bloque "
    "RUTINA PREDEFINIDA (nombre, descripción y fuente) y cada ejercicio "
    "entero en su propia página",
    calentamiento_print.rutina_del_plan(c_plan_rutina, c_rutinas) is c_rutina
    and "RUTINAPREDEFINIDA" in c_texto_rut
    and "".join(c_rutina["nombre"].split()) in c_texto_rut
    and "".join(c_rutina["descripcion"].split())[:60] in c_texto_rut
    and "Fuente:" in c_texto_rut
    and sum("POSICIÓNINICIAL" in "".join(p.extract_text().split())
            for p in c_paginas_rut) == len(c_nums_rutina)
    and len(c_paginas_rut) == len(c_nums_rutina) + 1
    and c_abiertos_calent == [str(c_pdf_calent)],
    f"{len(c_paginas_rut)} páginas {c_abiertos_calent}")

# cargarla otra vez no duplica nada: solo avisa
AVISOS.clear()
c_rt._cargar_rutina_calent()
chequear_cierre(
    "10w. cargar la rutina otra vez no duplica nada: solo informa",
    [str(f["num"]) for f in database.get_calentamiento_seleccion(pid_a)]
    == c_nums_rutina
    and len(AVISOS) == 1 and AVISOS[0][0] == "showinfo",
    f"{len(database.get_calentamiento_seleccion(pid_a))} {AVISOS}")

# si le falta un ejercicio, ya no es la rutina y el PDF no la presenta como tal
c_rt.calent_tree.selection_set(c_rt.calent_tree.get_children()[0])
c_rt._quitar_calent()
c_rt.calent_rutina_combo.current(1)
AVISOS.clear()
c_imprimir_calent_capturado()
c_texto_sin_rut = "".join("".join(
    p.extract_text() for p in PdfReader(str(c_pdf_calent)).pages).split())
chequear_cierre(
    "10x. si al paciente le falta un ejercicio de la rutina, el PDF ya no "
    "la presenta como rutina predefinida",
    calentamiento_print.rutina_del_plan(c_rt._plan_calentamiento(), c_rutinas) is None
    and "RUTINAPREDEFINIDA" not in c_texto_sin_rut and AVISOS == [],
    f"{AVISOS}")

# un ejercicio guardado con el catálogo anterior (nombre o ilustración
# viejos) se muestra y se imprime con los datos del catálogo de ahora
with database.get_connection() as c_conn:
    c_conn.execute(
        "UPDATE calentamiento_seleccion SET nombre = 'NOMBRE VIEJO', "
        "imagen = 'no_existe' WHERE paciente_id = ? AND num = ?",
        (pid_a, c_nums_rutina[1]),
    )
c_rt._cargar_calentamiento_paciente()
c_plan_viejo = c_rt._plan_calentamiento()
chequear_cierre(
    "10y. un ejercicio guardado con el catálogo anterior se muestra y se "
    "imprime con el nombre y la ilustración del catálogo de ahora",
    "NOMBRE VIEJO" not in [fila[1] for fila in c_filas_calent()]
    and all(f["imagen"] == c_rt._ficha_calentamiento(f["num"])["imagen"]
            and f["nombre"] == c_rt._ficha_calentamiento(f["num"])["nombre"]
            for f in c_plan_viejo),
    f"{[(f['num'], f['nombre'], f['imagen']) for f in c_plan_viejo]}")

# sin paciente: CARGAR RUTINA solo avisa
c_rt._paciente_actual = lambda: None
try:
    AVISOS.clear()
    c_rt._cargar_rutina_calent()
finally:
    del c_rt._paciente_actual
chequear_cierre(
    "10z. sin paciente, CARGAR RUTINA solo avisa",
    len(AVISOS) == 1 and AVISOS[0][0] == "showwarning"
    and len(database.get_calentamiento_seleccion(pid_a)) == len(c_nums_rutina) - 1,
    f"{AVISOS}")
c_rt.calent_rutina_combo.current(0)
c_elegir_calent(c_ter)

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

# ---------------------------------------------------------------- 11e) suplemento
# Grupo sin energía en la lista de alimentos (pedido del autor del 22 dic,
# en la cabecera): se agrega al tiempo de comida con porción 1 = 5 g, no
# entra en la distribución ni en los platillos y se cuenta como «Creatina»
# aunque el tiempo tenga un platillo cargado.
import _agregar_suplemento_bd as ms_cargador  # noqa: E402
import menu_tab  # noqa: E402
import menus_print  # noqa: E402
from menu_tab import GRUPO_SUPLEMENTO as MS_GRUPO  # noqa: E402

ms_cargador.en_bd(Path(database.DB_PATH), aplicar=True, respaldo=False)
import _agregar_whey_gnc_bd as ms_whey_cargador  # noqa: E402
ms_whey_cargador.en_bd(Path(database.DB_PATH), aplicar=True, respaldo=False)
import _agregar_omega3_gnc_bd as ms_omega_cargador  # noqa: E402
ms_omega_cargador.en_bd(Path(database.DB_PATH), aplicar=True, respaldo=False)
import _agregar_aisladas_gnc_bd as ms_aisladas_cargador  # noqa: E402
ms_aisladas_cargador.en_bd(Path(database.DB_PATH), aplicar=True, respaldo=False)
ms_ficha = [a for a in database.get_smae_alimentos_por_grupo(MS_GRUPO)
            if a["alimento"] == "Creatina monohidratada (Birdman)"]
ms_nombre = ms_ficha[0]["alimento"]
ms_dist_prev = eq.dist_datos
eq.dist_datos = {}   # sin distribución: los 17 subgrupos SMAE y Suplemento están en la lista
mn.datos["Lunes"] = {"platillos": {}, "alimentos": {}}
mn.platillos_partes.pop(("Lunes", 0), None)
mn._cambiar_dia("Lunes")
mn.tiempos = ["Desayuno", "Comida"]
mn.tiempo_combo["values"] = mn.tiempos
mn.tiempo_var.set("Desayuno")
mn._render_tiempo()
mn.subgrupo_var.set(MS_GRUPO)
mn._cargar_alimentos_subgrupo()
mn.alimento_var.set(ms_nombre)
app.update()
chequear_cierre(
    "11e. lista de alimentos: sin distribución el desplegable trae los 17 "
    "subgrupos SMAE y al final el grupo «Suplemento», que trae «Creatina "
    "monohidratada (Birdman)» con porción de 5 g y sin energía, y al "
    "elegirla la etiqueta dice cuánto pesa 1 porción",
    list(mn.subgrupo_combo["values"])
    == list(menu_tab.SUBGRUPOS_CORTO) + [MS_GRUPO]
    and len(ms_ficha) == 1
    and [ms_ficha[0][c] for c in ("alimento", "cantidad_sugerida", "unidad",
                                  "peso_neto_g", "energia_kcal", "proteina_g",
                                  "lipidos_g", "hc_g")]
    == ["Creatina monohidratada (Birdman)", 5.0, "g", 5.0, 0.0, 0.0, 0.0, 0.0]
    and ms_nombre in [a["alimento"] for a in mn._alimentos_subgrupo]
    and "1 porción = 5 g" in mn.rest_label.cget("text")
    # el despliegue del grupo se abre en las tres listas (11v)
    and mn._nivel_suplemento is None,
    f"{list(mn.subgrupo_combo['values'])} {ms_ficha} "
    f"{mn.rest_label.cget('text')}")

mn.eq_var.set("1")
AVISOS.clear()
mn._agregar_ingrediente()
app.update()
ms_tiempo = mn.datos["Lunes"]["alimentos"].get(0, [])
ms_filas = [mn.ing_tree.item(i, "values") for i in mn.ing_tree.get_children()]
chequear_cierre(
    "11f. + AÑADIR deja la creatina en el tiempo de comida con porción 1 "
    "(= 5 g), sin energía y sin ocupar equivalentes: no es exceso ni falta "
    "nada; su renglón lleva el subgrupo «Creatina 5 g»",
    len(ms_tiempo) == 1
    and [ms_tiempo[0][c] for c in ("grupo", "subgrupo_idx", "eq_cantidad",
                                   "alimento", "cantidad_sugerida", "unidad")]
    == [MS_GRUPO, menu_tab._idx_suplemento("Creatina"), 1.0, ms_nombre, 5.0, "g"]
    and not any(ms_tiempo[0][k] for k, _e in menu_tab.MICRO_CAMPOS)
    and [tuple(f) for f in ms_filas]
    == [(ms_nombre, "Creatina 5 g", "1", "0.0", "0.0", "0.0", "0.0")]
    and mn._sumar(ms_tiempo)["energia_kcal"] == 0.0
    and mn._excesos_idx() == set() and mn._resumen_faltantes() == "COMPLETO"
    and AVISOS == [],
    f"{ms_tiempo} {ms_filas} {mn._resumen_faltantes()} {AVISOS}")

# conteo del tiempo: con distribución, la congruencia lista «Creatina» con
# sus porciones y los gramos que suman, sin pedirla ni sobrarla; y el
# cuadro de equivalencias del día la cuenta
eq.dist_datos = {"Lunes": {"valores": [[0, 0], [1, 0]] + [[0, 0]] * 15}}
mn._actualizar_congruencia()
ms_cong = [tuple(mn.cong_tree.item(i, "values"))
           for i in mn.cong_tree.get_children()]
eq.dist_datos = {}
mn._actualizar_congruencia()
chequear_cierre(
    "11g. conteo del tiempo: la congruencia lista «Creatina» con sus "
    "porciones y los gramos (sin distribución que cumplir) y el cuadro de "
    "equivalencias del día la cuenta aparte",
    ("Desayuno", "Creatina Birdman", "—", "1", "5 g") in ms_cong
    and ("Desayuno", "Frutas", "1", "0", "Falta 1") in ms_cong
    and len([f for f in ms_cong if "Creatina Birdman" in f]) == 1
    and [tuple(mn.eq_tree.item(i, "values"))
         for i in mn.eq_tree.get_children()][-1] == ("Creatina Birdman", "1"),
    f"{ms_cong}")

ms_ask = menu_tab.simpledialog.askstring
menu_tab.simpledialog.askstring = lambda *a, **k: "2"
try:
    mn.ing_tree.selection_set(mn.ing_tree.get_children()[0])
    mn._editar_eq_menu()
finally:
    menu_tab.simpledialog.askstring = ms_ask
app.update()
chequear_cierre(
    "11h. doble clic cambia las porciones de la creatina (2) y el conteo "
    "pasa a 10 g",
    ms_tiempo[0]["eq_cantidad"] == 2.0
    and mn._eq_suplementos_dia() == [("Creatina Birdman", 2.0)]
    and [tuple(mn.eq_tree.item(i, "values"))
         for i in mn.eq_tree.get_children()][-1] == ("Creatina Birdman", "2"),
    f"{mn._eq_suplementos_dia()}")

# con un platillo cargado en el tiempo: la creatina se conserva aparte
AVISOS.clear()
mn._agregar_parte("Pollo con arroz", [
    {"alimento": "Arroz", "grupo": "Cereales sin grasa", "subgrupo_idx": 2,
     "eq_cantidad": 1, "energia_kcal": 80, "proteina_g": 2, "hc_g": 17},
    {"alimento": "Pollo", "grupo": "AOA MBAG", "subgrupo_idx": 5,
     "eq_cantidad": 1, "energia_kcal": 90, "proteina_g": 14, "lipidos_g": 2},
])
app.update()
ms_tiempo = mn.datos["Lunes"]["alimentos"][0]
ms_hijos = list(mn.ing_tree.get_children())
ms_nodo = mn.menu_tree.get_children()[0]
ms_nivel = [mn.menu_tree.item(h, "text")
            for h in mn.menu_tree.get_children(ms_nodo)]
chequear_cierre(
    "11i. con un platillo cargado, la creatina se conserva aparte de sus "
    "ingredientes: en la tabla del tiempo, en el árbol del menú (a nivel "
    "del tiempo, no del platillo) y no dentro de la receta",
    [r["alimento"] for r in ms_tiempo] == ["Arroz", "Pollo", ms_nombre]
    and len(mn.platillos_partes[("Lunes", 0)][0]["ingredientes"]) == 2
    and ms_hijos[:3] == ["0", "1", "s2"]
    and tuple(mn.ing_tree.item("s2", "values"))
    == (ms_nombre, "Creatina 5 g", "2", "0.0", "0.0", "0.0", "0.0")
    and ms_nivel == ["▸ Pollo con arroz", ms_nombre],
    f"{[(r['alimento'], r['eq_cantidad']) for r in ms_tiempo]} {ms_hijos} "
    f"{ms_nivel}")

# añadirla con el platillo activo: va con el tiempo, no con la receta
mn.subgrupo_var.set(MS_GRUPO)
mn._cargar_alimentos_subgrupo()
mn.alimento_var.set(ms_nombre)
mn.eq_var.set("1")
mn._agregar_ingrediente()
app.update()
ms_tiempo = mn.datos["Lunes"]["alimentos"][0]
ms_dialogo = []
ms_dp = menu_tab.DialogoPlatillo
menu_tab.DialogoPlatillo = (
    lambda self, tiempo, nombre, ingredientes: ms_dialogo.append(ingredientes))
try:
    mn.guardar_platillo()
finally:
    menu_tab.DialogoPlatillo = ms_dp
chequear_cierre(
    "11j. añadirla con el platillo activo la deja en el tiempo, no en la "
    "receta, y GUARDAR PLATILLO toma los ingredientes sin la creatina",
    [r["alimento"] for r in ms_tiempo]
    == ["Arroz", "Pollo", ms_nombre, ms_nombre]
    and len(mn.platillos_partes[("Lunes", 0)][0]["ingredientes"]) == 2
    and list(mn.ing_tree.get_children())[:4] == ["0", "1", "s2", "s3"]
    and len(ms_dialogo) == 1
    and [r["alimento"] for r in ms_dialogo[0]] == ["Arroz", "Pollo"],
    f"{[(r['alimento'], r['eq_cantidad']) for r in ms_tiempo]} {ms_dialogo}")

# impresión: fila propia en la tabla del tiempo (junto al platillo) en el
# formato SMAE, y los gramos totales en el semanal; fuera de la gráfica
ms_pdf = {"smae": TMP / "humo_menu_suplemento_smae.pdf",
          "menusemanal1": TMP / "humo_menu_suplemento_semanal.pdf"}
ms_abiertos, ms_cola = [], []
ms_orig = (mn._elegir_formato_semanal, menus_print.abrir_para_imprimir,
           menus_print.ruta_temporal_pdf)
mn._elegir_formato_semanal = lambda padre=None: ms_cola.pop(0)
menus_print.abrir_para_imprimir = ms_abiertos.append
menus_print.ruta_temporal_pdf = lambda nombre: str(ms_ruta[-1])
ms_ruta = []
mn.datos["Lunes"]["platillos"][0] = "Pollo con arroz"   # como si se eligiera el platillo
try:
    for ms_formato, ms_ruta_pdf in ms_pdf.items():
        ms_cola.append(ms_formato)
        ms_ruta.append(ms_ruta_pdf)
        mn.imprimir()
        app.update()
finally:
    (mn._elegir_formato_semanal, menus_print.abrir_para_imprimir,
     menus_print.ruta_temporal_pdf) = ms_orig
ms_texto_smae = "".join("".join(p.extract_text() for p in PdfReader(
    str(ms_pdf["smae"])).pages).split())
ms_texto_semanal = "".join("".join(p.extract_text() for p in PdfReader(
    str(ms_pdf["menusemanal1"])).pages).split())
ms_sin_espacios = "".join(ms_nombre.split())
chequear_cierre(
    "11k. impresión: en el formato SMAE la creatina sale con fila propia "
    "(porción 5 g, sin energía) junto al platillo del tiempo y cuenta por su "
    "subgrupo en la gráfica TOTAL EQUIVALENTES («Creatina 5 g», 2; el 25 "
    "dic), y en el semanal con sus gramos (10 g y 5 g); un menú sin "
    "suplementos conserva la gráfica de los 17 del SMAE",
    ms_abiertos == [str(ms_pdf["smae"]), str(ms_pdf["menusemanal1"])]
    and "Polloconarroz" in ms_texto_smae
    and ms_texto_smae.count(ms_sin_espacios) == 2
    and ms_texto_smae.count(ms_sin_espacios + "5g0.00kcal0.00g0.00g0.00g") == 2
    and all(s in ms_texto_smae for s in ("Cerealess/g", "Proteína25g",
                                         "Creatina5g", "Omega32g"))
    and "10g" + ms_sin_espacios in ms_texto_semanal
    and "5g" + ms_sin_espacios in ms_texto_semanal
    and menus_print.SUBGRUPOS_SUPLEMENTO == menu_tab.SUBGRUPOS_SUPLEMENTO
    and menus_print._grafica_equivalentes(ms_tiempo, menu_tab.SUBGRUPOS_CORTO)
    # ms_tiempo (11j): arroz, pollo y dos renglones de creatina (2 y 1)
    == ([1.0 if i in (2, 5) else 0.0 for i in range(17)] + [0.0, 3.0, 0.0],
        list(menu_tab.SUBGRUPOS_CORTO) + ["Proteína 25 g", "Creatina 5 g",
                                          "Omega 3 2 g"])
    and menus_print._grafica_equivalentes(
        [{"subgrupo_idx": 2, "eq_cantidad": 1}], menu_tab.SUBGRUPOS_CORTO)[1]
    == list(menu_tab.SUBGRUPOS_CORTO),
    f"{ms_abiertos} {ms_texto_smae[:300]} "
    f"{[s for s in ('Proteína25g', 'Creatina5g', 'Omega32g') if s not in ms_texto_smae]}")

mn.ing_tree.selection_set("s3")
mn._eliminar_ingrediente()
app.update()
ms_tiempo = mn.datos["Lunes"]["alimentos"][0]
ms_quedan = (list(mn.ing_tree.get_children())[:3],
             len(mn.platillos_partes[("Lunes", 0)][0]["ingredientes"]))
mn.guardar_cambios()
mn.cargar(pid_b)
app.update()
ms_cargado = mn.datos["Lunes"]["alimentos"].get(0, [])
p = app._cambios_pendientes()
app.tab_r24h._load_grupos()
chequear_cierre(
    "11l. ELIMINAR SELECCIONADO quita la creatina del tiempo y deja los "
    "ingredientes del platillo; se guarda con el menú del paciente y vuelve "
    "al cargarlo sin contar como cambio pendiente",
    [r["alimento"] for r in ms_tiempo] == ["Arroz", "Pollo", ms_nombre]
    and ms_quedan == (["0", "1", "s2"], 2)
    and [(r["alimento"], r.get("eq_cantidad")) for r in ms_cargado]
    == [("Arroz", 1.0), ("Pollo", 1.0), (ms_nombre, 2.0)]
    and not [x for x in p if x.seccion == "Menús"],
    f"{ms_cargado} {p}")
chequear_cierre(
    "11m. el R24h también lista el grupo «Suplemento» con la creatina",
    MS_GRUPO in list(app.tab_r24h.grupo_combo["values"]),
    f"{list(app.tab_r24h.grupo_combo['values'])}")

# ---------------------------------------------------------------- 11n) whey
# Las proteínas whey de GNC del grupo «Suplemento» sí aportan energía:
# todos los nutrientes de su porción suman al tiempo de comida y al día.
# (La lista del grupo sale ordenada por nombre: se distingue por el
# prefijo, porque «AMP Gold…» también trae «100 % chocolate».)
ms_whey = next(
    a for a in database.get_smae_alimentos_por_grupo(MS_GRUPO)
    if a["alimento"].startswith(
        "Proteína whey GNC Pro Performance 100 % chocolate"))
ms_whey_nombre = ms_whey["alimento"]
mn.tiempo_var.set("Comida")
mn._render_tiempo()
mn.subgrupo_var.set(MS_GRUPO)
mn._cargar_alimentos_subgrupo()
mn.alimento_var.set(ms_whey_nombre)
app.update()
ms_kcal_antes = float(mn.cards_macro["energia_kcal"].cget("text"))
ms_prot_antes = float(mn.cards_macro["proteina_g"].cget("text"))
chequear_cierre(
    "11n. suplemento con energía: al elegir la whey la etiqueta dice su "
    "porción y sus kcal, y cada alimento del grupo tiene nombre corto para "
    "los conteos",
    f"1 porción = {ms_whey['cantidad_sugerida']:g} g" in mn.rest_label.cget("text")
    and f"· {ms_whey['energia_kcal']:g} kcal" in mn.rest_label.cget("text")
    and all(menu_tab._etiqueta_suplemento(a) != a["alimento"]
            for a in database.get_smae_alimentos_por_grupo(MS_GRUPO)),
    f"{mn.rest_label.cget('text')}")

mn.eq_var.set("1")
mn._agregar_ingrediente()
app.update()
ms_wreg = mn.datos["Lunes"]["alimentos"][1][-1]
ms_tot = mn._sumar(mn.datos["Lunes"]["alimentos"][1])
ms_campos = ("energia_kcal", "proteina_g", "lipidos_g", "hc_g", "fibra_g",
             "azucar_g", "sodio_mg", "potasio_mg", "calcio_mg", "hierro_mg")
chequear_cierre(
    "11o. la whey suma TODOS los nutrientes de su porción al tiempo de "
    "comida y al día: renglones del tiempo, tarjetas del día y cuadro de "
    "equivalentes con su nombre corto",
    all(ms_wreg[c] == ms_whey[c] for c, _e in menu_tab.MICRO_CAMPOS)
    and [ms_tot[c] for c in ms_campos] == [ms_whey[c] for c in ms_campos]
    and mn.tot_tiempo["energia_kcal"].cget("text") == f"{ms_whey['energia_kcal']:.1f}"
    and mn.tot_tiempo["proteina_g"].cget("text") == f"{ms_whey['proteina_g']:.1f}"
    and mn.tot_tiempo["sodio_mg"].cget("text") == f"{ms_whey['sodio_mg']:.1f}"
    and float(mn.cards_macro["energia_kcal"].cget("text"))
    == ms_kcal_antes + ms_whey["energia_kcal"]
    and float(mn.cards_macro["proteina_g"].cget("text"))
    == ms_prot_antes + ms_whey["proteina_g"]
    and [tuple(mn.eq_tree.item(i, "values"))
         for i in mn.eq_tree.get_children()][-1]
    == ("Whey chocolate (GNC)", "1"),
    f"{[(c, ms_tot[c]) for c in ms_campos]} "
    f"{mn.cards_macro['energia_kcal'].cget('text')} "
    f"{mn.cards_macro['proteina_g'].cget('text')}")

# congruencia: la creatina del Desayuno y la whey de la Comida, cada una
# con sus porciones y gramos; y las dos impresiones las traen
eq.dist_datos = {"Lunes": {"valores": [[0, 0], [0, 0]] + [[0, 0]] * 15}}
mn._actualizar_congruencia()
ms_cong = [tuple(mn.cong_tree.item(i, "values"))
           for i in mn.cong_tree.get_children()]
eq.dist_datos = {}
mn._actualizar_congruencia()
ms_pdf = {"smae": TMP / "humo_menu_whey_smae.pdf",
          "menusemanal1": TMP / "humo_menu_whey_semanal.pdf"}
ms_abiertos = []
ms_orig2 = (mn._elegir_formato_semanal, menus_print.abrir_para_imprimir,
            menus_print.ruta_temporal_pdf)
mn._elegir_formato_semanal = lambda padre=None: ms_cola.pop(0)
menus_print.abrir_para_imprimir = ms_abiertos.append
menus_print.ruta_temporal_pdf = lambda nombre: str(ms_ruta[-1])
try:
    for ms_formato, ms_ruta_pdf in ms_pdf.items():
        ms_cola.append(ms_formato)
        ms_ruta.append(ms_ruta_pdf)
        mn.imprimir()
        app.update()
finally:
    (mn._elegir_formato_semanal, menus_print.abrir_para_imprimir,
     menus_print.ruta_temporal_pdf) = ms_orig2
ms_texto_smae = "".join("".join(p.extract_text() for p in PdfReader(
    str(ms_pdf["smae"])).pages).split())
ms_texto_semanal = "".join("".join(p.extract_text() for p in PdfReader(
    str(ms_pdf["menusemanal1"])).pages).split())
ms_whey_sin = "".join(ms_whey_nombre.split())
chequear_cierre(
    "11p. la congruencia lista la creatina y la whey con porciones y "
    "gramos, y las dos impresiones traen la whey con su porción, sus kcal "
    "y sus gramos",
    ("Desayuno", "Creatina Birdman", "—", "2", "10 g") in ms_cong
    and ("Comida", "Whey chocolate (GNC)", "—", "1", "33 g") in ms_cong
    and ms_abiertos == [str(ms_pdf["smae"]), str(ms_pdf["menusemanal1"])]
    and "Comida" in ms_texto_smae
    and ms_whey_sin + "33g" + f"{ms_whey['energia_kcal']:.2f}kcal" in ms_texto_smae
    and "33g" + ms_whey_sin in ms_texto_semanal,
    f"{ms_cong} {ms_texto_smae[:200]}")

# ---------------------------------------------------------------- 11q) subgrupos SMAE
# El desplegable de Subgrupo muestra SIEMPRE los 17 subgrupos SMAE (cada
# uno con sus alimentos del grupo) y al final «Suplemento», haya o no
# distribución. Antes, sin distribución cargada, solo quedaba «Suplemento».
ms_sg_alimentos = {g: [a["alimento"] for a in
                       database.get_smae_alimentos_por_grupo(g)]
                   for g in ("Verduras", "Frutas")}
eq.dist_datos = {}
mn.tiempo_var.set("Desayuno")
mn.subgrupo_var.set("Verduras")
mn._render_tiempo()
mn._cargar_alimentos_subgrupo()   # lo que hace el <<ComboboxSelected>>
app.update()
ms_sg_valores = list(mn.subgrupo_combo["values"])
ms_sg_verduras = (mn.subgrupo_var.get(),
                  list(mn.alimento_combo["values"]),
                  mn.rest_label.cget("text"))
mn.subgrupo_var.set("Frutas")
mn._cargar_alimentos_subgrupo()
app.update()
ms_sg_frutas = (list(mn.alimento_combo["values"]),
                mn.rest_label.cget("text"))
# con distribución (solo Frutas tiene presupuesto en el Desayuno) el
# desplegable sigue trayendo los 17 + Suplemento y Frutas muestra lo suyo
eq.dist_datos = {"Lunes": {"valores": [[0, 0], [2, 0]] + [[0, 0]] * 15}}
mn._render_tiempo()
app.update()
ms_sg_dist = (list(mn.subgrupo_combo["values"]),
              mn.rest_label.cget("text"))
eq.dist_datos = {}
mn._render_tiempo()
app.update()
chequear_cierre(
    "11q. subgrupos: el desplegable trae SIEMPRE los 17 subgrupos SMAE (cada "
    "uno con sus alimentos del grupo) y al final «Suplemento», haya o no "
    "distribución; sin distribución la etiqueta dice «Sin equivalentes» y "
    "con distribución muestra lo disponible",
    ms_sg_valores == list(menu_tab.SUBGRUPOS_CORTO) + [MS_GRUPO]
    and ms_sg_verduras == ("Verduras", ms_sg_alimentos["Verduras"],
                           "Sin equivalentes")
    and len(ms_sg_verduras[1]) > 100 and "Brócoli crudo" in ms_sg_verduras[1]
    and ms_sg_frutas == (ms_sg_alimentos["Frutas"], "Sin equivalentes")
    and len(ms_sg_frutas[0]) > 100 and "Manzana" in ms_sg_frutas[0]
    and ms_sg_dist == (list(menu_tab.SUBGRUPOS_CORTO) + [MS_GRUPO],
                       "(2.00 disp de 2.0)"),
    f"{ms_sg_valores} {len(ms_sg_verduras[1])} "
    f"{len(ms_sg_frutas[0])} {ms_sg_dist}")

# ---------------------------------------------------------------- 11r) omega 3 GNC
# Los omega 3 de pescado de GNC México: el DHA Xtra de Nordic Naturals
# (1,6 g por 2 cápsulas) y los cuatro Triple Strength Fish Oil con porción
# cercana a 2 gramos (Flex 2,14 g · 120 caps 1,9 g · 60 caps 1,8 g ·
# Mini 2,15 g). La BD los devuelve en orden alfabético, así que se comparan
# por nombre.
ms_om = [
    ("Omega 3 DHA Xtra de pescado Nordic Naturals fresa "
     "(GNC, 1.6 g por 2 cápsulas)",
     "DHA Xtra (Nordic Naturals)", 2.0, "cápsulas", 1.6, 11.0, 0.27, 1.1,
     0.15, "1 porción = 2 cápsulas · 11 kcal"),
    ("Omega 3 Triple Strength Fish Oil GNC 60 cápsulas "
     "(1.8 g por cápsula)",
     "Triple Strength 60 cáps (GNC)", 1.0, "cápsula", 1.8, 15.0, 0.0, 1.5,
     0.0, "1 porción = 1 cápsula · 15 kcal"),
    ("Omega 3 Triple Strength Fish Oil GNC 120 cápsulas "
     "(1.9 g por cápsula)",
     "Triple Strength 120 cáps (GNC)", 1.0, "cápsula", 1.9, 13.5, 0.0, 1.5,
     0.0, "1 porción = 1 cápsula · 13.5 kcal"),
    ("Omega 3 Triple Strength Fish Oil Mini GNC 120 softgels "
     "(2.15 g por 2 mini-cápsulas)",
     "Triple Strength Mini (GNC)", 2.0, "mini-cápsulas", 2.15, 13.5, 0.0,
     1.5, 0.0, "1 porción = 2 mini-cápsulas · 13.5 kcal"),
    ("Omega 3 Triple Strength Fish Oil Flex GNC 60 cápsulas "
     "(2.14 g por 2 cápsulas)",
     "Triple Strength Flex (GNC)", 2.0, "cápsulas", 2.14, 13.5, 0.0, 1.5,
     0.0, "1 porción = 2 cápsulas · 13.5 kcal"),
]
ms_om_por_nombre = {x[0]: x for x in ms_om}
ms_omega_bd = {a["alimento"]: a
               for a in database.get_smae_alimentos_por_grupo(MS_GRUPO)}
mn.tiempo_var.set("Comida")
mn._render_tiempo()
mn.subgrupo_var.set(MS_GRUPO)
mn._cargar_alimentos_subgrupo()
ms_omega_etiquetas = {}
for ms_om_nombre in ms_om_por_nombre:
    mn.alimento_var.set(ms_om_nombre)
    app.update()
    ms_omega_etiquetas[ms_om_nombre] = mn.rest_label.cget("text")
ms_omega_filas = {
    a["alimento"]: (
        menu_tab._etiqueta_suplemento(a), a["cantidad_sugerida"],
        a["unidad"], a["peso_bruto_g"], a["peso_neto_g"],
        a["energia_kcal"], a["proteina_g"], a["lipidos_g"], a["hc_g"],
        a["sodio_mg"], a["fibra_g"], a["azucar_g"])
    for a in ms_omega_bd.values() if a["alimento"] in ms_om_por_nombre}
chequear_cierre(
    "11r. omega 3 de GNC: el grupo «Suplemento» trae los 5 omega 3 de "
    "pescado (DHA Xtra de 1,6 g y los 4 Triple Strength Fish Oil de ~2 g) "
    "con la porción, el peso y los nutrientes de su etiqueta, su nombre "
    "corto y la etiqueta del selector («1 porción = 2 cápsulas · 11 kcal», "
    "«1 porción = 1 cápsula · 15 kcal», etc.)",
    set(ms_omega_filas) == set(ms_om_por_nombre)
    and all(ms_omega_filas[n] == (e, c, u, g, g, k, pt, l, h,
                                  0.0, 0.0, 0.0)
            for n, e, c, u, g, k, pt, l, h, _t in ms_om)
    and ms_omega_etiquetas == {n: t for n, *_x, t in ms_om},
    f"{ms_omega_filas} {ms_omega_etiquetas}")

# 11s) el DHA Xtra (1,6 g por 2 cápsulas) se agrega a la Comida junto a la
# whey y suma todos sus nutrientes al tiempo y al día
ms_om_dha = ms_om_por_nombre[
    "Omega 3 DHA Xtra de pescado Nordic Naturals fresa "
    "(GNC, 1.6 g por 2 cápsulas)"]
mn.alimento_var.set(ms_om_dha[0])
app.update()
mn.eq_var.set("1")
ms_comida_antes = mn._sumar(mn.datos["Lunes"]["alimentos"][1])
ms_tarjetas_antes = {c: float(mn.cards_macro[c].cget("text"))
                     for c in ("energia_kcal", "proteina_g", "lipidos_g",
                               "hc_g")}
AVISOS.clear()
mn._agregar_ingrediente()
app.update()
ms_comida = mn.datos["Lunes"]["alimentos"][1]
ms_comida_tot = mn._sumar(ms_comida)
ms_om_reg = ms_comida[-1]
ms_omega = ms_omega_bd[ms_om_dha[0]]
chequear_cierre(
    "11s. el DHA Xtra (1 porción = 2 cápsulas, 1,6 g) se agrega a la Comida "
    "junto a la whey y suma TODOS sus nutrientes (11 kcal · 0,27 g prot · "
    "1,1 g lípidos · 0,15 g HC) al tiempo y al día: renglón, totales, "
    "tarjetas, cuadro de equivalentes y conteo de suplementos",
    ms_om_reg["grupo"] == MS_GRUPO
    and ms_om_reg["alimento"] == ms_om_dha[0]
    and ms_om_reg["eq_cantidad"] == 1.0
    and ms_om_reg["subgrupo_idx"] == menu_tab._idx_suplemento("Omega 3")
    and all(ms_om_reg[c] == ms_omega[c] for c, _e in menu_tab.MICRO_CAMPOS)
    and all(abs(ms_comida_tot[c] - ms_comida_antes[c] - ms_omega[c]) < 1e-9
            for c, _e in menu_tab.MICRO_CAMPOS)
    and abs(ms_comida_tot["energia_kcal"]
            - (ms_comida_antes["energia_kcal"] + 11.0)) < 1e-9
    and abs(ms_comida_tot["proteina_g"]
            - (ms_comida_antes["proteina_g"] + 0.27)) < 1e-9
    and abs(ms_comida_tot["lipidos_g"]
            - (ms_comida_antes["lipidos_g"] + 1.1)) < 1e-9
    and abs(ms_comida_tot["hc_g"] - (ms_comida_antes["hc_g"] + 0.15)) < 1e-9
    and abs(float(mn.cards_macro["energia_kcal"].cget("text"))
            - (ms_tarjetas_antes["energia_kcal"] + 11.0)) < 1e-6
    and abs(float(mn.cards_macro["proteina_g"].cget("text"))
            - (ms_tarjetas_antes["proteina_g"] + 0.27)) < 1e-6
    and abs(float(mn.cards_macro["lipidos_g"].cget("text"))
            - (ms_tarjetas_antes["lipidos_g"] + 1.1)) < 1e-6
    and abs(float(mn.cards_macro["hc_g"].cget("text"))
            - (ms_tarjetas_antes["hc_g"] + 0.15)) < 1e-6
    and [tuple(mn.eq_tree.item(i, "values"))
         for i in mn.eq_tree.get_children()][-1]
    == ("DHA Xtra (Nordic Naturals)", "1")
    and mn._eq_suplementos_dia()[-1] == ("DHA Xtra (Nordic Naturals)", 1.0)
    and AVISOS == [],
    f"{ms_om_reg.get('alimento')} {mn._eq_suplementos_dia()} {AVISOS} "
    f"{[(c, ms_comida_tot[c], ms_comida_antes[c]) for c, _e in menu_tab.MICRO_CAMPOS]}")

# 11t) el Triple Strength Fish Oil 60 cápsulas (1 cápsula = 1,8 g) suma su
# energía y su grasa, y la congruencia lista los tres suplementos de la Comida
ms_om_ts60 = ms_om_por_nombre[
    "Omega 3 Triple Strength Fish Oil GNC 60 cápsulas (1.8 g por cápsula)"]
mn.alimento_var.set(ms_om_ts60[0])
app.update()
mn.eq_var.set("1")
ms_comida_antes = mn._sumar(mn.datos["Lunes"]["alimentos"][1])
AVISOS.clear()
mn._agregar_ingrediente()
app.update()
ms_comida = mn.datos["Lunes"]["alimentos"][1]
ms_comida_tot = mn._sumar(ms_comida)
ms_om_reg = ms_comida[-1]
ms_omega = ms_omega_bd[ms_om_ts60[0]]
eq.dist_datos = {"Lunes": {"valores": [[0, 0], [0, 0]] + [[0, 0]] * 15}}
mn._actualizar_congruencia()
ms_cong = [tuple(mn.cong_tree.item(i, "values"))
           for i in mn.cong_tree.get_children()]
eq.dist_datos = {}
mn._actualizar_congruencia()
chequear_cierre(
    "11t. el Triple Strength Fish Oil 60 cápsulas (1 porción = 1 cápsula, "
    "1,8 g) suma 15 kcal y 1,5 g de lípidos a la Comida y al día; la "
    "congruencia lista la creatina, la whey, el DHA Xtra y el Triple "
    "Strength con sus porciones, y el cuadro de equivalentes trae sus "
    "nombres cortos",
    ms_om_reg["alimento"] == ms_om_ts60[0]
    and ms_om_reg["eq_cantidad"] == 1.0
    and all(ms_om_reg[c] == ms_omega[c] for c, _e in menu_tab.MICRO_CAMPOS)
    and all(abs(ms_comida_tot[c] - ms_comida_antes[c] - ms_omega[c]) < 1e-9
            for c, _e in menu_tab.MICRO_CAMPOS)
    and abs(ms_comida_tot["energia_kcal"]
            - (ms_comida_antes["energia_kcal"] + 15.0)) < 1e-9
    and abs(ms_comida_tot["lipidos_g"]
            - (ms_comida_antes["lipidos_g"] + 1.5)) < 1e-9
    and ("Desayuno", "Creatina Birdman", "—", "2", "10 g") in ms_cong
    and ("Comida", "Whey chocolate (GNC)", "—", "1", "33 g") in ms_cong
    and ("Comida", "DHA Xtra (Nordic Naturals)", "—", "1", "2 cápsulas")
    in ms_cong
    and ("Comida", "Triple Strength 60 cáps (GNC)", "—", "1", "1 cápsula")
    in ms_cong
    and mn._eq_suplementos_dia()
    == [("Creatina Birdman", 2.0), ("Whey chocolate (GNC)", 1.0),
        ("DHA Xtra (Nordic Naturals)", 1.0),
        ("Triple Strength 60 cáps (GNC)", 1.0)]
    and [tuple(mn.eq_tree.item(i, "values"))
         for i in mn.eq_tree.get_children()][-2:]
    == [("DHA Xtra (Nordic Naturals)", "1"),
        ("Triple Strength 60 cáps (GNC)", "1")]
    and AVISOS == [],
    f"{ms_om_reg.get('alimento')} {ms_cong} {mn._eq_suplementos_dia()} "
    f"{AVISOS}")

# 11u) impresión: los dos omega 3 salen con su porción en el formato SMAE y
# con sus porciones y gramos en el semanal
ms_pdf = {"smae": TMP / "humo_menu_omega_smae.pdf",
          "menusemanal1": TMP / "humo_menu_omega_semanal.pdf"}
ms_abiertos = []
ms_orig3 = (mn._elegir_formato_semanal, menus_print.abrir_para_imprimir,
            menus_print.ruta_temporal_pdf)
mn._elegir_formato_semanal = lambda padre=None: ms_cola.pop(0)
menus_print.abrir_para_imprimir = ms_abiertos.append
menus_print.ruta_temporal_pdf = lambda nombre: str(ms_ruta[-1])
try:
    for ms_formato, ms_ruta_pdf in ms_pdf.items():
        ms_cola.append(ms_formato)
        ms_ruta.append(ms_ruta_pdf)
        mn.imprimir()
        app.update()
finally:
    (mn._elegir_formato_semanal, menus_print.abrir_para_imprimir,
     menus_print.ruta_temporal_pdf) = ms_orig3
ms_texto_smae = "".join("".join(p.extract_text() for p in PdfReader(
    str(ms_pdf["smae"])).pages).split())
ms_texto_semanal = "".join("".join(p.extract_text() for p in PdfReader(
    str(ms_pdf["menusemanal1"])).pages).split())
ms_dha_sin = "".join(ms_om_dha[0].split())
ms_ts60_sin = "".join(ms_om_ts60[0].split())
chequear_cierre(
    "11u. impresión: el DHA Xtra y el Triple Strength 60 cápsulas salen con "
    "su porción («2 cápsulas» y «1 cápsula») y sus kcal en el formato SMAE, "
    "y con sus porciones y gramos en el semanal",
    ms_abiertos == [str(ms_pdf["smae"]), str(ms_pdf["menusemanal1"])]
    and ms_dha_sin + "2cápsulas11.00kcal" in ms_texto_smae
    and ms_ts60_sin + "1cápsula15.00kcal" in ms_texto_smae
    and "2cápsulas" + ms_dha_sin in ms_texto_semanal
    and "1cápsula" + ms_ts60_sin in ms_texto_semanal,
    f"{ms_abiertos} {ms_texto_smae[:500]}")

# ---------------------------------------------------------------- 11v) despliegue del suplemento
# «Suplemento» sigue siendo una sola entrada del subgrupo, pero su
# despliegue se abre en tres listas —Proteína, Creatina y Omega 3— porque
# la completa es muy larga (pedido del autor del 24 dic: «en el despliegue
# de suplemento solo es el despliegue no crear subgrupos de proteína
# creatina y omega 3 eso es por que es muy grande la lista»). Dentro de una
# lista, arriba están las otras dos para saltar a ellas.
mn.tiempo_var.set("Comida")
mn._render_tiempo()
mn.subgrupo_var.set(MS_GRUPO)
mn._cargar_alimentos_subgrupo()
app.update()
ms_flecha = menu_tab._FLECHA_LISTA
ms_listas = ["Proteína", "Creatina", "Omega 3"]
ms_sup_bd = database.get_smae_alimentos_por_grupo(MS_GRUPO)
ms_por_lista = {l: [a["alimento"] for a in ms_sup_bd
                    if menu_tab._categoria_suplemento(a["alimento"]) == l]
                for l in ms_listas}
ms_des = {"inicio": list(mn.alimento_combo["values"]),
          "etiqueta inicio": mn.rest_label.cget("text")}
for ms_lista in ms_listas:
    mn.alimento_var.set(ms_lista + ms_flecha)
    mn._al_elegido()          # lo que hace el <<ComboboxSelected>>
    app.update()
    ms_des[ms_lista] = list(mn.alimento_combo["values"])
    ms_des[ms_lista + " reabrir"] = mn.alimento_combo.instate(["pressed"])
    mn.alimento_combo.tk.call("ttk::combobox::Unpost", str(mn.alimento_combo))
    app.update()
    ms_des[ms_lista + " etiqueta"] = mn.rest_label.cget("text")
chequear_cierre(
    "11v. despliegue del suplemento: «Suplemento» sigue siendo una sola "
    "entrada del subgrupo y, al elegirla, su despliegue se abre en tres "
    "listas (Proteína ▸, Creatina ▸, Omega 3 ▸); elegir una la reabre sola "
    "con sus suplementos y arriba las otras dos: Proteína 31 (8 whey + 23 "
    "aisladas), Creatina 3 y Omega 3 5",
    ms_des["inicio"] == [l + ms_flecha for l in ms_listas]
    and ms_des["etiqueta inicio"]
    == "Elige una lista: Proteína, Creatina u Omega 3"
    and [len(v) for v in ms_por_lista.values()] == [31, 3, 5]
    and sum(ms_des[l] == [o + ms_flecha for o in ms_listas if o != l]
            + ms_por_lista[l] for l in ms_listas) == 3
    and all(ms_des[l + " reabrir"] for l in ms_listas)
    and all(ms_des[l + " etiqueta"] == f"Elige un suplemento de {l}"
            for l in ms_listas),
    f"{ms_des['inicio']} {ms_des['etiqueta inicio']} "
    f"{[len(ms_des[l]) for l in ms_listas]} "
    f"{[ms_des[l + ' etiqueta'] for l in ms_listas]}")

# 11w) volver a elegir «Suplemento» regresa a las tres listas, y escribir en
# el campo busca en todos los suplementos
mn.subgrupo_var.set("Verduras")
mn._cargar_alimentos_subgrupo()
mn.subgrupo_var.set(MS_GRUPO)
mn._cargar_alimentos_subgrupo()
ms_volver = (list(mn.alimento_combo["values"]), mn._nivel_suplemento)
mn.alimento_var.set("isopure")
mn._filtrar_alimentos()
ms_buscar = list(mn.alimento_combo["values"])
mn.alimento_var.set("")
mn._filtrar_alimentos()
chequear_cierre(
    "11w. volver a elegir «Suplemento» en el subgrupo regresa a las tres "
    "listas, y escribir en el campo busca en todos los suplementos (isopure → "
    "12); al borrar, vuelven las listas",
    ms_volver == ([l + ms_flecha for l in ms_listas], None)
    and len(ms_buscar) == 12
    and all("isopure" in n.lower() for n in ms_buscar)
    and list(mn.alimento_combo["values"]) == [l + ms_flecha for l in ms_listas],
    f"{ms_volver} {len(ms_buscar)}")

# 11x) las dos creatinas nuevas —pedido del autor del 24 dic: «incluye 2
# marcas más de monohidrato de creatina de venta en Mexico»— están en
# «Creatina» sin energía; la de GNC (porción de 5,1 g) se agrega y se cuenta
# aparte de la de Birdman
ms_cr = {a["alimento"]: a for a in ms_sup_bd
         if a["alimento"].startswith("Creatina")}
ms_cr_gnc = ms_cr["Creatina monohidratada (GNC Pro Performance)"]
mn.alimento_var.set("Creatina" + ms_flecha)
mn._al_elegido()
app.update()
mn.alimento_combo.tk.call("ttk::combobox::Unpost", str(mn.alimento_combo))
mn.alimento_var.set(ms_cr_gnc["alimento"])
app.update()
ms_kcal_antes = mn._sumar(mn.datos["Lunes"]["alimentos"][1])["energia_kcal"]
ms_eti_gnc = mn.rest_label.cget("text")
mn.eq_var.set("1")
AVISOS.clear()
mn._agregar_ingrediente()
app.update()
ms_cr_reg = mn.datos["Lunes"]["alimentos"][1][-1]
chequear_cierre(
    "11x. creatinas: «Creatina» trae las 3 marcas de monohidrato de venta en "
    "México (Birdman 5 g, GNC Pro Performance 5,1 g y MuscleTech 5 g), todas "
    "sin energía; la de GNC se agrega con su porción («1 porción = 5.1 g · no "
    "aporta energía») y el cuadro del día la cuenta como «Creatina GNC»",
    set(ms_cr) == {"Creatina monohidratada (Birdman)",
                   "Creatina monohidratada (GNC Pro Performance)",
                   "Creatina monohidratada (MuscleTech)"}
    and [ms_cr[n]["cantidad_sugerida"] for n in ms_cr] == [5.0, 5.1, 5.0]
    and all(not any(a[c] for c, _e in menu_tab.MICRO_CAMPOS)
            for a in ms_cr.values())
    and menu_tab._etiqueta_suplemento(ms_cr_gnc) == "Creatina GNC"
    and menu_tab._etiqueta_suplemento(
        ms_cr["Creatina monohidratada (MuscleTech)"]) == "Creatina MuscleTech"
    and ms_eti_gnc == "1 porción = 5.1 g · no aporta energía"
    and ms_cr_reg["alimento"] == ms_cr_gnc["alimento"]
    and ms_cr_reg["grupo"] == MS_GRUPO
    and ms_cr_reg["subgrupo_idx"] == menu_tab._idx_suplemento("Creatina")
    and not any(ms_cr_reg[c] for c, _e in menu_tab.MICRO_CAMPOS)
    and mn._sumar(mn.datos["Lunes"]["alimentos"][1])["energia_kcal"]
    == ms_kcal_antes
    and mn._eq_suplementos_dia()[-1] == ("Creatina GNC", 1.0)
    and [tuple(mn.eq_tree.item(i, "values"))
         for i in mn.eq_tree.get_children()][-1] == ("Creatina GNC", "1")
    and AVISOS == [],
    f"{list(ms_cr)} {ms_eti_gnc} {mn._eq_suplementos_dia()} {AVISOS}")

# 11y) una aislada suma TODOS los nutrientes de su etiqueta al tiempo y al
# día: ISO 100 cocoa pebbles (120 kcal · 25 g prot · 1 g líp · 2 g HC ·
# 1 g azúc · 1 g fibra · 200 mg Na · 220 mg K · 120 mg Ca · 1,9 mg Fe); y
# las vitaminas que declara Isopure Zero Carb vainilla (vit. A 300 µg ·
# vit. C 15 mg · ác. fólico 100 µg · 370 mg Ca · 190 mg Na · 100 mg K)
ms_aisladas = {a["alimento"]: a for a in ms_sup_bd
               if a["alimento"].startswith("Proteína aislada")}
ms_iso = next(a for a in ms_aisladas.values()
              if a["alimento"].endswith("ISO 100 cocoa pebbles"))
ms_zc = ms_aisladas["Proteína aislada de suero Isopure Zero Carb vainilla"]
mn.alimento_var.set("Proteína" + ms_flecha)
mn._al_elegido()
app.update()
mn.alimento_combo.tk.call("ttk::combobox::Unpost", str(mn.alimento_combo))
ms_ais = []
for ms_al in (ms_iso, ms_zc):
    mn.alimento_var.set(ms_al["alimento"])
    app.update()
    ms_etiqueta = mn.rest_label.cget("text")
    ms_antes = mn._sumar(mn.datos["Lunes"]["alimentos"][1])
    ms_tarjetas = {c: float(mn.cards_macro[c].cget("text"))
                   for c in ("energia_kcal", "proteina_g", "hc_g")}
    mn.eq_var.set("1")
    AVISOS.clear()
    mn._agregar_ingrediente()
    app.update()
    # las tarjetas se leen aquí (tras SU alta): más arriba se comparan con
    # las de antes de ella, y al final del ciclo ya sumaría también la otra
    ms_ais.append({
        "etiqueta": ms_etiqueta, "antes": ms_antes,
        "total": mn._sumar(mn.datos["Lunes"]["alimentos"][1]),
        "reg": mn.datos["Lunes"]["alimentos"][1][-1],
        "tarjetas": ms_tarjetas,
        "tarjetas_despues": {c: float(mn.cards_macro[c].cget("text"))
                             for c in ("energia_kcal", "proteina_g", "hc_g")},
        "avisos": list(AVISOS)})
ms_iso_r, ms_zc_r = ms_ais
chequear_cierre(
    "11y. proteínas aisladas de GNC México: «Proteína» trae las 23 (Isopure "
    "12, ISO 100 8, ON 2 y CBUM 1), todas con nombre corto; al elegirlas la "
    "etiqueta dice su porción («1 porción = 32 g · 120 kcal») y suman TODOS "
    "los nutrientes de su etiqueta al tiempo y al día: ISO 100 cocoa pebbles "
    "(120 kcal · 25 g prot · 1 g líp · 2 g HC · 1 g azúc · 1 g fibra · Na "
    "200 · K 220 · Ca 120 · Fe 1.9) y las vitaminas de Isopure Zero Carb "
    "vainilla (vit. A 300 µg · vit. C 15 mg · ác. fólico 100 µg)",
    len(ms_aisladas) == 23
    and all(menu_tab._etiqueta_suplemento(a) != a["alimento"]
            for a in ms_aisladas.values())
    and ms_iso_r["etiqueta"] == "1 porción = 32 g · 120 kcal"
    and ms_zc_r["etiqueta"] == "1 porción = 31 g · 100 kcal"
    and all(r["reg"]["alimento"] == a["alimento"]
            and r["reg"]["grupo"] == MS_GRUPO
            and r["reg"]["subgrupo_idx"] == menu_tab._idx_suplemento("Proteína")
            and all(r["reg"][c] == a[c] for c, _e in menu_tab.MICRO_CAMPOS)
            and all(abs(r["total"][c] - r["antes"][c] - a[c]) < 1e-9
                    for c, _e in menu_tab.MICRO_CAMPOS)
            and all(abs(r["tarjetas_despues"][c] - (r["tarjetas"][c] + a[c]))
                    < 1e-6
                    for c in ("energia_kcal", "proteina_g", "hc_g"))
            for r, a in zip(ms_ais, (ms_iso, ms_zc)))
    and (ms_iso["energia_kcal"], ms_iso["proteina_g"], ms_iso["lipidos_g"],
         ms_iso["hc_g"], ms_iso["azucar_g"], ms_iso["fibra_g"],
         ms_iso["sodio_mg"], ms_iso["potasio_mg"], ms_iso["calcio_mg"],
         ms_iso["hierro_mg"]) == (120.0, 25.0, 1.0, 2.0, 1.0, 1.0,
                                  200.0, 220.0, 120.0, 1.9)
    and (ms_zc["vitamina_a_ug"], ms_zc["vitamina_c_mg"], ms_zc["acido_folico_ug"],
         ms_zc["calcio_mg"], ms_zc["sodio_mg"], ms_zc["potasio_mg"])
    == (300.0, 15.0, 100.0, 370.0, 190.0, 100.0)
    and ms_iso_r["avisos"] == [] and ms_zc_r["avisos"] == [],
    f"{len(ms_aisladas)} {ms_iso_r['etiqueta']} | {ms_zc_r['etiqueta']} "
    f"{[(c, round(ms_iso_r['total'][c] - ms_iso_r['antes'][c], 3), round(ms_zc_r['total'][c] - ms_zc_r['antes'][c], 3)) for c, _e in menu_tab.MICRO_CAMPOS]} "
    f"{ms_iso_r['avisos']} {ms_zc_r['avisos']}")

# 11z) la congruencia y las dos impresiones traen la creatina de GNC y las
# dos aisladas con sus porciones
eq.dist_datos = {"Lunes": {"valores": [[0, 0], [0, 0]] + [[0, 0]] * 15}}
mn._actualizar_congruencia()
ms_cong = [tuple(mn.cong_tree.item(i, "values"))
           for i in mn.cong_tree.get_children()]
eq.dist_datos = {}
mn._actualizar_congruencia()
ms_pdf = {"smae": TMP / "humo_menu_aisladas_smae.pdf",
          "menusemanal1": TMP / "humo_menu_aisladas_semanal.pdf"}
ms_abiertos = []
ms_orig4 = (mn._elegir_formato_semanal, menus_print.abrir_para_imprimir,
            menus_print.ruta_temporal_pdf)
mn._elegir_formato_semanal = lambda padre=None: ms_cola.pop(0)
menus_print.abrir_para_imprimir = ms_abiertos.append
menus_print.ruta_temporal_pdf = lambda nombre: str(ms_ruta[-1])
try:
    for ms_formato, ms_ruta_pdf in ms_pdf.items():
        ms_cola.append(ms_formato)
        ms_ruta.append(ms_ruta_pdf)
        mn.imprimir()
        app.update()
finally:
    (mn._elegir_formato_semanal, menus_print.abrir_para_imprimir,
     menus_print.ruta_temporal_pdf) = ms_orig4
ms_texto_smae = "".join("".join(p.extract_text() for p in PdfReader(
    str(ms_pdf["smae"])).pages).split())
ms_texto_semanal = "".join("".join(p.extract_text() for p in PdfReader(
    str(ms_pdf["menusemanal1"])).pages).split())
ms_iso_sin = "".join(ms_iso["alimento"].split())
ms_zc_sin = "".join(ms_zc["alimento"].split())
ms_cr_gnc_sin = "".join(ms_cr_gnc["alimento"].split())
chequear_cierre(
    "11z. la congruencia lista la creatina de GNC y las dos aisladas con sus "
    "porciones y gramos («5.1 g», «32 g», «31 g»), y las dos impresiones las "
    "traen con su porción y sus kcal (SMAE) y con sus gramos (semanal)",
    ("Comida", "Creatina GNC", "—", "1", "5.1 g") in ms_cong
    and ("Comida", "ISO 100 cocoa pebbles", "—", "1", "32 g") in ms_cong
    and ("Comida", "Zero Carb vainilla (Isopure)", "—", "1", "31 g") in ms_cong
    and ("Desayuno", "Creatina Birdman", "—", "2", "10 g") in ms_cong
    and ms_abiertos == [str(ms_pdf["smae"]), str(ms_pdf["menusemanal1"])]
    and ms_iso_sin + "32g120.00kcal" in ms_texto_smae
    and ms_zc_sin + "31g100.00kcal" in ms_texto_smae
    and "32g" + ms_iso_sin in ms_texto_semanal
    and "31g" + ms_zc_sin in ms_texto_semanal
    and "5.1g" + ms_cr_gnc_sin in ms_texto_semanal,
    f"{ms_cong} {ms_texto_smae[:300]}")

# ------------------------------------- 11ab) subgrupos de suplemento en Equivalentes
# Pedido del autor del 25 dic (en la cabecera): los suplementos entran a la
# distribución de Equivalentes como los subgrupos del SMAE. El menú del
# Lunes trae, del 11e al 11y: 2 porciones de creatina Birdman en el
# Desayuno y en la Comida la whey, el DHA Xtra, el Triple Strength 60
# cápsulas, la creatina GNC, el ISO 100 cocoa pebbles y la Isopure Zero
# Carb vainilla.
import equivalentes_print  # noqa: E402
import equivalentes_tab  # noqa: E402
import intercambiables_tab  # noqa: E402

ms_ic = app.tab_intercamb
chequear_cierre(
    "11ab. Equivalentes trae 3 subgrupos más después de los 17 del SMAE —"
    "Suplemento (Proteína 25 g) con 114 kcal · 25 g prot · 0.7 g líp · 1.9 g "
    "HC, Suplemento (Creatina 5 g) sin energía y Suplemento (Omega 3 2 g) "
    "con 14 kcal · 1.5 g líp— en el mismo orden que las listas del despliegue "
    "y con índices 17, 18 y 19 en la distribución; SUGERIR no los toca y un "
    "suplemento guardado sin índice se clasifica por su nombre",
    len(equivalentes_tab.EQUIVALENTES_DATA) == 20
    and equivalentes_tab.EQUIVALENTES_DATA[17:] == [
        ("Suplemento", "Proteína 25 g", 114, 25, 0.7, 1.9),
        ("Suplemento", "Creatina 5 g", 0, 0, 0, 0),
        ("Suplemento", "Omega 3 2 g", 14, 0, 1.5, 0)]
    and equivalentes_tab.EQUIVALENTES_DATA[:17]
    == equivalentes_tab.EQUIVALENTES_SMAE
    and menu_tab.SUBGRUPOS_SUPLEMENTO
    == ["Proteína 25 g", "Creatina 5 g", "Omega 3 2 g"]
    and [menu_tab._idx_suplemento(l) for l in ms_listas] == [17, 18, 19]
    and menu_tab._idx_suplemento("Otros") is None
    and menu_tab.SUBGRUPOS_EQUIVALENTES[-3:]
    == [(17, "Proteína 25 g"), (18, "Creatina 5 g"), (19, "Omega 3 2 g")]
    and len(eq.equivalentes) == 20 and len(eq.dist_vars) == 20
    and eq._objetivo_equivalentes()[-3:] == [0, 0, 0]
    and menu_tab._sg_de({"grupo": MS_GRUPO, "alimento": ms_nombre,
                         "subgrupo_idx": None}) == 18
    and menu_tab._sg_de({"grupo": MS_GRUPO,
                         "alimento": ms_om_dha[0]}) == 19
    and menu_tab._sg_de({"grupo": "Frutas", "alimento": "Manzana",
                         "subgrupo_idx": None}) is None,
    f"{equivalentes_tab.EQUIVALENTES_DATA[17:]} "
    f"{eq._objetivo_equivalentes()}")

# en el cuadro del día, 1 equivalente de cada suplemento: suma su aporte
ms_tot_antes = dict(eq.totales_eq)
for ms_i in (17, 18, 19):
    eq.equivalentes[ms_i].set("1")
app.update()
ms_tot_eq = dict(eq.totales_eq)
chequear_cierre(
    "11ac. 1 equivalente de cada suplemento suma al total del día 128 kcal · "
    "25 g de proteína · 2.2 g de lípidos · 1.9 g de HC, y su renglón del "
    "cuadro trae el aporte por equivalente y sus totales",
    all(abs(ms_tot_eq[c] - ms_tot_antes[c] - d) < 1e-9 for c, d in (
        ("kcal", 128.0), ("prot", 25.0), ("lip", 2.2), ("hc", 1.9)))
    and tuple(eq.eq_tree.item("17", "values"))
    == ("Suplemento", "Proteína 25 g", "114", "25", "0.7", "1.9",
        "0", "1", "114.0", "25.0", "0.7", "1.9")
    and tuple(eq.eq_tree.item("18", "values"))[2:]
    == ("0", "0", "0", "0", "0", "1", "0.0", "0.0", "0.0", "0.0")
    and tuple(eq.eq_tree.item("19", "values"))[2:]
    == ("14", "0", "1.5", "0", "0", "1", "14.0", "0.0", "1.5", "0.0")
    and list(eq.eq_tree.get_children())[-4:] == ["19", "total", "objetivo", "dif"]
    and tuple(eq.eq_tree.item("total", "values"))[-4:]
    == tuple(f"{ms_tot_eq[k]:.1f}" for k in ("kcal", "prot", "lip", "hc")),
    f"{ms_tot_antes} {ms_tot_eq} {eq.eq_tree.item('17', 'values')}")

# el cuadro del día queda como la distribución que sigue (Proteína 1,
# Creatina 2 y Omega 3 2) para que la tabla no marque diferencias
eq.equivalentes[18].set("2")
eq.equivalentes[19].set("2")

# en la distribución del Lunes, como se escribe en las celdas: Proteína 1 y
# Omega 3 2 en la Comida, Creatina 2 en el Desayuno; y a su platillo (Pollo
# con arroz) lo suyo: 1 de Cereales sin grasa y 1 de AOA MBAG en el Desayuno
eq._cambiar_dia("Lunes")
eq.num_tiempos_var.set("2")
eq.reconstruir_tabla_distribucion()
for ms_fila in eq.dist_vars:
    for ms_var in ms_fila:
        ms_var.set("0")
eq.dist_nombres_vars[0].set("Desayuno")
eq.dist_nombres_vars[1].set("Comida")
eq.dist_vars[2][0].set("1")
eq.dist_vars[5][0].set("1")
eq.dist_vars[17][1].set("1")
eq.dist_vars[18][0].set("2")
eq.dist_vars[19][1].set("2")
eq.equivalentes[2].set("1")
eq.equivalentes[5].set("1")
app.update()
ms_filas_dist = [w.cget("text") for w in eq.dist_frame.winfo_children()
                 if w.winfo_class() == "Label"
                 and int(w.grid_info()["column"]) == 0]
chequear_cierre(
    "11ad. lo escrito en las celdas de la distribución queda registrado "
    "desde el momento (sin cambiar de día ni guardar): el Lunes trae 20 "
    "renglones —Proteína 1 y Omega 3 2 en la Comida, Creatina 2 en el "
    "Desayuno—, la tabla los nombra «Suplemento (Proteína 25 g)», "
    "«Suplemento (Creatina 5 g)» y «Suplemento (Omega 3 2 g)» con sus "
    "totales, y las kcal de cada tiempo suman también las de los suplementos "
    "(Desayuno 110 = 70 + 40; Comida 142 = 114 + 2 × 14)",
    len(eq.dist_datos["Lunes"]["valores"]) == 20
    and eq.dist_datos["Lunes"]["valores"][17:] == [["0", "1"], ["2", "0"], ["0", "2"]]
    and [(i, v) for i, v in enumerate(eq.dist_datos["Lunes"]["valores"][:17])
         if v != ["0", "0"]] == [(2, ["1", "0"]), (5, ["1", "0"])]
    and ms_filas_dist[-3:] == ["Suplemento (Proteína 25 g)",
                               "Suplemento (Creatina 5 g)",
                               "Suplemento (Omega 3 2 g)"]
    and len(ms_filas_dist) == 20
    and [eq.dist_totales_labels[i].cget("text") for i in (17, 18, 19)]
    == ["1", "2", "2"]
    and [eq.dist_diferencia_labels[i].cget("text") for i in (17, 18, 19)]
    == ["0", "0", "0"]
    and [lbl.cget("text") for lbl in eq.dist_kcal_labels] == ["110.0", "142.0"],
    f"{eq.dist_datos.get('Lunes')} {ms_filas_dist} "
    f"{[lbl.cget('text') for lbl in eq.dist_kcal_labels]}")

# Menús (el tiempo actual es la Comida): cada suplemento cuenta para su
# subgrupo como los del SMAE
mn._render_tiempo()
app.update()
mn._actualizar_congruencia()
ms_cong = [tuple(mn.cong_tree.item(i, "values"))
           for i in mn.cong_tree.get_children()]
ms_eq_dia = [tuple(mn.eq_tree.item(i, "values"))
             for i in mn.eq_tree.get_children()]
chequear_cierre(
    "11ae. en Menús los suplementos cuentan para su subgrupo: la congruencia "
    "lista «Creatina 5 g» Completo (2 de 2) en el Desayuno, «Omega 3 2 g» "
    "Completo (2 de 2) en la Comida y «Proteína 25 g» Sobra 2 (3 porciones "
    "para 1); la creatina GNC de la Comida, sin equivalentes ahí, no se "
    "compara; el cuadro del día suma cada subgrupo y sigue listando cada "
    "producto, y la revisión del día marca lo que se pasa",
    ("Desayuno", "Creatina 5 g", "2", "2", "Completo") in ms_cong
    and ("Comida", "Omega 3 2 g", "2", "2", "Completo") in ms_cong
    and ("Comida", "Proteína 25 g", "1", "3", "Sobra 2") in ms_cong
    and not any(f[0] == "Comida" and f[1] == "Creatina 5 g" for f in ms_cong)
    and ("Comida", "Creatina GNC", "—", "1", "5.1 g") in ms_cong
    and ms_eq_dia[17:20] == [("Proteína 25 g", "3"), ("Creatina 5 g", "3"),
                             ("Omega 3 2 g", "2")]
    and [tuple(f) for f in ms_eq_dia[20:]] == [
        ("Creatina Birdman", "2"), ("Whey chocolate (GNC)", "1"),
        ("DHA Xtra (Nordic Naturals)", "1"),
        ("Triple Strength 60 cáps (GNC)", "1"), ("Creatina GNC", "1"),
        ("ISO 100 cocoa pebbles", "1"), ("Zero Carb vainilla (Isopure)", "1")]
    and mn._revisar_presupuestos_dia() == "• Comida: excede: Proteína 25 g (+2.00)"
    and mn._diagnostico_subgrupos() == ([], ["Proteína 25 g: excede +2.00 eq"]),
    f"{ms_cong} {ms_eq_dia[17:]} {mn._revisar_presupuestos_dia()} "
    f"{mn._diagnostico_subgrupos()}")

mn.alimento_var.set(ms_whey_nombre)
app.update()
ms_eti_exceso = (mn.rest_label.cget("text"), mn.rest_label.cget("fg"))
AVISOS.clear()
mn._agregar_ingrediente()
app.update()
chequear_cierre(
    "11af. con el presupuesto pasado, la etiqueta del selector lo dice en "
    "naranja («1 porción = 33 g · 121 kcal · EXCEDE 2.00 de 1.0») y + AÑADIR "
    "de otra proteína se detiene con el aviso del subgrupo «Proteína 25 g»",
    ms_eti_exceso == ("1 porción = 33 g · 121 kcal · EXCEDE 2.00 de 1.0",
                      "#FF6D00")
    and len(AVISOS) == 1 and AVISOS[0][0] == "showwarning"
    and "El subgrupo Proteína 25 g excede el presupuesto" in AVISOS[0][1][1]
    and len(mn.datos["Lunes"]["alimentos"][1]) == 6,
    f"{ms_eti_exceso} {AVISOS} {len(mn.datos['Lunes']['alimentos'][1])}")

mn.tiempo_var.set("Desayuno")
mn._render_tiempo()
mn.alimento_var.set("Creatina" + ms_flecha)
mn._al_elegido()
app.update()
mn.alimento_combo.tk.call("ttk::combobox::Unpost", str(mn.alimento_combo))
mn.alimento_var.set(ms_nombre)
app.update()
chequear_cierre(
    "11ag. en el Desayuno la creatina tiene su presupuesto completo (2 de 2): "
    "la etiqueta lo dice en naranja, sin pasar a negativo, y el resumen del "
    "tiempo queda COMPLETO",
    mn.rest_label.cget("text")
    == "1 porción = 5 g · no aporta energía · (0.00 disp de 2.0)"
    and mn.rest_label.cget("fg") == "#FF6D00"
    and mn._resumen_faltantes() == "COMPLETO"
    and mn._excesos_idx() == set(),
    f"{mn.rest_label.cget('text')} {mn.rest_label.cget('fg')} "
    f"{mn._resumen_faltantes()}")

# Alimentos intercambiables: los tres subgrupos con los de su categoría
ms_ic.cargar(pid_b)
app.update()
ms_ic.dia_var.set("Lunes")
ms_ic._refrescar_todo()
ms_ic_sg = [(ms_ic.sg_tree.item(i, "text"), ms_ic.sg_tree.item(i, "values")[0])
            for i in ms_ic.sg_tree.get_children()]
ms_ic_n = {}
for ms_i, ms_l in ((18, "Creatina"), (19, "Omega 3"), (17, "Proteína")):
    ms_ic.sg_tree.selection_set(str(ms_i))
    ms_ic._refrescar_alimentos()
    ms_ic_n[ms_l] = len(ms_ic._alimentos_actual)
ms_ic_proteinas = list(ms_ic._alimentos_actual)
ms_ic_pdf = TMP / "humo_intercambiables_suplemento.pdf"
intercambiables_tab.generar_pdf_intercambiables(
    str(ms_ic_pdf), pac_b, "Lunes", [("Proteína 25 g", 1, ms_ic_proteinas)])
chequear_cierre(
    "11ah. Alimentos intercambiables lista «Proteína 25 g» (1), «Creatina 5 "
    "g» (2) y «Omega 3 2 g» (2) después de los del platillo, con los "
    "suplementos de su categoría (31, 3 y 5), y su PDF trae la sección con "
    "ellos",
    ms_ic_sg == [("Cereales s/g", "1"), ("AOA MBAG", "1"),
                 ("Proteína 25 g", "1"), ("Creatina 5 g", "2"),
                 ("Omega 3 2 g", "2")]
    and ms_ic_n == {"Proteína": 31, "Creatina": 3, "Omega 3": 5}
    and all(a["grupo"] == MS_GRUPO for a in ms_ic_proteinas)
    and all(menu_tab._categoria_suplemento(a["alimento"]) == "Proteína"
            for a in ms_ic_proteinas)
    and "Proteína 25 g — 1 equivalentes" in _texto_pdf(ms_ic_pdf)
    and "Whey chocolate" not in _texto_pdf(ms_ic_pdf)
    and ms_whey_sin in "".join(_texto_pdf(ms_ic_pdf).split()),
    f"{ms_ic_sg} {ms_ic_n} {_texto_pdf(ms_ic_pdf)[:300]}")

# el PDF de Equivalentes trae los tres subgrupos con su aporte y su
# distribución por tiempo
ms_eq_pdf = TMP / "humo_equivalentes_suplemento.pdf"
equivalentes_print.generar_pdf_equivalentes(str(ms_eq_pdf), pac_b, {
    "tee": 2500.0, "peso": 80.0, "pct_carb": 55.0, "pct_prot": 15.0,
    "pct_grasa": 30.0,
    "gramos": {"carbohidratos": 343.75, "proteina": 93.75, "grasa": 83.33},
    "totales": eq.totales_eq,
    "filas_equivalentes": [(*equivalentes_tab.EQUIVALENTES_DATA[i],
                            float(eq.equivalentes[i].get() or 0))
                           for i in range(20)],
    "dias": eq.distribuciones_dato(),
})
ms_texto_eq = "".join(_texto_pdf(ms_eq_pdf).split())
ms_frag_eq = ["Suplemento(Proteína25g)Proteína25g1141114.025.00.71.9",
              "Suplemento(Creatina5g)Creatina5g020.00.00.00.0",
              "Suplemento(Omega32g)Omega32g14228.00.03.00.0",
              "Suplemento(Proteína25g)011", "Suplemento(Creatina5g)202",
              "Suplemento(Omega32g)022"]
chequear_cierre(
    "11ai. el PDF de Equivalentes trae los tres subgrupos con su aporte por "
    "equivalente (114 · 25 · 0.7 · 1.9; 0 kcal; 14 · 0 · 1.5 · 0) y con 1, 2 "
    "y 2 equivalentes sus totales, y su distribución del día por tiempo",
    all(f in ms_texto_eq for f in ms_frag_eq),
    f"{[f for f in ms_frag_eq if f not in ms_texto_eq]} {ms_texto_eq[:400]}")

# guardar y volver a cargar
ms_guardado = eq.guardar_cambios()
eq.limpiar()
eq.cargar(pid_b)
app.update()
chequear_cierre(
    "11aj. GUARDAR guarda los 20 equivalentes y la distribución con sus 20 "
    "renglones; al volver a cargar el plan regresan los tres subgrupos de "
    "suplemento con lo repartido y sin contar como cambio",
    ms_guardado[0]
    and len(json.loads(database.get_equivalentes(pid_b)[0]["detalle"])
            ["equivalentes"]) == 20
    and [float(v.get()) for v in eq.equivalentes][17:] == [1, 2, 2]
    and eq.dist_datos["Lunes"]["valores"][17:]
    == [["0", "1"], ["2", "0"], ["0", "2"]]
    and eq.cambios_pendientes() == [],
    f"{ms_guardado} {[v.get() for v in eq.equivalentes][17:]} "
    f"{eq.dist_datos.get('Lunes', {}).get('valores', [])[-3:]}")

# un plan guardado ANTES de los subgrupos de suplemento (17 renglones)
database.insert_equivalentes({
    "paciente_id": pid_b, "tee": 2000.0, "peso": 80.0, "pct_carb": 55.0,
    "pct_prot": 15.0, "pct_grasa": 30.0, "total_kcal": 1.0, "total_prot": 1.0,
    "total_lip": 1.0, "total_hc": 1.0,
    "detalle": json.dumps({
        "equivalentes": [{"grupo": g, "subgrupo": s, "equivalentes": 2}
                         for g, s, *_x in equivalentes_tab.EQUIVALENTES_DATA[:17]],
        "dias": {"Martes": {"num_t": 2, "nombres": ["A", "B"],
                            "valores": [["1", "2"]] * 17},
                 "Miércoles": {"num_t": 2, "nombres": ["A", "B"],
                               "valores": []}}}, ensure_ascii=False)})
eq.limpiar()
for ms_v in eq.equivalentes[:3]:
    ms_v.set("7")
eq.cargar(pid_b)
app.update()
eq._cambiar_dia("Martes")
app.update()
eq._cambiar_dia("Miércoles")
app.update()
eq._cambiar_dia("Lunes")
app.update()
chequear_cierre(
    "11ak. un plan guardado antes de los subgrupos de suplemento (17 "
    "renglones) abre con los tres en cero, sus días quedan con 20 renglones "
    "y ni abrirlo ni recorrer sus días cuenta como cambio",
    [float(v.get()) for v in eq.equivalentes] == [2.0] * 17 + [0, 0, 0]
    and len(eq.dist_datos["Martes"]["valores"]) == 20
    and eq.dist_datos["Martes"]["valores"][17:] == [["0", "0"]] * 3
    and len(eq.dist_datos["Miércoles"]["valores"]) == 20
    and eq.cambios_pendientes() == [],
    f"{[v.get() for v in eq.equivalentes]} "
    f"{[len(d.get('valores', [])) for d in eq.dist_datos.values()]} "
    f"{eq.cambios_pendientes()}")

# sin equivalentes distribuidos para un subgrupo de suplemento (el plan
# viejo no trae el Lunes), sus porciones se agregan como siempre: sin
# límite, sin exceso ni aviso
eq._cambiar_dia("Lunes")
mn.tiempo_var.set("Desayuno")
mn._render_tiempo()
mn.alimento_var.set("Creatina" + ms_flecha)
mn._al_elegido()
app.update()
mn.alimento_combo.tk.call("ttk::combobox::Unpost", str(mn.alimento_combo))
mn.alimento_var.set(ms_cr_gnc["alimento"])
mn.eq_var.set("1")
app.update()
AVISOS.clear()
mn._agregar_ingrediente()
app.update()
ms_cong = [tuple(mn.cong_tree.item(i, "values"))
           for i in mn.cong_tree.get_children()]
chequear_cierre(
    "11al. sin equivalentes distribuidos para la creatina en el Desayuno, "
    "otra porción se agrega sin límite: sin aviso, sin exceso, sin «no "
    "distribuido», y la congruencia solo lista sus porciones",
    len(mn.datos["Lunes"]["alimentos"][0]) == 4 and AVISOS == []
    and mn.rest_label.cget("text") == "Elige un suplemento de Creatina"
    and mn.rest_label.cget("fg") == "#C6FF00"
    and mn._excesos_idx() == set()
    and mn._resumen_faltantes() == "COMPLETO"
    and not any(f[1] == "Creatina 5 g" for f in ms_cong)
    and ("Desayuno", "Creatina Birdman", "—", "2", "10 g") in ms_cong
    and ("Desayuno", "Creatina GNC", "—", "1", "5.1 g") in ms_cong,
    f"{len(mn.datos['Lunes']['alimentos'][0])} {AVISOS} "
    f"{mn.rest_label.cget('text')} {ms_cong}")
mn.tiempo_var.set("Comida")

# DISTRIBUIR no pierde equivalentes: redondeando tiempo por tiempo, 1
# equivalente quedaba en 0 en todos los tiempos (pasa siempre con los
# suplementos: 1 proteína o 1 dosis al día)
eq.num_tiempos_var.set("4")
eq.reconstruir_tabla_distribucion()
eq.equivalentes[2].set("7")
for ms_i in (17, 18, 19):
    eq.equivalentes[ms_i].set("1")
eq.distribuir_automatico()
app.update()
chequear_cierre(
    "11am. DISTRIBUIR reparte sin perder equivalentes: 1 de Proteína 25 g, 1 "
    "de Creatina 5 g y 1 de Omega 3 2 g van enteros al tiempo de mayor "
    "porcentaje (la Comida) —redondeando tiempo por tiempo quedaban en 0 en "
    "los cuatro—, y un subgrupo con varios se reparte como siempre (7 de "
    "Cereales sin grasa → 2 · 1 · 2 · 2)",
    [eq.dist_datos["Lunes"]["valores"][i] for i in (17, 18, 19)]
    == [["0", "0", "1", "0"]] * 3
    and eq.dist_datos["Lunes"]["valores"][2] == ["2", "1", "2", "2"]
    and eq.dist_datos["Lunes"]["num_t"] == 4
    and equivalentes_tab._repartir(1, [0.25, 0.15, 0.30, 0.30])
    == [0, 0, 1, 0]
    and all(sum(equivalentes_tab._repartir(t, p)) == t
            for t in range(0, 30)
            for p in ([0.30, 0.35, 0.35], [0.25, 0.15, 0.30, 0.30],
                      [0.25, 0.10, 0.30, 0.10, 0.25],
                      [0.20, 0.10, 0.30, 0.10, 0.20, 0.10], [1 / 7] * 7)),
    f"{[eq.dist_datos['Lunes']['valores'][i] for i in (2, 17, 18, 19)]}")

# 11an) los botones de Equivalentes oprimidos de verdad (buscados por su
# texto en la interfaz): GUARDAR, IMPRIMIR y GUARDAR PDF. Los PDF van a la
# carpeta temporal y no se abre Acrobat.
def ms_boton(tab, texto):
    return next((b for b in c_descendientes(tab.marco)
                 if b.winfo_class() == "Button" and b.cget("text") == texto),
                None)


ms_destinos, ms_abiertos_eq = [], []
ms_orig_eq = (equivalentes_tab.destino_reporte,
              equivalentes_print.abrir_para_imprimir)


def ms_destino_eq(ruta_estandar, guardar=False, parent=None):
    ms_destinos.append(bool(guardar))
    return str(TMP / f"humo_equivalentes_boton_{len(ms_destinos)}.pdf")


equivalentes_tab.destino_reporte = ms_destino_eq
equivalentes_print.abrir_para_imprimir = ms_abiertos_eq.append
ms_botones_eq = {}
try:
    for ms_texto in ("GUARDAR", "IMPRIMIR", "GUARDAR PDF"):
        ms_b = ms_boton(eq, ms_texto)
        AVISOS.clear()
        if ms_b is not None:
            ms_b.invoke()
            app.update()
        ms_botones_eq[ms_texto] = {
            "boton": ms_b is not None,
            "guardar": list(ms_destinos), "abiertos": list(ms_abiertos_eq),
            "avisos": list(AVISOS)}
finally:
    (equivalentes_tab.destino_reporte,
     equivalentes_print.abrir_para_imprimir) = ms_orig_eq
ms_plan_botones = json.loads(database.get_equivalentes(pid_b)[0]["detalle"])
ms_txt_eq = {}
for ms_texto in ("IMPRIMIR", "GUARDAR PDF"):
    ms_ruta = Path(ms_botones_eq[ms_texto]["abiertos"][-1])
    ms_txt_eq[ms_texto] = "".join(_texto_pdf(ms_ruta).split()) \
        if ms_ruta.is_file() else ""
ms_frag_eq_botones = [
    "Suplemento(Proteína25g)Proteína25g1141114.025.00.71.9",
    "Suplemento(Creatina5g)Creatina5g010.00.00.00.0",
    "Suplemento(Omega32g)Omega32g14114.00.01.50.0",
    "Suplemento(Proteína25g)00101", "Suplemento(Creatina5g)00101",
    "Suplemento(Omega32g)00101"]
chequear_cierre(
    "11an. los botones GUARDAR, IMPRIMIR y GUARDAR PDF de Equivalentes "
    "oprimidos de verdad: GUARDAR deja los 20 equivalentes (los 3 de "
    "suplemento con 1) y la distribución con sus 20 renglones; IMPRIMIR usa "
    "la ruta estándar y GUARDAR PDF pide la de guardado, y los dos PDF "
    "traen los tres subgrupos con su aporte (114 · 25 · 0.7 · 1.9; 0 kcal; "
    "14 · 0 · 1.5 · 0) y su reparto del día",
    ms_botones_eq["GUARDAR"]["boton"]
    and ms_botones_eq["GUARDAR"]["guardar"] == []
    and any(a[0] == "showinfo" and "guardada" in a[1][1]
            for a in ms_botones_eq["GUARDAR"]["avisos"])
    and len(ms_plan_botones["equivalentes"]) == 20
    and [(e["grupo"], e["subgrupo"], e["equivalentes"])
         for e in ms_plan_botones["equivalentes"][17:]]
    == [("Suplemento", "Proteína 25 g", 1.0), ("Suplemento", "Creatina 5 g", 1.0),
        ("Suplemento", "Omega 3 2 g", 1.0)]
    and len(ms_plan_botones["dias"]["Lunes"]["valores"]) == 20
    and ms_plan_botones["dias"]["Lunes"]["valores"][17:] == [["0", "0", "1", "0"]] * 3
    and all(ms_botones_eq[t]["boton"] for t in ("IMPRIMIR", "GUARDAR PDF"))
    and ms_botones_eq["IMPRIMIR"]["guardar"] == [False]
    and ms_botones_eq["GUARDAR PDF"]["guardar"] == [False, True]
    and ms_botones_eq["IMPRIMIR"]["abiertos"] == ms_botones_eq["GUARDAR PDF"]["abiertos"][:1]
    and len(ms_botones_eq["GUARDAR PDF"]["abiertos"]) == 2
    and all(any(a[0] == "showinfo" for a in ms_botones_eq[t]["avisos"])
            for t in ("IMPRIMIR", "GUARDAR PDF"))
    and all(all(f in ms_txt_eq[t] for f in ms_frag_eq_botones)
            for t in ("IMPRIMIR", "GUARDAR PDF"))
    and eq.cambios_pendientes() == [],
    f"{ms_botones_eq} "
    f"{[f for f in ms_frag_eq_botones if f not in ms_txt_eq['IMPRIMIR']]}")

# 11ao) un menú guardado ANTES de los subgrupos de suplemento (renglones
# sin subgrupo_idx): al cargarlo cada suplemento recibe el de su categoría,
# no cuenta como cambio y la gráfica del PDF lo cuenta por su subgrupo
# (el menú se guarda con el formato real: tiempos y días)
ms_menu_sin_idx = {
    "tiempos": list(mn.tiempos),
    "dias": json.loads(json.dumps(mn.datos)),
}
for ms_info in ms_menu_sin_idx["dias"].values():
    for ms_lista in ms_info["alimentos"].values():
        for ms_r in ms_lista:
            if menu_tab._es_suplemento(ms_r):
                ms_r["subgrupo_idx"] = None
assert any(menu_tab._es_suplemento(ms_r)
           for ms_info in ms_menu_sin_idx["dias"].values()
           for ms_lista in ms_info["alimentos"].values() for ms_r in ms_lista)
database.guardar_menu(pid_b, json.dumps(ms_menu_sin_idx, ensure_ascii=False))
mn.cargar(pid_b)
app.update()
ms_idx_cargados = sorted(
    ms_r.get("subgrupo_idx")
    for ms_info in mn.datos.values()
    for ms_lista in ms_info["alimentos"].values() for ms_r in ms_lista
    if menu_tab._es_suplemento(ms_r))
ms_todos_mn = [ms_r for ms_info in mn.datos.values()
               for ms_lista in ms_info["alimentos"].values()
               for ms_r in ms_lista]
chequear_cierre(
    "11ao. al cargar un menú guardado antes de los subgrupos de suplemento, "
    "cada uno recibe el subgrupo de su categoría (3 creatinas, 3 proteínas y "
    "2 omega 3 → 18, 17 y 19), no cuenta como cambio y la gráfica de "
    "equivalentes del PDF los cuenta por sus subgrupos (4 · 3 · 2 porciones)",
    ms_idx_cargados == [17, 17, 17, 18, 18, 18, 19, 19]
    and mn.cambios_pendientes() == []
    and menus_print._grafica_equivalentes(ms_todos_mn, menu_tab.SUBGRUPOS_CORTO)
    == ([1.0 if i in (2, 5) else 0.0 for i in range(17)] + [3.0, 4.0, 2.0],
        list(menu_tab.SUBGRUPOS_CORTO) + ["Proteína 25 g", "Creatina 5 g",
                                          "Omega 3 2 g"]),
    f"{ms_idx_cargados} {mn.cambios_pendientes()} "
    f"{menus_print._grafica_equivalentes(ms_todos_mn, menu_tab.SUBGRUPOS_CORTO)}")

# se retira el plan de prueba de Beto y la pestaña queda sin cambios
database.delete_equivalentes_paciente(pid_b)
eq.limpiar()

# Beto vuelve a su menú de antes (Café de olla + Huevos revueltos)
eq.dist_datos = ms_dist_prev
database.guardar_menu(pid_b, json.dumps(viejo, ensure_ascii=False))
mn.cargar(pid_b)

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
