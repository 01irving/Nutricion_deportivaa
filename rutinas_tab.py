import io
import json
import os
import sqlite3
import re
import unicodedata
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk, simpledialog

try:  # Tk nativo solo decodifica PNG/GIF; Pillow permite leer el JPEG guardado en la BD
    from PIL import Image, ImageTk
except Exception:  # pragma: no cover - entorno sin Pillow
    Image = None
    ImageTk = None

import calentamiento_print
import cambios
import database
import estiramientos_print
import rutina_print
from estiramientos_tab import DURACIONES, MOMENTOS
from impresion_utils import destino_reporte
from rutas import base_dir

NEGRO = "#121212"
GRIS_OSCURO = "#1E1E1E"
GRIS = "#2C2C2C"
NEON = "#C6FF00"
NARANJA = "#FF6D00"
BLANCO = "#F5F5F5"
GRIS_TEXTO = "#B0B0B0"

RUTA_IMAGENES = os.path.join(base_dir(), "assets", "rutinas")
CATALOGOS_JSON = {
    "hombros": "hombros_ejercicios.json",
    "brazos": "brazos_ejercicios.json",
    "piernas": "piernas_ejercicios.json",
    "espalda": "espalda_ejercicios.json",
    "gluteos": "gluteos_ejercicios.json",
    "pectorales": "pectorales_ejercicios.json",
    "abdominales": "abdominales_ejercicios.json",
}
GRUPOS_PREFERIDOS = ("hombros", "brazos", "pectorales", "espalda", "piernas", "gluteos", "abdominales")
GRUPOS_ETIQUETAS = {"gluteos": "Glúteos"}

TAMANO_IMG_RESPALDO = (560, 380)

# Días de la rutina semanal (mismo orden que la pestaña Menús)
DIAS_SEMANA = (
    "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo",
)

# Opción del desplegable de Sesión que marca el día como descanso.
OPCION_DESCANSO = "— Día de descanso —"

# Duraciones que se pueden poner a un ejercicio del calentamiento
CALENT_DURACIONES = ("30 s", "45 s", "60 s", "75 s", "90 s", "2 min", "3 min")

# Primera opción del desplegable de rutinas de calentamiento: es el rótulo,
# no una rutina (así no hay ninguna elegida al abrir la pestaña)
CALENT_SIN_RUTINA = "Rutina predefinida…"

# ----------------------------------------------------------------------
# Plantillas de rutina semanal (patrón del combo "Menú:" de la pestaña
# Menús). Los ejercicios son (grupo, num, marca) del catálogo de
# rutinas_ejercicios; marca "superserie" agrupa pares que se realizan
# sin descanso entre sí. None en la semana = día de descanso.
# ----------------------------------------------------------------------
PLANTILLAS_SEMANA = (
    {
        # Pedersen et al. 2022, BMC Sports Science, Medicine and
        # Rehabilitation 14:87 — Tabla 1, grupo SPLIT: 4 sesiones
        # (2 superiores + 2 inferiores), 3 series de 8-12 RM con
        # ~1 min de descanso entre series.
        "nivel": "Principiante",
        "nombre": "Split 4 días · Tren superior / inferior (Pedersen 2022)",
        "series": "3",
        "repeticiones": "8-12",
        "descanso_series": "60",
        "sesiones": {
            "Tren superior": (
                ("espalda", "03", ""),        # Lat pulldown
                ("pectorales", "02", ""),     # Bench press
                ("espalda", "06", ""),        # Cable seated row
                ("brazos", "13", "superserie"),   # Triceps press en cable
                ("brazos", "05", "superserie"),   # Biceps curl en cable
            ),
            "Tren inferior": (
                ("piernas", "06", ""),        # Leg press
                ("espalda", "14", ""),        # Stiff-legged deadlift
                ("piernas", "09", ""),        # Leg extension
                ("gluteos", "06", ""),        # Hip thrust
            ),
        },
        "semana": {
            "Lunes": "Tren superior",
            "Martes": "Tren inferior",
            "Miércoles": None,
            "Jueves": "Tren superior",
            "Viernes": "Tren inferior",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Pedersen et al. 2022, BMC Sports Science, Medicine and
        # Rehabilitation 14:87 — Tabla 1, grupo FB (cuerpo completo):
        # los mismos ejercicios del brazo SPLIT en 2 sesiones semanales
        # (mínimo 48 h entre sesiones). 3 series con periodización
        # lineal: 12-RM sem. 1-4, 10-RM sem. 5-8 y 8-RM sem. 9-12;
        # ~1 min de descanso entre series.
        "nivel": "Principiante",
        "nombre": "Cuerpo completo 2 días · Mujeres no entrenadas (Pedersen 2022)",
        "series": "3",
        "repeticiones": "12-10-8",
        "descanso_series": "60",
        "sesiones": {
            "Cuerpo completo": (
                ("piernas", "06", ""),        # Leg press
                ("espalda", "14", ""),        # Stiff-legged deadlift
                ("piernas", "09", ""),        # Leg extension
                ("gluteos", "06", ""),        # Hip thrust
                ("espalda", "03", ""),        # Lat pulldown
                ("pectorales", "02", ""),     # Bench press
                ("espalda", "06", ""),        # Cable seated row
                ("brazos", "13", "superserie"),   # Triceps press en cable
                ("brazos", "05", "superserie"),   # Biceps curl en cable
            ),
        },
        "semana": {
            "Lunes": "Cuerpo completo",
            "Martes": None,
            "Miércoles": None,
            "Jueves": "Cuerpo completo",
            "Viernes": None,
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Zaroni et al. 2019, J Strength Cond Res — grupo TOTAL: cuerpo
        # completo 5 días consecutivos (lunes a viernes), un ejercicio
        # por grupo muscular por sesión (15 series/sesión; 15 series
        # semanales por músculo). 3 series × 10-12 RM al fallo, 60 s
        # entre series y 120 s entre ejercicios. Fue el grupo con mayor
        # ganancia de espesor muscular (flexores del codo y vasto
        # lateral) frente a la rutina dividida 1 día/semana.
        "nivel": "Intermedio",
        "nombre": "Total-body 5 días · Alta frecuencia (Zaroni 2019)",
        "series": "3",
        "repeticiones": "10-12",
        "descanso_series": "60",
        "sesiones": {
            "Cuerpo completo A": (
                ("pectorales", "10", ""),     # Incline dumbbell press
                ("brazos", "07", ""),         # Biceps curl (barra)
                ("piernas", "04", ""),        # Parallel back-squat
                ("espalda", "03", ""),        # Lat pull-down
                ("brazos", "13", ""),         # Cable triceps
            ),
            "Cuerpo completo B": (
                ("pectorales", "01", ""),     # Incline bench press
                ("brazos", "03", ""),         # Dumbbell incline curl
                ("piernas", "06", ""),        # Leg press
                ("espalda", "03", ""),        # Machine lat pull-down
                ("brazos", "17", ""),         # Nosebreaker (skullcrusher)
            ),
            "Cuerpo completo C": (
                ("pectorales", "02", ""),     # Bench press
                ("brazos", "08", ""),         # Dumbbell preacher curl
                ("piernas", "05", ""),        # Barbell split squat
                ("espalda", "05", ""),        # Neutral-grip lat pull-down
                ("brazos", "15", ""),         # Cable overhead triceps ext.
            ),
            "Cuerpo completo D": (
                ("pectorales", "05", ""),     # Incline bench press machine
                ("brazos", "09", ""),         # Barbell preacher curl
                ("piernas", "07", ""),        # Hack squat
                ("espalda", "06", ""),        # Machine close-grip seated row
                ("brazos", "14", ""),         # Cable triceps press-down
            ),
            "Cuerpo completo E": (
                ("pectorales", "05", ""),     # Bench press machine
                ("brazos", "04", ""),         # Dumbbell hammer curl
                ("espalda", "16", ""),        # Deadlift
                ("espalda", "07", ""),        # Machine wide-grip seated row
                ("brazos", "20", ""),         # Cable triceps kickback
            ),
        },
        "semana": {
            "Lunes": "Cuerpo completo A",
            "Martes": "Cuerpo completo B",
            "Miércoles": "Cuerpo completo C",
            "Jueves": "Cuerpo completo D",
            "Viernes": "Cuerpo completo E",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Hamarsland et al. 2022, Frontiers in Physiology 12:789403 —
        # grupo HF (4 sesiones): cuerpo completo pesado con volumen
        # semanal igualado al grupo de 2 sesiones (32 series). Cada
        # sesión son 8 series repartidas en 5 ejercicios; cada ejercicio
        # lleva 2 series en su sesión base y 1 en la otra (el orden se
        # rota semanalmente). Bloques de 3 semanas: 12-RM (sem. 1-3),
        # 10-RM (sem. 4-6) y 8-RM (sem. 7-9), 70% 1RM la primera sesión
        # y 4 min de descanso entre series.
        "nivel": "Avanzado",
        "nombre": "Cuerpo completo pesado 4 días · 2 vs 4 sesiones (Hamarsland 2022)",
        "series": "1-2",
        "repeticiones": "12-10-8",
        "descanso_series": "240",
        "sesiones": {
            "Cuerpo completo A": (
                ("piernas", "04", ""),        # Squat (2 series)
                ("piernas", "07", ""),        # Hack squat (1 serie)
                ("pectorales", "02", ""),     # Bench press (2 series)
                ("pectorales", "05", ""),     # Chest press máquina (1 serie)
                ("espalda", "03", ""),        # Lat pulldown (2 series)
            ),
            "Cuerpo completo B": (
                ("piernas", "07", ""),        # Hack squat (2 series)
                ("piernas", "04", ""),        # Squat (1 serie)
                ("pectorales", "05", ""),     # Chest press máquina (2 series)
                ("pectorales", "02", ""),     # Bench press (1 serie)
                ("espalda", "06", ""),        # Seated row (2 series)
            ),
        },
        "semana": {
            "Lunes": "Cuerpo completo A",
            "Martes": "Cuerpo completo B",
            "Miércoles": None,
            "Jueves": "Cuerpo completo A",
            "Viernes": "Cuerpo completo B",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Pedersen et al. 2024, European Journal of Sport Science —
        # grupo HIGH: piernas 4 días/semana, UN ejercicio por sesión
        # (sentadilla, peso muerto, sentadilla dividida y sentadilla
        # búlgara), sin más de 2 días consecutivos. Progresión de 12-RM
        # con 4 series y 2 min de descanso (sem. 1-4) a 6-RM con 5
        # series y 3 min de descanso (sem. 5-8). Ganó más fuerza máxima
        # (1-RM sentadilla) que el mismo volumen en una sola sesión.
        "nivel": "Intermedio",
        "nombre": "Piernas 4 días · Alta frecuencia (Pedersen 2024)",
        "series": "4-5",
        "repeticiones": "12RM a 6RM",
        "descanso_series": "120-180",
        "sesiones": {
            "Sentadilla trasera": (
                ("piernas", "04", ""),        # Back squat
            ),
            "Peso muerto": (
                ("espalda", "16", ""),        # Deadlift
            ),
            "Sentadilla dividida": (
                ("piernas", "05", ""),        # Split squat
            ),
            "Sentadilla búlgara": (
                ("piernas", "01", ""),        # Bulgarian squat (zancada)
            ),
        },
        "semana": {
            "Lunes": "Sentadilla trasera",
            "Martes": "Peso muerto",
            "Miércoles": None,
            "Jueves": "Sentadilla dividida",
            "Viernes": "Sentadilla búlgara",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Prieto-González et al. 2020, Arch Med Deporte 37(2):78-83 —
        # grupo FBW (principiantes): cuerpo completo 2 días (lunes y
        # miércoles) con la misma carga semanal que la rutina dividida
        # (tren superior lunes / tren inferior miércoles). 3 series por
        # ejercicio; intensidad creciente cada 2 semanas: 62% (12 reps)
        # → 72% (8 reps) → 78% (6-8 reps); descanso de 1 a 2 min. Ambas
        # estructuras mejoraron fuerza y composición corporal sin
        # diferencias entre ellas.
        "nivel": "Principiante",
        "nombre": "Cuerpo completo 2 días · Principiantes (Prieto-González 2020)",
        "series": "3",
        "repeticiones": "12-6",
        "descanso_series": "60-120",
        "sesiones": {
            "Cuerpo completo A": (
                ("pectorales", "02", ""),     # Bench press
                ("hombros", "01", ""),        # Behind the neck jerk
                ("espalda", "06", ""),        # Seated cable row
                ("pectorales", "09", ""),     # Dumbbell fly
                ("hombros", "05", ""),        # Reverse fly
                ("hombros", "06", ""),        # Dumbbell side lateral raise
                ("brazos", "13", ""),         # Triceps extension con polea
                ("brazos", "20", ""),         # Triceps kickback
                ("brazos", "01", ""),         # Dumbbell curl
                ("brazos", "08", ""),         # Scott bench biceps curl
            ),
            "Cuerpo completo B": (
                ("piernas", "06", ""),        # Leg press
                ("piernas", "09", ""),        # Quadriceps extension máquina
                ("piernas", "12", ""),        # Seated leg curl
                ("piernas", "10", ""),        # Lying leg curl
                ("abdominales", "08", ""),    # Ab crunch en máquina
                ("gluteos", "06", ""),        # Pelvic lift
                ("espalda", "19", ""),        # Back extension en máquina
                ("espalda", "18", ""),        # Back extension banco romano
                ("piernas", "20", ""),        # Seated calf raise máquina
                ("piernas", "17", ""),        # Standing calf raise máquina
            ),
        },
        "semana": {
            "Lunes": "Cuerpo completo A",
            "Martes": None,
            "Miércoles": "Cuerpo completo B",
            "Jueves": None,
            "Viernes": None,
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Carneiro et al. 2024, European Journal of Sport Science
        # 24(6):846-854 — grupo full-body (5 días, lunes a viernes):
        # 15 series por sesión (75 semanales, volumen igualado con el
        # grupo dividido); 8-12 RM al 70-80% del 1RM y 90 s de descanso.
        # Dos series para press de banca, remo, femoral, gemelos y
        # lumbar; una serie para press de piernas, sentadilla, curl con
        # barra, tríceps y elevaciones laterales. Perdió más grasa total
        # y regional (DXA) que la rutina dividida.
        "nivel": "Intermedio",
        "nombre": "Cuerpo completo 5 días · Pérdida de grasa (Carneiro 2024)",
        "series": "1-2",
        "repeticiones": "8-12",
        "descanso_series": "90",
        "sesiones": {
            "Cuerpo completo": (
                ("pectorales", "02", ""),     # Bench press (2 series)
                ("espalda", "06", ""),        # Seated row (2 series)
                ("piernas", "10", ""),        # Hamstring curl (2 series)
                ("piernas", "17", ""),        # Calf standing (2 series)
                ("espalda", "18", ""),        # Lumbar flexores/extensores
                ("piernas", "06", ""),        # Leg press (1 serie)
                ("piernas", "04", ""),        # Back squat (1 serie)
                ("brazos", "07", ""),         # Barbell curl (1 serie)
                ("brazos", "13", ""),         # Elbow extensors (1 serie)
                ("hombros", "06", ""),        # Lateral raises (1 serie)
            ),
        },
        "semana": {
            "Lunes": "Cuerpo completo",
            "Martes": "Cuerpo completo",
            "Miércoles": "Cuerpo completo",
            "Jueves": "Cuerpo completo",
            "Viernes": "Cuerpo completo",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Rotación ondulante semanal (DUP): el ACSM 2009 (Position Stand,
        # Med Sci Sports Exerc 41(3):687-708, p. 689) propone rotar cargas
        # pesadas/moderadas/ligeras — "3-5 RM, 8-10 RM y 12-15 RM en la
        # rotación" — y el modelo DUP superó a la periodización lineal en
        # fuerza en hombres entrenados (Prestes et al. 2009, J Strength
        # Cond Res, PubMed 19910831). 3 series por ejercicio, cuerpo
        # completo 3 días con los básicos; descansos según la carga.
        "nivel": "Intermedio",
        "nombre": "DUP 3 días · Pesado/Medio/Ligero (ACSM ondulante · Prestes 2009)",
        "series": "3",
        "repeticiones": "4-15",
        "descanso_series": "90-150",
        "prescripciones": {
            "Completo pesado (4-6 reps)": {
                "repeticiones": "4-6", "descanso_series": "150-180",
            },
            "Completo medio (8-10 reps)": {
                "repeticiones": "8-10", "descanso_series": "90-120",
            },
            "Completo ligero (12-15 reps)": {
                "repeticiones": "12-15", "descanso_series": "60-90",
            },
        },
        "sesiones": {
            "Completo pesado (4-6 reps)": (
                ("piernas", "06", ""),        # Leg press
                ("pectorales", "02", ""),     # Bench press
                ("espalda", "03", ""),        # Lat pulldown
                ("espalda", "06", ""),        # Cable seated row
                ("brazos", "07", ""),         # Biceps curl (barra)
                ("brazos", "13", ""),         # Triceps extension (polea)
            ),
            "Completo medio (8-10 reps)": (
                ("piernas", "06", ""),
                ("pectorales", "02", ""),
                ("espalda", "03", ""),
                ("espalda", "06", ""),
                ("brazos", "07", ""),
                ("brazos", "13", ""),
            ),
            "Completo ligero (12-15 reps)": (
                ("piernas", "06", ""),
                ("pectorales", "02", ""),
                ("espalda", "03", ""),
                ("espalda", "06", ""),
                ("brazos", "07", ""),
                ("brazos", "13", ""),
            ),
        },
        "semana": {
            "Lunes": "Completo pesado (4-6 reps)",
            "Martes": None,
            "Miércoles": "Completo medio (8-10 reps)",
            "Jueves": None,
            "Viernes": "Completo ligero (12-15 reps)",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # ACSM 2009 (Position Stand, p. 693-695): para intermedios se
        # recomienda 4 días/semana con rutina dividida (tren superior /
        # tren inferior, cada músculo 2 d/semana, evidencia B) y carga de
        # hipertrofia 70-85 % del 1RM con 8-12 reps y 1-3 series (cat. A);
        # descanso 1-2 min (cat. C).
        "nivel": "Intermedio",
        "nombre": "Superior/Inferior 4 días · Intermedio (ACSM 2009)",
        "series": "3",
        "repeticiones": "8-12",
        "descanso_series": "60-90",
        "sesiones": {
            "Tren superior": (
                ("pectorales", "02", ""),     # Bench press
                ("espalda", "03", ""),        # Lat pulldown
                ("espalda", "06", ""),        # Cable seated row
                ("hombros", "02", ""),        # Military press (barra)
                ("hombros", "06", ""),        # Lateral raises (mancuernas)
                ("brazos", "13", ""),         # Triceps extension (polea)
                ("brazos", "07", ""),         # Biceps curl (barra)
            ),
            "Tren inferior": (
                ("piernas", "04", ""),        # Back squat
                ("piernas", "06", ""),        # Leg press
                ("espalda", "14", ""),        # Stiff-legged deadlift
                ("piernas", "10", ""),        # Lying leg curl
                ("piernas", "09", ""),        # Leg extension
                ("gluteos", "06", ""),        # Hip thrust
            ),
        },
        "semana": {
            "Lunes": "Tren superior",
            "Martes": "Tren inferior",
            "Miércoles": None,
            "Jueves": "Tren superior",
            "Viernes": "Tren inferior",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Helms et al. 2018, Frontiers in Physiology 9:247 (PubMed
        # 29556315) — grupo % 1RM: hombres entrenados, 3 sesiones/semana
        # (lunes-miércoles-viernes) con sentadilla y press de banca en
        # cada sesión (rotación diaria ondulante: 8 → 6 → 4 reps),
        # 2-3 series y 5-7 min de descanso. La carga sube cada semana:
        # sem. 1 = 65/70/75 % → sem. 7 = 82.5/87.5/92.5 % del 1RM, y la
        # semana 8 es taper. La app arma las 4 semanas con el % del
        # nivel avanzado (ACSM) desde los 1RM del paciente.
        "nivel": "Avanzado",
        "nombre": "DUP 3 días · Sentadilla y banca al % 1RM (Helms 2018)",
        "series": "2-3",
        "repeticiones": "8-4",
        "descanso_series": "300",
        "prescripciones": {
            "Completo pesado (8 reps)": {
                "repeticiones": "8", "series": "2-3",
            },
            "Completo medio (6 reps)": {
                "repeticiones": "6", "series": "2-3",
            },
            "Completo ligero (4 reps)": {
                "repeticiones": "4", "series": "2-3",
            },
        },
        "sesiones": {
            "Completo pesado (8 reps)": (
                ("piernas", "04", ""),        # Back squat
                ("pectorales", "02", ""),     # Bench press
            ),
            "Completo medio (6 reps)": (
                ("piernas", "04", ""),
                ("pectorales", "02", ""),
            ),
            "Completo ligero (4 reps)": (
                ("piernas", "04", ""),
                ("pectorales", "02", ""),
            ),
        },
        "semana": {
            "Lunes": "Completo pesado (8 reps)",
            "Martes": None,
            "Miércoles": "Completo medio (6 reps)",
            "Jueves": None,
            "Viernes": "Completo ligero (4 reps)",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Schoenfeld et al. 2015, J Strength Cond Res 29(7):1821-1829
        # (PubMed 25932981) — grupo SPLIT (hombres bien entrenados, 8
        # semanas, 3 días/semana): pecho-hombros-tríceps (lunes),
        # tren inferior (miércoles) y espalda-bíceps (viernes), 7
        # ejercicios por sesión con 3 series de 8-12 RM. La estructura
        # dividida es la clásica de avanzados (cada músculo 1 d/semana
        # con volumen alto por sesión; el volumen se igualó con el grupo
        # de cuerpo completo).
        "nivel": "Avanzado",
        "nombre": "Split 3 días · Pecho-Hombro-Tríceps / Inferior / Espalda-Bíceps (Schoenfeld 2015)",
        "series": "3",
        "repeticiones": "8-12",
        "descanso_series": "90-120",
        "sesiones": {
            "Pecho-Hombro-Tríceps": (
                ("pectorales", "02", ""),     # Bench press
                ("pectorales", "01", ""),     # Incline bench press
                ("hombros", "02", ""),        # Military press (barra)
                ("pectorales", "09", ""),     # Dumbbell fly
                ("hombros", "06", ""),        # Lateral raises (mancuernas)
                ("brazos", "13", ""),         # Triceps extension (polea)
                ("brazos", "17", ""),         # Close-grip press / nosebreaker
            ),
            "Tren inferior": (
                ("piernas", "06", ""),        # Leg press
                ("piernas", "07", ""),        # Hack squat
                ("espalda", "14", ""),        # Stiff-legged deadlift
                ("piernas", "09", ""),        # Leg extension
                ("piernas", "10", ""),        # Lying leg curl
                ("piernas", "17", ""),        # Calf raise (máquina)
            ),
            "Espalda-Bíceps": (
                ("espalda", "03", ""),        # Lat pulldown
                ("espalda", "01", ""),        # Dominadas (pull-ups)
                ("espalda", "06", ""),        # Cable seated row
                ("espalda", "11", ""),        # Barbell row (remo horizontal)
                ("brazos", "07", ""),         # Biceps curl (barra)
                ("brazos", "03", ""),         # Incline dumbbell curl
            ),
        },
        "semana": {
            "Lunes": "Pecho-Hombro-Tríceps",
            "Martes": None,
            "Miércoles": "Tren inferior",
            "Jueves": None,
            "Viernes": "Espalda-Bíceps",
            "Sábado": None,
            "Domingo": None,
        },
    },
    {
        # Seo et al. 2023, Rev Cardiovasc Med 24(8) (PMC11262441) —
        # "Effects of 12 Weeks of Resistance Training on Body
        # Composition, Muscle Hypertrophy and Function, Blood Lipid
        # Level, and Hemorheological Properties in Middle-Aged Obese
        # Women": mujeres obesas de mediana edad (50±6 años, IMC 25-30)
        # sin entrenamiento previo; fuerza 12 semanas, 3 días/semana
        # (sesión de 80 min: 10 de calentamiento dinámico, 60 de fuerza
        # y 10 de estiramientos estáticos). 8 ejercicios (4 del tren
        # superior + 4 del inferior) en cuerpo completo: 3-4 series de
        # 8-10 reps al 70-80% del 1RM con 1-2 min de descanso entre
        # ejercicios; series y repeticiones suben cada 3 semanas
        # (sobrecarga progresiva). Mejoró la función muscular (par de
        # fuerza y trabajo total), la deformabilidad eritrocitaria y la
        # masa grasa frente al control. El artículo no fija el orden de
        # los ejercicios ni los días exactos: aquí van de grande a
        # pequeño, lunes-miércoles-viernes (48 h entre sesiones).
        "nivel": "Principiante",
        "nombre": "Cuerpo completo 3 días · Mujeres obesas de mediana edad (Seo 2023)",
        "series": "3-4",
        "repeticiones": "8-10",
        "descanso_series": "60-120",
        "sesiones": {
            "Cuerpo completo": (
                ("piernas", "04", ""),        # Barbell squat (sentadilla)
                ("pectorales", "02", ""),     # Bench press
                ("espalda", "16", ""),        # Deadlift (peso muerto)
                ("espalda", "11", ""),        # Barbell row (remo con barra)
                ("hombros", "03", ""),        # Dumbbell shoulder press
                ("piernas", "09", ""),        # Leg extension (máquina)
                ("piernas", "10", ""),        # Lying leg curl (femoral tumbado)
                ("brazos", "09", ""),         # Preacher curl (banco Scott)
            ),
        },
        "semana": {
            "Lunes": "Cuerpo completo",
            "Martes": None,
            "Miércoles": "Cuerpo completo",
            "Jueves": None,
            "Viernes": "Cuerpo completo",
            "Sábado": None,
            "Domingo": None,
        },
    },
)


def _discos_2_5(kg):
    """Redondea al disco cargable más cercano (múltiplos de 2.5 kg)."""
    return round(kg / 2.5) * 2.5


def _normalizar(texto):
    """Minúsculas y sin acentos, para emparejar nombres de ejercicios."""
    texto = (texto or "").lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")


def _calent_zona_etiqueta(zona):
    """Nombre de la zona del calentamiento, igual que lo imprime el PDF."""
    zona = str(zona or "").strip()
    return calentamiento_print.ZONAS.get(zona, zona.capitalize())


class RutinasTab:
    def __init__(self, app):
        self.app = app
        self.paciente_id = None
        self.grupo = "hombros"
        self.grupos = []
        self.ejercicios = []
        self.est_catalogo = []
        self.est_actual = None
        self.est_seleccion = []
        self._est_foto = None
        self._cargar_ejercicios()
        self.imagen_actual = None
        self._img_origen = None
        self._img_fuente = ""
        self._tam_panel = TAMANO_IMG_RESPALDO
        self._img_after = None
        self.ejercicio_seleccionado = None
        # último 1RM calculado en el diálogo (cualquier método) y lista
        # de referencias 1RM para llenar el peso por porcentaje
        self.rm_sesion = None
        self._rm_lista = []
        # día de la semana que se está editando de la rutina semanal
        self.dia_actual = DIAS_SEMANA[0]
        self.dia_buttons = {}
        # cambios sin guardar (pregunta al cerrar la app): foto de la
        # semana diseñada en las tablas y el paciente con el que se hizo
        self._sem_foto_estado = None
        self._sem_dueno = None
        self._sem_editor_commit = None

    def _abrir_1rm(self):
        """Calculadora de 1RM por ejercicio (ramas de árbol): con una
        rutina cargada, el selector trae SOLO los ejercicios de esa
        rutina; GUARDAR aplica el 1RM a esa rutina con el % del nivel y
        del objetivo."""
        import calculadora_1rm

        ejercicios_rutina = self._sem_ejercicios_cargada()
        nivel = getattr(self, "_sem_nivel_var", None)
        nivel = nivel.get() if nivel else "Principiante"
        objetivo = self._sem_objetivo()
        resultado = calculadora_1rm.abrir_dialogo_1rm(
            self.marco, self.app,
            al_guardar=self._sem_aplicar_rm_guardado,
            ejercicios_rutina=ejercicios_rutina or None,
            nivel_info=(f"Nivel {nivel} · Objetivo {objetivo}: "
                        f"{_sem_base_objetivo(objetivo, nivel)}"),
        )
        if resultado:
            self.rm_sesion = resultado
            self._mensaje(
                f"1RM activo: {resultado['ejercicio']} {resultado['resultado']} kg"
            )

    def _sem_ejercicios_cargada(self):
        """(nombre, 1RM guardado o None) de los ejercicios únicos de la
        semana cargada, en orden de días; [] si no hay rutina cargada.
        Es la lista que la calculadora de 1RM muestra y usa para limitar
        su selector."""
        if not getattr(self, "_sem_datos", None):
            return []
        mapa = self._rm_mapa()
        vistos = set()
        salida = []
        for dia in DIAS_SEMANA:
            for ejx in self._sem_datos[dia]["ejercicios"]:
                nombre = ejx.get("nombre")
                clave = _normalizar(nombre)
                if not nombre or clave in vistos:
                    continue
                vistos.add(clave)
                salida.append((nombre, mapa.get(clave)))
        return salida

    # ------------------------------------------------------------------
    # Rutinas semanales en TABLAS (sub-pestaña «Semana»): la rutina
    # semanal se elige en una tabla, se carga por días empezando en
    # Lunes y cada ejercicio se edita en su propia fila (ejercicio,
    # series, repeticiones, descansos y peso). Sin cuadros de diálogo:
    # nueva, cargar (estudio/guardada/paciente), modificar, guardar,
    # aplicar y eliminar ocurren aquí mismo.
    # ------------------------------------------------------------------

    def _semanales_guardadas(self):
        """Rutinas semanales guardadas por el usuario (lista vacía si la
        tabla aún no existe por una BD muy vieja)."""
        try:
            return database.get_rutinas_guardadas(semanal=1)
        except Exception:
            return []

    def _plantilla_de_guardada(self, guardada):
        """Convierte una rutina semanal guardada en la estructura que
        consumen el cuadro y la aplicación de plantillas: semana (dia ->
        sesión o None) y sesiones (nombre -> fichas con su propia
        prescripción). La sesión es la nota guardada con cada ejercicio;
        si un día no tiene nota, el propio nombre del día hace de sesión."""
        rutina = database.get_rutina_guardada(guardada["id_rutina_guardada"])
        semana = {dia: None for dia in DIAS_SEMANA}
        sesiones = {}
        for e in rutina["ejercicios"]:
            if e.get("descanso"):
                continue
            sesion = (e.get("notas") or "").strip() or (e.get("dia") or "")
            semana[e["dia"]] = sesion
            sesiones.setdefault(sesion, []).append(dict(e))
        return {
            "nombre": rutina["nombre"],
            "guardada": True,
            "semana": semana,
            "sesiones": {s: tuple(fs) for s, fs in sesiones.items()},
            "series": "",
            "repeticiones": "",
            "descanso_series": "",
        }

    def _fichas_plantilla(self, plantilla):
        """Fichas del catálogo por sesión de la plantilla (copia editable
        para la tabla) y lista de entradas sin ficha en el catálogo. Las
        plantillas pueden traer «prescripciones» por sesión (series,
        repeticiones, descanso) que pisan los valores generales: así la
        DUP de Helms 2018 da 8/6/4 reps según la sesión."""
        sesiones = {}
        faltan = []
        prescripciones = plantilla.get("prescripciones") or {}
        for sesion, ejercicios in plantilla["sesiones"].items():
            extra = prescripciones.get(sesion) or {}
            filas = []
            for grupo, num, marca in ejercicios:
                try:
                    ficha = database.get_rutina_ejercicio(grupo, num)
                except Exception:
                    ficha = None
                if ficha is None:
                    faltan.append(f"{grupo} #{num}")
                    ficha = {"nombre": f"{grupo} #{num}", "equipo": ""}
                ficha = dict(ficha)
                ficha["marca"] = marca
                for campo in ("series", "repeticiones", "descanso_series"):
                    if extra.get(campo):
                        ficha[campo] = str(extra[campo])
                filas.append(ficha)
            sesiones[sesion] = filas
        return sesiones, faltan

    def _sem_ficha_con_prescripcion(self, ficha, plantilla=None):
        """Copia editable de una ficha con su prescripción: la que ya
        trae, o los valores de la plantilla del estudio, o un 3×12 por
        defecto listo para editar en la tabla."""
        ficha = dict(ficha)
        ficha.setdefault("grupo", None)
        ficha.setdefault("num", None)
        ficha.setdefault("series", (plantilla or {}).get("series") or "3")
        ficha.setdefault(
            "repeticiones", (plantilla or {}).get("repeticiones") or "12"
        )
        ficha.setdefault("descanso_rep", "")
        ficha.setdefault(
            "descanso_series",
            (plantilla or {}).get("descanso_series") or "60",
        )
        ficha.setdefault("peso", "")
        return ficha

    def _sem_semana_vacia(self):
        return {
            dia: {"sesion": None, "ejercicios": []} for dia in DIAS_SEMANA
        }

    def _sem_definir_datos(self, datos):
        """Deja `datos` como la semana que se está diseñando: al cargar
        una plantilla del estudio, del paciente o del historial, la rutina
        entra completa en las tablas."""
        self._sem_datos = datos

    # ------------------------------------------------------------------
    # Construcción de la sub-pestaña «Semana»
    # ------------------------------------------------------------------
    def _crear_panel_semana(self):
        """Tablas de la rutina semanal, integradas en la sub-pestaña
        Rutina: el botón «ABRIR RUTINA SEMANAL» las muestra sobre la
        vista diaria y las vuelve a ocultar (sin pestaña aparte ni
        cuadros de diálogo).""",
        marco = ttk.Frame(self.interior_rut, style="Gym.TFrame")
        self.marco_sem = marco

        # estado del editor semanal (se llena al cargar una rutina):
        # la semana que se está diseñando
        self._sem_datos = self._sem_semana_vacia()
        self._sem_dia = DIAS_SEMANA[0]
        self._sem_origen = "nueva"
        self._sem_guardada_id = None
        self._sem_catalogo = []
        self._sem_opciones = {}
        self._sem_grupos_anadir = {}
        self._sem_simples = []
        self._sem_editor = None

        cuerpo = ttk.Frame(marco, style="Gym.TFrame")
        cuerpo.pack(fill="both", expand=True, padx=8, pady=(4, 2))

        # ---------- izquierda: tabla para ELEGIR la rutina semanal ------
        izquierdo = ttk.LabelFrame(
            cuerpo,
            text="Rutinas semanales disponibles (doble clic = cargar)",
            padding=4,
        )
        izquierdo.pack(side="left", fill="y", padx=(0, 6))
        # filtro por nivel del paciente (pedido del autor: «si es
        # principiante, intermedio o avanzado poder seleccionar y
        # escoger rutinas solo de esa categoria»): con un nivel elegido en
        # la lista, la tabla solo muestra las plantillas del estudio de ESE
        # nivel; las guardadas propias no llevan nivel y siguen en la
        # lista (columna Origen)
        self._sem_filtro_nivel_var = tk.StringVar(value="Todas")
        fila_filtro = tk.Frame(izquierdo, bg=GRIS_OSCURO)
        fila_filtro.pack(side="top", fill="x", pady=(0, 3))
        tk.Label(
            fila_filtro, text="Filtrar nivel:", font=("Segoe UI", 8),
            fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        ).pack(side="left")
        self.combo_sem_filtro_nivel = ttk.Combobox(
            fila_filtro, textvariable=self._sem_filtro_nivel_var,
            values=("Todas",) + tuple(SEM_NIVELES_ACSM), state="readonly",
            width=13, style="Gym.TCombobox",
        )
        self.combo_sem_filtro_nivel.pack(side="left", padx=(4, 0))
        self.combo_sem_filtro_nivel.bind(
            "<<ComboboxSelected>>",
            lambda _e: self._sem_refrescar_selector(),
        )
        cols_sel = ("nombre", "origen", "dias", "ejercicios")
        self.tree_sem_selector = ttk.Treeview(
            izquierdo, columns=cols_sel, show="headings", height=14,
            selectmode="browse", style="Gym.Treeview",
        )
        for col, texto, ancho, alineacion in (
            ("nombre", "Rutina", 185, "w"),
            ("origen", "Origen", 66, "center"),
            ("dias", "Días", 42, "center"),
            ("ejercicios", "Ejerc.", 50, "center"),
        ):
            self.tree_sem_selector.heading(col, text=texto, anchor=alineacion)
            self.tree_sem_selector.column(
                col, width=ancho, minwidth=ancho, anchor=alineacion
            )
        self.tree_sem_selector.pack(side="top", fill="both", expand=True)
        barra_sel = ttk.Scrollbar(
            izquierdo, orient="vertical",
            command=self.tree_sem_selector.yview,
        )
        self.tree_sem_selector.configure(yscrollcommand=barra_sel.set)
        self.tree_sem_selector.bind(
            "<Double-1>", lambda _e: self._sem_cargar_seleccionada()
        )
        botones_sel = ttk.Frame(izquierdo, style="Gym.TFrame")
        botones_sel.pack(side="bottom", fill="x", pady=(4, 0))
        tk.Button(
            botones_sel, text="⟳ REFRESCAR",
            command=self._sem_refrescar_selector,
            font=("Segoe UI", 8, "bold"), fg=NEON, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=8, pady=2, cursor="hand2",
        ).pack(side="left")
        tk.Button(
            botones_sel, text="🗑 ELIMINAR GUARDADA",
            command=self._sem_eliminar_guardada,
            font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=8, pady=2, cursor="hand2",
        ).pack(side="left", padx=(6, 0))

        # ---------- derecha: nombre + acciones ---------------------------
        derecho = ttk.Frame(cuerpo, style="Gym.TFrame")
        derecho.pack(side="left", fill="both", expand=True)

        # Tres filas compactas para que Nombre y TODOS los botones
        # (incluidos IMPRIMIR SEMANA, GUARDAR PDF y 1RM) quepan enteros
        # desde el ancho mínimo (880 px) y el por defecto (960 px).
        fila_nombre = ttk.Frame(derecho, style="Gym.TFrame")
        fila_nombre.pack(fill="x", pady=(0, 3))
        tk.Label(
            fila_nombre, text="Nombre:",
            font=("Segoe UI", 8), fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        ).pack(side="left")
        self.entrada_sem_nombre = tk.Entry(
            fila_nombre, width=16, font=("Segoe UI", 9),
            fg=BLANCO, bg=GRIS, relief="flat", insertbackground=NEON,
        )
        self.entrada_sem_nombre.pack(
            side="left", fill="x", expand=True, padx=(4, 8), ipady=2
        )
        for texto, comando in (
            ("NUEVA", self._sem_nueva),
            ("⤓ SEMANA DEL PACIENTE", self._sem_cargar_paciente),
        ):
            tk.Button(
                fila_nombre, text=texto, command=comando,
                font=("Segoe UI", 8, "bold"), fg=NEON, bg=GRIS,
                activebackground=NARANJA, activeforeground=BLANCO,
                relief="flat", padx=9, pady=2, cursor="hand2",
            ).pack(side="left", padx=(0, 5))

        fila_acciones = ttk.Frame(derecho, style="Gym.TFrame")
        fila_acciones.pack(fill="x", pady=(0, 3))
        for texto, comando, destacado in (
            ("💾 GUARDAR", self._sem_guardar, False),
            ("✔ APLICAR AL PACIENTE", self._sem_aplicar, True),
        ):
            tk.Button(
                fila_acciones, text=texto, command=comando,
                font=("Segoe UI", 8, "bold"),
                fg=NEGRO if destacado else NEON,
                bg=NEON if destacado else GRIS,
                activebackground=NARANJA, activeforeground=BLANCO,
                relief="flat", padx=10, pady=3, cursor="hand2",
            ).pack(side="left", padx=(0, 5))

        fila_salida = ttk.Frame(derecho, style="Gym.TFrame")
        fila_salida.pack(fill="x", pady=(0, 4))
        self.btn_sem_imprimir = tk.Button(
            fila_salida, text="🖨 IMPRIMIR SEMANA",
            command=self._abrir_menu_sem_imprimir,
            font=("Segoe UI", 8, "bold"), fg=NEON, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=10, pady=3, cursor="hand2",
        )
        self.btn_sem_imprimir.pack(side="left", padx=(0, 5))
        self.btn_sem_guardar_pdf = tk.Button(
            fila_salida, text="💾 GUARDAR PDF",
            command=self._abrir_menu_sem_guardar,
            font=("Segoe UI", 8, "bold"), fg=NEGRO, bg=NEON,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=10, pady=3, cursor="hand2",
        )
        self.btn_sem_guardar_pdf.pack(side="left", padx=(0, 5))

        # pesos desde 1RM (recomendación bibliográfica): llenar la semana
        # con el % del 1RM según el nivel y el objetivo, o abrir la
        # calculadora con el ejercicio de la fila elegida. El nivel del
        # paciente fija con qué % del 1RM se carga (ACSM 2009)
        self.menu_sem_1rm = tk.Menu(derecho, tearoff=0,
                                    font=("Segoe UI", 9))
        self._sem_nivel_var = tk.StringVar(value="Principiante")
        self.menu_sem_1rm.add_command(
            label="Nivel del paciente (ACSM 2009):", state="disabled",
        )
        for nivel in SEM_NIVELES_ACSM:
            self.menu_sem_1rm.add_radiobutton(
                label=nivel, variable=self._sem_nivel_var, value=nivel,
            )
        self.menu_sem_1rm.add_separator()
        self.menu_sem_1rm.add_command(
            label="Pesos desde 1RM · Semana actual",
            command=self._sem_pesos_desde_1rm,
        )
        self.menu_sem_1rm.add_separator()
        self.menu_sem_1rm.add_command(
            label="Abrir calculadora 1RM…",
            command=self._sem_abrir_1rm_fila,
        )
        self.btn_sem_1rm = tk.Menubutton(
            fila_salida, text="🏋 1RM ▾", menu=self.menu_sem_1rm,
            direction="below", font=("Segoe UI", 8, "bold"),
            fg=NEON, bg=GRIS, activebackground=NARANJA,
            activeforeground=BLANCO, relief="flat", padx=10, pady=3,
            cursor="hand2",
        )
        self.btn_sem_1rm.pack(side="left", padx=(0, 5))

        # despliegue de impresión de la semana: solo la tabla, solo las
        # descripciones o ambas, cada una con su versión de Guardar PDF
        # (patrón del menú IMPRIMIR RUTINA)
        self.menu_sem_imprimir = tk.Menu(
            self.btn_sem_imprimir, tearoff=0, font=("Segoe UI", 9)
        )
        self.menu_sem_imprimir.add_command(
            label="Tabla semanal", command=lambda: self._sem_imprimir("tabla")
        )
        self.menu_sem_imprimir.add_command(
            label="Descripciones de ejercicios",
            command=lambda: self._sem_imprimir("descripcion"),
        )
        self.menu_sem_imprimir.add_command(
            label="Tabla + descripciones (todo)",
            command=lambda: self._sem_imprimir("todo"),
        )
        self.menu_sem_imprimir.add_separator()
        self.menu_sem_guardar = tk.Menu(
            self.menu_sem_imprimir, tearoff=0, font=("Segoe UI", 9)
        )
        self.menu_sem_guardar.add_command(
            label="Tabla semanal",
            command=lambda: self._sem_imprimir("tabla", guardar=True),
        )
        self.menu_sem_guardar.add_command(
            label="Descripciones de ejercicios",
            command=lambda: self._sem_imprimir("descripcion", guardar=True),
        )
        self.menu_sem_guardar.add_command(
            label="Tabla + descripciones (todo)",
            command=lambda: self._sem_imprimir("todo", guardar=True),
        )
        self.menu_sem_imprimir.add_cascade(
            label="💾 Guardar PDF…", menu=self.menu_sem_guardar
        )

        # ---------- objetivo del paciente (ACSM 2009) ----------
        # el objetivo elegido decide con qué % del 1RM se cargan los
        # ejercicios en todo lo que calcula pesos desde el 1RM. Una sola
        # fila (sin botones a la derecha) para que quepa en la ventana de
        # 960 px y no tape la tabla de ejercicios.
        fila_objetivo = ttk.Frame(derecho, style="Gym.TFrame")
        self.fila_sem_objetivo = fila_objetivo
        fila_objetivo.pack(fill="x", pady=(6, 0))
        tk.Label(
            fila_objetivo, text="Objetivo:", font=("Segoe UI", 8),
            fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        ).pack(side="left")
        self._sem_objetivo_var = tk.StringVar(value=SEM_OBJETIVO_DEFECTO)
        self.combo_sem_objetivo = ttk.Combobox(
            fila_objetivo, textvariable=self._sem_objetivo_var,
            values=SEM_OBJETIVOS, state="readonly", width=11,
            style="Gym.TCombobox",
        )
        self.combo_sem_objetivo.pack(side="left", padx=(4, 6))
        # prescripción corta del ACSM 2009 para el objetivo, a la derecha
        # de la misma fila; si el panel es angosto y no cabe entera se
        # oculta (nunca se corta)
        self.lbl_sem_objetivo = tk.Label(
            fila_objetivo, text="", font=("Segoe UI", 8, "italic"),
            fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        )
        self.lbl_sem_objetivo.pack(side="right", padx=(8, 0))
        self._sem_objetivo_var.trace_add(
            "write", lambda *_a: self._sem_actualizar_resumen_objetivo()
        )
        fila_objetivo.bind(
            "<Configure>", lambda _e: self._sem_ajustar_resumen_objetivo()
        )
        self._sem_actualizar_resumen_objetivo()

        # ---------- tabla de la semana (7 días, Lunes primero) -----------
        marco_semana = ttk.LabelFrame(
            derecho,
            text="Semana — doble clic en Sesión: despliega opciones o "
                 "escribe el nombre; doble clic en Ejercicios: cuántos "
                 "campos generar",
            padding=4,
        )
        marco_semana.pack(fill="x")
        cols_sem = ("dia", "sesion", "total")
        self.tree_sem_semana = ttk.Treeview(
            marco_semana, columns=cols_sem, show="headings", height=7,
            selectmode="browse", style="Gym.Treeview",
        )
        for col, texto, ancho, alineacion in (
            ("dia", "Día", 90, "w"),
            ("sesion", "Sesión", 250, "w"),
            ("total", "Ejercicios", 90, "center"),
        ):
            self.tree_sem_semana.heading(col, text=texto, anchor=alineacion)
            self.tree_sem_semana.column(
                col, width=ancho, minwidth=ancho, anchor=alineacion
            )
        self.tree_sem_semana.pack(side="left", fill="x", expand=True)
        self.tree_sem_semana.bind(
            "<Double-1>", self._sem_editar_semana_celda
)
        self.tree_sem_semana.bind(
            "<<TreeviewSelect>>", self._sem_elegir_dia
        )

        # ---------- funciones de la sesión, entre Semana y Ejercicios ----
        # (rutina simple guardada, catálogo, quitar y reordenar: todo lo
        # que estaba al pie de la tabla de ejercicios, pedido del autor)
        fila_funciones = ttk.Frame(derecho, style="Gym.TFrame")
        fila_funciones.pack(fill="x", pady=(6, 0))

        fila_guardada = ttk.Frame(fila_funciones, style="Gym.TFrame")
        fila_guardada.pack(fill="x")
        tk.Label(
            fila_guardada, text="Rutina guardada simple:",
            font=("Segoe UI", 8), fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        ).pack(side="left")
        self.combo_sem_simple = ttk.Combobox(
            fila_guardada, values=[], state="readonly", width=36,
            style="Gym.TCombobox",
        )
        self.combo_sem_simple.pack(side="left", padx=(4, 6))
        tk.Button(
            fila_guardada, text="⤒ AGREGAR AL DÍA",
            command=self._sem_agregar_guardada_al_dia,
            font=("Segoe UI", 8, "bold"), fg=NEON, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=8, pady=2, cursor="hand2",
        ).pack(side="left")
        tk.Button(
            fila_guardada, text="💾 GUARDAR DÍA COMO NUEVA",
            command=self._sem_guardar_dia_simple,
            font=("Segoe UI", 8, "bold"), fg=NEGRO, bg=NEON,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=8, pady=2, cursor="hand2",
        ).pack(side="left", padx=(8, 0))
        tk.Button(
            fila_guardada, text="🗑 ELIMINAR",
            command=self._sem_eliminar_simple,
            font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=8, pady=2, cursor="hand2",
        ).pack(side="left", padx=(6, 0))

        # «Añadir del catálogo» con dos desplegables (pedido del autor:
        # «una lista desplegable con los diferentes tipos de grupos
        # musculares ... y cuando seleccione uno de ellos me aparezcan
        # los ejercicios»): grupo ▼ filtra los que muestra ejercicio ▼
        # («Todos» deja el catálogo completo). La fila con todo pedía
        # 757 px y el panel mide 540 a 960 px —↑, ↓ y el día quedaban
        # fuera—, así que quitar y reordenar pasan a su propia fila.
        fila_ej = ttk.Frame(fila_funciones, style="Gym.TFrame")
        self.fila_sem_anadir = fila_ej
        fila_ej.pack(fill="x", pady=(4, 0))
        self.lbl_sem_anadir = tk.Label(
            fila_ej, text="Añadir del catálogo:",
            font=("Segoe UI", 8), fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        )
        self.lbl_sem_anadir.pack(side="left")
        self.combo_sem_anadir_grupo = ttk.Combobox(
            fila_ej, values=["Todos"], state="readonly", width=12,
            style="Gym.TCombobox",
        )
        self.combo_sem_anadir_grupo.set("Todos")
        self.combo_sem_anadir_grupo.pack(side="left", padx=(4, 4))
        self.combo_sem_anadir_grupo.bind(
            "<<ComboboxSelected>>", self._sem_filtrar_anadir
        )
        self.combo_sem_anadir = ttk.Combobox(
            fila_ej, values=[], state="readonly", width=26,
            style="Gym.TCombobox",
        )
        # la lista toma el ancho que sobre de la fila
        self.combo_sem_anadir.pack(side="left", fill="x", expand=True)
        # y al abrirse se ensancha para que los nombres largos del
        # catálogo se lean enteros; el enlace va en una etiqueta propia
        # DESPUÉS de la clase del desplegable (la lista ya está abierta
        # cuando se ejecuta)
        _etiquetas = list(self.combo_sem_anadir.bindtags())
        _etiquetas.insert(2, "SemListaAnadir")
        self.combo_sem_anadir.bindtags(_etiquetas)
        for suceso in ("<Button-1>", "<Down>"):
            self.combo_sem_anadir.bind_class(
                "SemListaAnadir", suceso, self._sem_ensanchar_lista
            )
        self.btn_sem_anadir = tk.Button(
            fila_ej, text="＋ AÑADIR AL DÍA",
            command=self._sem_agregar_ejercicio,
            font=("Segoe UI", 8, "bold"), fg=NEGRO, bg=NEON,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=8, pady=2, cursor="hand2",
        )
        self.btn_sem_anadir.pack(side="left", padx=(6, 0))
        # en la ventana mínima la etiqueta se oculta (nunca se corta el
        # botón ni se aprieta la lista): igual que el resumen de Objetivo
        fila_ej.bind(
            "<Configure>", lambda _e: self._sem_ajustar_etiqueta_anadir()
        )

        fila_orden = ttk.Frame(fila_funciones, style="Gym.TFrame")
        fila_orden.pack(fill="x", pady=(2, 0))
        tk.Button(
            fila_orden, text="✕ QUITAR",
            command=self._sem_quitar_ejercicio,
            font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=8, pady=2, cursor="hand2",
        ).pack(side="left")
        tk.Button(
            fila_orden, text="↑", command=lambda: self._sem_mover(-1),
            font=("Segoe UI", 8, "bold"), fg=NEON, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=6, pady=2, cursor="hand2",
        ).pack(side="left", padx=(6, 0))
        tk.Button(
            fila_orden, text="↓", command=lambda: self._sem_mover(1),
            font=("Segoe UI", 8, "bold"), fg=NEON, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=6, pady=2, cursor="hand2",
        ).pack(side="left", padx=(2, 0))
        self.lbl_sem_dia = tk.Label(
            fila_orden,
            text="",
            font=("Segoe UI", 8, "italic"), fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        )
        self.lbl_sem_dia.pack(side="left", padx=(10, 0))

        # ---------- tabla editable de ejercicios del día ------------------
        marco_ej = ttk.LabelFrame(
            derecho,
            text="Ejercicios del día — doble clic en # añade; en Ejercicio "
                 "elige grupo (p. ej. Hombros) y luego el ejercicio; "
                 "series, repeticiones, descansos y peso se editan directo",
            padding=4,
        )
        marco_ej.pack(fill="both", expand=True, pady=(6, 0))
        cols_ej = (
            "num", "ejercicio", "series", "repeticiones", "descanso_rep",
            "descanso_series", "peso", "equipo",
        )
        self.tree_sem_ej = ttk.Treeview(
            marco_ej, columns=cols_ej, show="headings", height=9,
            selectmode="browse", style="Gym.Treeview",
        )
        for col, texto, ancho, alineacion in (
            ("num", "#", 30, "center"),
            ("ejercicio", "Ejercicio", 250, "w"),
            ("series", "Series", 52, "center"),
            ("repeticiones", "Reps", 62, "center"),
            ("descanso_rep", "Desc. reps", 70, "center"),
            ("descanso_series", "Desc. series", 76, "center"),
            ("peso", "Peso", 60, "center"),
            ("equipo", "Equipo", 105, "w"),
        ):
            self.tree_sem_ej.heading(col, text=texto, anchor=alineacion)
            self.tree_sem_ej.column(
                col, width=ancho, minwidth=ancho, anchor=alineacion
            )
        self.tree_sem_ej.pack(side="top", fill="both", expand=True)
        barra_ej = ttk.Scrollbar(
            marco_ej, orient="vertical", command=self.tree_sem_ej.yview
        )
        self.tree_sem_ej.configure(yscrollcommand=barra_ej.set)
        self.tree_sem_ej.bind("<Double-1>", self._sem_editar_celda_evento)

        # ---------- historial de rutinas guardadas del paciente ----------
        marco_hist = ttk.LabelFrame(
            derecho,
            text="Rutinas guardadas del paciente (doble clic = cargar para "
                 "editar o volver a aplicar)",
            padding=4,
        )
        marco_hist.pack(fill="x", pady=(6, 0))
        cols_hist = ("semana", "fecha", "ejercicios", "dias")
        self.tree_sem_historial = ttk.Treeview(
            marco_hist, columns=cols_hist, show="headings", height=4,
            selectmode="browse", style="Gym.Treeview",
        )
        for col, texto, ancho, alineacion in (
            ("semana", "Rutina semanal", 300, "w"),
            ("fecha", "Fecha guardada", 130, "center"),
            ("ejercicios", "Ejerc.", 60, "center"),
            ("dias", "Días", 50, "center"),
        ):
            self.tree_sem_historial.heading(
                col, text=texto, anchor=alineacion
            )
            self.tree_sem_historial.column(
                col, width=ancho, minwidth=ancho, anchor=alineacion
            )
        # eliminar del historial la rutina seleccionada (con confirmación);
        # la fila va primero para que la tabla quede sobre ella
        fila_hist_botones = ttk.Frame(marco_hist, style="Gym.TFrame")
        fila_hist_botones.pack(side="bottom", fill="x", pady=(4, 0))
        self.btn_sem_eliminar_historial = tk.Button(
            fila_hist_botones, text="🗑 ELIMINAR DEL HISTORIAL",
            command=self._sem_eliminar_historial,
            font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=8, pady=2, cursor="hand2",
        )
        self.btn_sem_eliminar_historial.pack(side="left")
        tk.Label(
            fila_hist_botones,
            text="Elimina la copia guardada del paciente; la rutina "
                 "activa no se toca.",
            font=("Segoe UI", 8, "italic"), fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        ).pack(side="left", padx=(8, 0))
        self.tree_sem_historial.pack(side="left", fill="x", expand=True)
        barra_hist = ttk.Scrollbar(
            marco_hist, orient="vertical",
            command=self.tree_sem_historial.yview,
        )
        self.tree_sem_historial.configure(yscrollcommand=barra_hist.set)
        self.tree_sem_historial.bind(
            "<Double-1>", lambda _e: self._sem_cargar_historial()
        )

        # catálogo para la lista Añadir y los desplegables de celda
        self._sem_cargar_catalogo()
        self._sem_cargar_grupos_anadir()
        self._sem_filtrar_anadir()
        self._sem_refrescar_selector()
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()

        # las tablas de la rutina semanal abren automáticamente, sin
        # necesidad del botón (este queda solo para cerrar/abrir)
        self.contenedor_rut.pack_forget()
        self.marco_sem.pack(fill="both", expand=True)
        self._sem_visible = True
        self.btn_ver_semana.configure(
            text="✕ CERRAR SEMANA", fg=BLANCO, bg=NARANJA,
        )

    def _alternar_panel_semana(self):
        """Muestra u oculta las tablas de la rutina semanal dentro de
        la sub-pestaña Rutina: al abrirse reemplazan la vista diaria
        para dar espacio a las tablas y al cerrarse se restaura."""
        if getattr(self, "_sem_visible", False):
            self._sem_cerrar_panel()
            self._mensaje("Vista diaria restaurada.")
            return
        self.contenedor_rut.pack_forget()
        self.marco_sem.pack(fill="both", expand=True)
        self._sem_visible = True
        self.btn_ver_semana.configure(
            text="✕ CERRAR SEMANA", fg=BLANCO, bg=NARANJA,
        )
        self._sem_refrescar_selector()
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self._sem_refrescar_historial()
        self._mensaje(
            "Rutina semanal en tablas: elige una rutina (doble clic), "
            "edita en celdas y guarda o aplica."
        )

    def _sem_cerrar_panel(self):
        """Oculta las tablas semanales y restaura la vista diaria."""
        self._sem_cerrar_editor()
        if getattr(self, "_sem_visible", False):
            self.marco_sem.pack_forget()
            self.contenedor_rut.pack(
                fill="both", expand=True, padx=10, pady=(2, 6)
            )
            self._sem_visible = False
        if hasattr(self, "btn_ver_semana"):
            self.btn_ver_semana.configure(
                text="📅 ABRIR RUTINA SEMANAL", fg=NEON, bg=GRIS,
            )

    # ------------------------------------------------------------------
    # Tabla selector y carga de la rutina semanal
    # ------------------------------------------------------------------
    def _sem_refrescar_selector(self):
        """Tabla selector: plantillas fijas del estudio + rutinas
        semanales guardadas. Con la lista desplegable «Filtrar nivel» en
        Principiante/Intermedio/Avanzado muestra solo las plantillas de
        ese nivel (elegible, con independencia del nivel del paciente);
        «Todas» no filtra. Las guardadas propias no llevan nivel y se
        listan siempre. También llena el combo de rutinas simples."""
        if not hasattr(self, "tree_sem_selector"):
            return
        self._sem_selector_map = {}
        for iid in self.tree_sem_selector.get_children():
            self.tree_sem_selector.delete(iid)
        # filtro por nivel: con un nivel elegido en la lista desplegable
        # solo entran las plantillas del estudio de ESE nivel (elegible:
        # principiante, intermedio o avanzado; pedido del autor); las
        # guardadas propias no llevan nivel y se listan siempre
        var_filtro = getattr(self, "_sem_filtro_nivel_var", None)
        nivel_sel = var_filtro.get() if var_filtro is not None else "Todas"
        solo_nivel = nivel_sel in SEM_NIVELES_ACSM
        for idx, p in enumerate(PLANTILLAS_SEMANA):
            if solo_nivel and (p.get("nivel") or "Principiante") != nivel_sel:
                continue
            dias = sum(1 for v in p["semana"].values() if v)
            ejercicios = sum(len(e) for e in p["sesiones"].values())
            iid = f"f{idx}"
            self.tree_sem_selector.insert(
                "", "end", iid=iid,
                values=(f"[{p.get('nivel') or '—'}] {p['nombre']}",
                        "Estudio", dias, ejercicios),
            )
            self._sem_selector_map[iid] = ("fija", idx)
        for r in self._semanales_guardadas():
            iid = f"g{r['id_rutina_guardada']}"
            self.tree_sem_selector.insert(
                "", "end", iid=iid,
                values=(
                    r["nombre"], "Guardada",
                    r.get("dias") if r.get("dias") else "—",
                    r.get("ejercicios") if r.get("ejercicios") else "—",
                ),
            )
            self._sem_selector_map[iid] = ("guardada", r["id_rutina_guardada"])
        # rutinas guardadas simples para agregar al día seleccionado
        try:
            self._sem_simples = database.get_rutinas_guardadas(semanal=0)
        except Exception:
            self._sem_simples = []
        if hasattr(self, "combo_sem_simple"):
            self.combo_sem_simple.configure(
                values=[r["nombre"] for r in self._sem_simples]
            )
            if self._sem_simples:
                self.combo_sem_simple.current(0)
            else:
                self.combo_sem_simple.set("— sin rutinas guardadas —")

    def _sem_cargar_seleccionada(self):
        """Carga en las tablas la rutina semanal elegida en el selector:
        una fija del estudio o una guardada; los ejercicios quedan por día
        empezando en Lunes, listos para editar, guardar o aplicar."""
        sel = self.tree_sem_selector.selection()
        if not sel or sel[0] not in getattr(self, "_sem_selector_map", {}):
            self._mensaje("Elige una rutina semanal en la tabla de la izquierda.")
            return
        origen, clave = self._sem_selector_map[sel[0]]
        self._sem_definir_datos(self._sem_semana_vacia())
        if origen == "fija":
            plantilla = PLANTILLAS_SEMANA[clave]
            sesiones, faltan = self._fichas_plantilla(plantilla)
            for dia in DIAS_SEMANA:
                sesion = plantilla["semana"].get(dia)
                if not sesion:
                    continue
                self._sem_datos[dia]["sesion"] = sesion
                self._sem_datos[dia]["ejercicios"] = [
                    self._sem_ficha_con_prescripcion(f, plantilla)
                    for f in sesiones.get(sesion, [])
                ]
            self._sem_nombre = plantilla["nombre"]
            self._sem_origen = "fija"
            self._sem_guardada_id = None
            if faltan:
                self._mensaje(
                    "No están en el catálogo: "
                    + ", ".join(dict.fromkeys(faltan))
                )
        else:
            try:
                guardada = database.get_rutina_guardada(clave)
            except Exception:
                guardada = None
            if not guardada:
                self._mensaje("No se pudo leer la rutina guardada.")
                self._sem_tomar_foto()
                return
            conv = self._plantilla_de_guardada(guardada)
            for dia in DIAS_SEMANA:
                sesion = conv["semana"].get(dia)
                if not sesion:
                    continue
                self._sem_datos[dia]["sesion"] = sesion
                self._sem_datos[dia]["ejercicios"] = [
                    self._sem_ficha_con_prescripcion(f)
                    for f in conv["sesiones"].get(sesion, [])
                ]
            self._sem_nombre = conv["nombre"]
            self._sem_origen = "guardada"
            self._sem_guardada_id = clave
        # el día activo arranca en Lunes (o el primer día entrenable)
        self._sem_dia = next(
            (d for d in DIAS_SEMANA if self._sem_datos[d]["sesion"]),
            DIAS_SEMANA[0],
        )
        self.entrada_sem_nombre.delete(0, tk.END)
        self.entrada_sem_nombre.insert(0, self._sem_nombre)
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self._sem_tomar_foto()
        self._mensaje(
            f"Rutina semanal cargada en la tabla: «{self._sem_nombre}» "
            f"(día {self._sem_dia})."
        )

    def _sem_nueva(self):
        """Vacía el editor para crear una rutina semanal nueva."""
        self._sem_definir_datos(self._sem_semana_vacia())
        self._sem_nombre = "Nueva rutina semanal"
        self._sem_origen = "nueva"
        self._sem_guardada_id = None
        self._sem_dia = DIAS_SEMANA[0]
        self.entrada_sem_nombre.delete(0, tk.END)
        self.entrada_sem_nombre.insert(0, self._sem_nombre)
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self._sem_tomar_foto()
        self._mensaje("Nueva rutina semanal: añade ejercicios por día en la tabla.")

    def _sem_cargar_paciente(self):
        """Trae a las tablas la semana actual del paciente para
        modificarla (misma estructura que la edición semanal previa)."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            self._mensaje("Selecciona un paciente antes de cargar su semana.")
            return
        self._cargar_rutina()
        self._sem_definir_datos(self._sem_semana_vacia())
        for e in [r for r in getattr(self, "rutina", []) if not r.get("descanso")]:
            dia = e.get("dia") or "Lunes"
            if dia not in self._sem_datos:
                continue
            sesion = (e.get("notas") or "").strip() or dia
            self._sem_datos[dia]["sesion"] = sesion
            self._sem_datos[dia]["ejercicios"].append(
                self._sem_ficha_con_prescripcion(dict(e))
            )
        nombre_semana = next(
            (r.get("nombre_semana") for r in getattr(self, "rutina", [])
             if r.get("nombre_semana")),
            "",
        )
        self._sem_nombre = nombre_semana or "Semana del paciente"
        self._sem_origen = "paciente"
        self._sem_guardada_id = None
        self._sem_dia = next(
            (d for d in DIAS_SEMANA if self._sem_datos[d]["sesion"]),
            DIAS_SEMANA[0],
        )
        self.entrada_sem_nombre.delete(0, tk.END)
        self.entrada_sem_nombre.insert(0, self._sem_nombre)
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self._sem_tomar_foto()
        self._mensaje(
            f"Semana del paciente cargada en la tabla: "
            f"{sum(len(d['ejercicios']) for d in self._sem_datos.values())} ejercicios."
        )

    # ------------------------------------------------------------------
    # Pintado y edición en celda de las tablas
    # ------------------------------------------------------------------
    def _sem_pintar_semana(self):
        tree = self.tree_sem_semana
        for iid in tree.get_children():
            tree.delete(iid)
        for dia in DIAS_SEMANA:
            info = self._sem_datos[dia]
            if info["sesion"]:
                tree.insert(
                    "", "end", iid=dia,
                    values=(dia, info["sesion"], len(info["ejercicios"])),
                )
            else:
                tree.insert(
                    "", "end", iid=dia,
                    values=(dia, "— descanso —", "—"),
                )
        if self._sem_dia in DIAS_SEMANA:
            tree.selection_set(self._sem_dia)
            tree.see(self._sem_dia)

    def _sem_elegir_dia(self, _event=None):
        sel = self.tree_sem_semana.selection()
        if sel and sel[0] in self._sem_datos:
            self._sem_dia = sel[0]
        self._sem_pintar_ejercicios()

    def _sem_pintar_ejercicios(self):
        tree = self.tree_sem_ej
        for iid in tree.get_children():
            tree.delete(iid)
        ejercicios = self._sem_datos[self._sem_dia]["ejercicios"]
        for i, ej in enumerate(ejercicios):
            tree.insert(
                "", "end", iid=str(i),
                values=(
                    i + 1,
                    ej.get("nombre")
                    or f"{ej.get('grupo') or '?'} #{ej.get('num') or '?'}",
                    ej.get("series") or "—",
                    ej.get("repeticiones") or "—",
                    ej.get("descanso_rep") or "—",
                    ej.get("descanso_series") or "—",
                    ej.get("peso") or "—",
                    ej.get("equipo") or "-",
                ),
            )
        if not ejercicios:
            # día sin ejercicios (sesión nueva o descanso): fila de
            # invitación cuyo doble clic despliega el catálogo
            tree.insert(
                "", "end", iid="nuevo",
                values=(
                    1,
                    "— doble clic aquí para añadir el primer ejercicio "
                    "del catálogo —",
                    "—", "—", "—", "—", "—", "-",
                ),
            )
        self.lbl_sem_dia.configure(
            text=f"Día: {self._sem_dia} · Sesión: "
                 f"{self._sem_datos[self._sem_dia]['sesion'] or 'descanso'}"
        )

    def _sem_cerrar_editor(self):
        """Cierra el editor en celda (Entry/Combobox superpuesto)."""
        self._sem_editor_commit = None
        if getattr(self, "_sem_editor", None) is not None:
            try:
                self._sem_editor.destroy()
            except Exception:
                pass
            self._sem_editor = None

    def _sem_opciones_sesion(self, dia):
        """Opciones del desplegable de Sesión para un día: descanso,
        las sesiones ya presentes en la semana, las rutinas guardadas
        simples (★) y las sesiones de las rutinas semanales guardadas
        y de las plantillas del estudio (◆). Devuelve (valores, mapa).
        """
        valores = [OPCION_DESCANSO]
        mapa = {OPCION_DESCANSO: ("descanso",)}
        # sesiones ya presentes en la semana (copian sus ejercicios)
        vistas = []
        for d in DIAS_SEMANA:
            ses = self._sem_datos[d]["sesion"]
            if ses and ses not in vistas:
                vistas.append(ses)
                if d != dia:
                    valores.append(ses)
                    mapa[ses] = ("semana", d)
        # rutinas guardadas simples de la biblioteca (★)
        try:
            simples = database.get_rutinas_guardadas(semanal=0)
        except Exception:
            simples = []
        for r in simples:
            etiqueta = f"★ {r['nombre']}"
            valores.append(etiqueta)
            mapa[etiqueta] = ("simple", r["id_rutina_guardada"])
        # sesiones de las plantillas del estudio (◆)
        for idx, p in enumerate(PLANTILLAS_SEMANA):
            nivel = p.get("nivel") or "—"
            for sesion in p["sesiones"]:
                etiqueta = f"◆ [{nivel}] {sesion} — {p['nombre']}"
                valores.append(etiqueta)
                mapa[etiqueta] = ("fija", idx, sesion)
        # sesiones de las rutinas semanales guardadas (◆)
        for r in self._semanales_guardadas():
            try:
                rutina = database.get_rutina_guardada(r["id_rutina_guardada"])
            except Exception:
                continue
            sesiones = []
            for e in rutina.get("ejercicios", []):
                ses = (e.get("notas") or "").strip()
                if e.get("descanso") or not ses or ses in sesiones:
                    continue
                sesiones.append(ses)
            for ses in sesiones:
                etiqueta = f"◆ {ses} — {r['nombre']}"
                valores.append(etiqueta)
                mapa[etiqueta] = ("semanal", r["id_rutina_guardada"], ses)
        return valores, mapa

    def _sem_editar_semana_celda(self, event=None):
        """Doble clic en la tabla Semana: en Sesión despliega las
        opciones o renombra; en Ejercicios escribe cuántos campos de
        ejercicio tendrá el día y la tabla genera las filas."""
        tree = self.tree_sem_semana
        sel = tree.selection()
        if not sel or sel[0] not in self._sem_datos:
            return
        if event is not None:
            col = tree.identify_column(event.x)
        else:
            col = "#2"
        if not col or not col.startswith("#"):
            return
        indice = int(col[1:]) - 1
        columnas = tree["columns"]
        if not 0 <= indice < len(columnas):
            return
        if columnas[indice] == "sesion":
            self._sem_editar_sesion()
        elif columnas[indice] == "total":
            self._sem_editar_total()

    def _sem_editar_total(self, _event=None):
        """Doble clic en la columna Ejercicios: escribe cuántos
        ejercicios tendrá el día (0-30) y la tabla genera las filas
        vacías para rellenar (o recorta las que sobren)."""
        tree = self.tree_sem_semana
        sel = tree.selection()
        if not sel or sel[0] not in self._sem_datos:
            return
        dia = sel[0]
        caja = tree.bbox(dia, "total")
        if not caja:
            return
        self._sem_cerrar_editor()
        editor = tk.Entry(tree, justify="center")
        editor.insert(0, str(len(self._sem_datos[dia]["ejercicios"])))
        editor.place(x=caja[0], y=caja[1], w=caja[2], h=caja[3])
        self._sem_editor = editor

        def commit(_event=None):
            try:
                texto = editor.get().strip()
            except Exception:
                return
            self._sem_cerrar_editor()
            try:
                total = max(0, min(30, int(texto)))
            except ValueError:
                return
            self._sem_fijar_total(dia, total)

        editor.bind("<Return>", commit)
        editor.bind("<FocusOut>", commit)
        editor.bind("<Escape>", lambda _e: self._sem_cerrar_editor())
        editor.focus_set()
        # la edición se confirma al cerrar la app si sigue abierta
        self._sem_editor_commit = commit

    def _sem_fijar_total(self, dia, total):
        """Deja el día con exactamente `total` filas: recorta las que
        sobren o añade campos '(elige grupo y ejercicio)' para
        rellenar con el editor de dos niveles."""
        info = self._sem_datos[dia]
        if total > 0 and not info["sesion"]:
            info["sesion"] = f"Sesión {dia}"
        actuales = info["ejercicios"]
        if total < len(actuales):
            info["ejercicios"] = actuales[:total]
        else:
            while len(info["ejercicios"]) < total:
                info["ejercicios"].append(
                    self._sem_ficha_con_prescripcion(
                        {
                            "grupo": None,
                            "num": None,
                            "nombre": "(elige grupo y ejercicio)",
                            "equipo": "",
                        }
                    )
                )
        self._sem_dia = dia
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self._mensaje(f"{dia}: {total} campos de ejercicio para rellenar.")

    def _sem_editar_sesion(self, _event=None):
        """Doble clic en la columna Sesión: despliega las opciones
        disponibles para el día — descanso, las sesiones ya presentes
        en la semana, las rutinas guardadas simples (★) y las sesiones
        de las rutinas semanales guardadas y de las plantillas del
        estudio (◆) — o escribe un nombre nuevo para la sesión."""
        tree = self.tree_sem_semana
        sel = tree.selection()
        if not sel or sel[0] not in self._sem_datos:
            return
        dia = sel[0]
        caja = tree.bbox(dia, "sesion")
        if not caja:
            return
        valores, mapa = self._sem_opciones_sesion(dia)
        self._sem_cerrar_editor()
        # combobox editable: elige de la lista o escribe el nombre
        editor = ttk.Combobox(tree, values=valores)
        editor.set(self._sem_datos[dia]["sesion"] or "")
        editor.place(x=caja[0], y=caja[1], w=max(caja[2], 240), h=caja[3])
        self._sem_editor = editor

        def commit(_event=None):
            try:
                elegido = editor.get().strip()
            except Exception:
                return
            self._sem_cerrar_editor()
            self._sem_aplicar_sesion(dia, elegido, mapa)

        editor.bind("<Return>", commit)
        editor.bind("<FocusOut>", commit)
        editor.bind("<<ComboboxSelected>>", commit)
        editor.bind("<Escape>", lambda _e: self._sem_cerrar_editor())
        editor.focus_set()
        # la edición se confirma al cerrar la app si sigue abierta
        self._sem_editor_commit = commit

    def _sem_aplicar_sesion(self, dia, elegido, mapa):
        """Aplica la opción elegida en el desplegable de Sesión:
        descanso, copia de una sesión de la semana, carga de una
        rutina guardada o de una sesión de plantilla, o renombrado
        con texto libre (vacío deja el día como descanso)."""
        if not elegido:
            self._sem_datos[dia]["sesion"] = None
            self._sem_datos[dia]["ejercicios"] = []
            self._sem_dia = dia
            self._sem_pintar_semana()
            self._sem_pintar_ejercicios()
            self._mensaje(f"{dia}: día de descanso.")
            return
        origen = mapa.get(elegido)
        if origen is None:
            # texto libre: renombra la sesión (o la crea si descansaba)
            self._sem_datos[dia]["sesion"] = elegido
            self._sem_dia = dia
            self._sem_pintar_semana()
            self._sem_pintar_ejercicios()
            return
        tipo = origen[0]
        if tipo == "descanso":
            self._sem_datos[dia]["sesion"] = None
            self._sem_datos[dia]["ejercicios"] = []
            self._sem_dia = dia
            self._sem_pintar_semana()
            self._sem_pintar_ejercicios()
            self._mensaje(f"{dia}: día de descanso.")
            return
        ejercicios = []
        nombre_sesion = elegido
        if tipo == "semana":
            _, dia_origen = origen
            nombre_sesion = self._sem_datos[dia_origen]["sesion"] or elegido
            ejercicios = [
                self._sem_ficha_con_prescripcion(dict(f))
                for f in self._sem_datos[dia_origen]["ejercicios"]
            ]
        elif tipo == "simple":
            try:
                rutina = database.get_rutina_guardada(origen[1])
            except Exception:
                rutina = None
            nombre_sesion = (rutina or {}).get("nombre") or elegido[2:]
            ejercicios = [
                self._sem_ficha_con_prescripcion(dict(e))
                for e in (rutina or {}).get("ejercicios", [])
                if not e.get("descanso")
            ]
        elif tipo == "fija":
            _, idx, sesion = origen
            plantilla = PLANTILLAS_SEMANA[idx]
            sesiones, _faltan = self._fichas_plantilla(plantilla)
            nombre_sesion = sesion
            ejercicios = [
                self._sem_ficha_con_prescripcion(f, plantilla)
                for f in sesiones.get(sesion, [])
            ]
        elif tipo == "semanal":
            _, id_rutina, sesion = origen
            try:
                rutina = database.get_rutina_guardada(id_rutina)
            except Exception:
                rutina = None
            nombre_sesion = sesion
            ejercicios = [
                self._sem_ficha_con_prescripcion(dict(e))
                for e in (rutina or {}).get("ejercicios", [])
                if not e.get("descanso")
                and (e.get("notas") or "").strip() == sesion
            ]
        self._sem_datos[dia]["sesion"] = nombre_sesion
        self._sem_datos[dia]["ejercicios"] = ejercicios
        self._sem_dia = dia
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self._mensaje(
            f"{dia}: «{nombre_sesion}» con {len(ejercicios)} ejercicios."
        )

    def _sem_editar_celda_evento(self, event=None):
        """Doble clic en la tabla de ejercicios: edita la celda (ejercicio
        desde el catálogo, o texto libre en series, repeticiones,
        descansos y peso)."""
        tree = self.tree_sem_ej
        sel = tree.selection()
        if sel and sel[0] == "nuevo":
            # día vacío: despliega el catálogo para el primer ejercicio
            self._sem_anadir_primero(event)
            return
        if not sel or not sel[0].isdigit():
            return
        idx = int(sel[0])
        ejercicios = self._sem_datos[self._sem_dia]["ejercicios"]
        if not 0 <= idx < len(ejercicios):
            return
        if event is not None:
            col = tree.identify_column(event.x)
        else:
            col = "#2"
        if not col or not col.startswith("#"):
            return
        indice = int(col[1:]) - 1
        columnas = tree["columns"]
        if not 0 <= indice < len(columnas):
            return
        col_nombre = columnas[indice]
        editables = (
            "num", "ejercicio", "series", "repeticiones", "descanso_rep",
            "descanso_series", "peso",
        )
        if col_nombre not in editables:
            return
        caja = tree.bbox(sel[0], col_nombre)
        if not caja:
            return
        valor = tree.item(sel[0], "values")[indice]
        self._sem_cerrar_editor()
        if col_nombre in ("num", "ejercicio"):
            # doble clic en # o en Ejercicio: editor de dos niveles
            # (Grupo ▼ y Ejercicio ▼ filtrado por grupo) para AÑADIR
            # un ejercicio nuevo (#) o REEMPLAZAR el de la fila
            if col_nombre == "num":
                def al_elegir(elegido):
                    self._sem_insertar_ejercicio(idx, elegido)
            else:
                def al_elegir(elegido):
                    self._sem_aplicar_celda(idx, "ejercicio", elegido)
                    self._sem_pintar_ejercicios()
            self._sem_editor_ejercicio(tree, caja, valor, al_elegir)
            return
        editor = tk.Entry(tree, justify="center")
        if valor != "—":
            editor.insert(0, valor)
        editor.place(x=caja[0], y=caja[1], w=caja[2], h=caja[3])
        self._sem_editor = editor

        def commit(_event=None):
            try:
                nuevo = editor.get().strip()
            except Exception:
                return
            self._sem_cerrar_editor()
            self._sem_aplicar_celda(idx, col_nombre, nuevo)
            self._sem_pintar_ejercicios()

        editor.bind("<Return>", commit)
        editor.bind("<FocusOut>", commit)
        editor.bind("<Escape>", lambda _e: self._sem_cerrar_editor())
        editor.focus_set()
        # la edición se confirma al cerrar la app si sigue abierta
        self._sem_editor_commit = commit

    def _sem_aplicar_celda(self, idx, col, nuevo):
        """Escribe en el editor el valor de una celda editada."""
        ejercicios = self._sem_datos[self._sem_dia]["ejercicios"]
        if not 0 <= idx < len(ejercicios):
            return
        ej = ejercicios[idx]
        if col == "ejercicio":
            destino = self._sem_opciones.get(nuevo)
            if not destino:
                self._mensaje("Ese ejercicio no está en el catálogo.")
                return
            try:
                ficha = database.get_rutina_ejercicio(
                    destino["grupo"], destino["num"]
                )
            except Exception:
                ficha = None
            ej["grupo"] = destino["grupo"]
            ej["num"] = destino["num"]
            if ficha:
                ej["nombre"] = ficha.get("nombre") or nuevo
                ej["equipo"] = ficha.get("equipo") or ""
            else:
                ej["nombre"] = nuevo
        else:
            ej[col] = nuevo

    def _sem_editor_ejercicio(self, tree, caja, valor_actual, al_elegir):
        """Editor en celda de dos niveles: Grupo ▼ (Hombros, Brazos…)
        y Ejercicio ▼ con la lista filtrada por el grupo; al elegir el
        ejercicio se ejecuta al_elegir(etiqueta) y se cierra."""
        self._sem_cargar_catalogo()
        grupos = []
        for f in self._sem_catalogo:
            if f["grupo"] not in grupos:
                grupos.append(f["grupo"])
        etiqueta_grupo = {
            g: GRUPOS_ETIQUETAS.get(g, g.capitalize()) for g in grupos
        }
        marco = ttk.Frame(tree, style="Gym.TFrame")
        combo_g = ttk.Combobox(
            marco,
            values=["Todos"] + [etiqueta_grupo[g] for g in grupos],
            state="readonly", width=11,
        )
        combo_g.current(0)
        combo_e = ttk.Combobox(
            marco, values=list(self._sem_opciones), state="readonly",
            width=44,
        )
        if valor_actual and valor_actual in self._sem_opciones:
            combo_e.set(valor_actual)
        combo_g.pack(side="left", padx=(0, 3))
        combo_e.pack(side="left")
        marco.place(
            x=caja[0], y=caja[1], w=max(caja[2], 430), h=caja[3]
        )
        self._sem_editor = marco
        bruto = {etiqueta_grupo[g]: g for g in grupos}

        def filtrar(_event=None):
            elegido = bruto.get(combo_g.get())
            if elegido is None:
                combo_e.configure(values=list(self._sem_opciones))
            else:
                combo_e.configure(values=[
                    v for v in self._sem_opciones
                    if f" — {elegido} #" in v
                ])
            combo_e.set("")

        combo_g.bind("<<ComboboxSelected>>", filtrar)

        def commit(_event=None):
            elegido = combo_e.get().strip()
            if not elegido or elegido not in self._sem_opciones:
                self._sem_cerrar_editor()
                return
            self._sem_cerrar_editor()
            al_elegir(elegido)

        combo_e.bind("<<ComboboxSelected>>", commit)
        combo_e.bind("<Return>", commit)
        for combo in (combo_g, combo_e):
            combo.bind("<Escape>", lambda _e: self._sem_cerrar_editor())
        combo_e.focus_set()

    def _sem_anadir_primero(self, event=None):
        """Fila de invitación de un día sin ejercicios: despliega el
        editor de dos niveles (grupo y ejercicio) para añadir el
        primero de la sesión; si el día descansaba, la sesión se crea
        con el nombre del día."""
        tree = self.tree_sem_ej
        caja = tree.bbox("nuevo", "ejercicio")
        if not caja:
            return
        self._sem_cerrar_editor()

        def al_elegir(elegido):
            self._sem_insertar_ejercicio(-1, elegido)

        self._sem_editor_ejercicio(tree, caja, "", al_elegir)

    def _sem_cargar_catalogo(self):
        """Catálogo completo de ejercicios para la celda Ejercicio:
        etiqueta «nombre — grupo #num» → (grupo, num)."""
        if self._sem_catalogo:
            return
        filas = []
        try:
            conn = database.get_connection()
            try:
                conn.row_factory = sqlite3.Row
                filas = conn.execute(
                    "SELECT grupo, num, nombre, equipo FROM rutinas_ejercicios "
                    "ORDER BY grupo, CAST(num AS INTEGER)"
                ).fetchall()
            finally:
                conn.close()
            filas = [dict(f) for f in filas]
        except Exception:
            filas = []
        self._sem_catalogo = filas
        for f in filas:
            etiqueta = f"{f['nombre']} — {f['grupo']} #{f['num']}"
            self._sem_opciones[etiqueta] = {
                "grupo": f["grupo"], "num": f["num"],
            }

    def _sem_cargar_grupos_anadir(self):
        """Grupos del catálogo para el desplegable de grupo de «Añadir
        del catálogo», en el orden con que la app clasifica los
        ejercicios (GRUPOS_PREFERIDOS); alguno que no esté ahí va al
        final. Deja etiqueta → grupo en _sem_grupos_anadir y le da a la
        lista abierta el alto del grupo más grande para que se vea
        entero (Tk enseña 10 renglones y esconde el resto)."""
        conteo = {}
        for f in self._sem_catalogo:
            conteo[f["grupo"]] = conteo.get(f["grupo"], 0) + 1
        presentes = list(conteo)
        self._sem_grupos_anadir = {}
        for g in GRUPOS_PREFERIDOS + tuple(presentes):
            if g in presentes:
                self._sem_grupos_anadir[
                    GRUPOS_ETIQUETAS.get(g, g.capitalize())
                ] = g
        self.combo_sem_anadir_grupo.configure(
            values=("Todos",) + tuple(self._sem_grupos_anadir)
        )
        self.combo_sem_anadir.configure(
            height=max(conteo.values(), default=10)
        )

    def _sem_filtrar_anadir(self, _event=None):
        """Lista del desplegable de ejercicio de «Añadir del catálogo»
        según el grupo elegido en el desplegable de al lado: «Todos»
        (por defecto) deja el catálogo completo. Al cambiar de grupo se
        limpia el ejercicio elegido para no añadir uno de otro grupo."""
        grupo = self._sem_grupos_anadir.get(self.combo_sem_anadir_grupo.get())
        valores = [
            etiqueta for etiqueta, destino in self._sem_opciones.items()
            if grupo is None or destino["grupo"] == grupo
        ]
        self.combo_sem_anadir.configure(values=valores)
        self.combo_sem_anadir.set("")

    def _sem_ajustar_etiqueta_anadir(self):
        """Etiqueta «Añadir del catálogo:» a la vista solo si la fila
        alcanza para ella, el grupo, la lista con su ancho de origen y el
        botón: en la ventana mínima (880 px) se oculta en vez de apretar
        la lista o cortar el botón, y vuelve al ensanchar la ventana
        (igual que el resumen de Objetivo)."""
        fila = self.fila_sem_anadir
        etiqueta = self.lbl_sem_anadir
        visible = etiqueta.winfo_manager() == "pack"
        # ancho que necesita la fila entera: el que ya pide más la
        # etiqueta mientras está oculta (su separación va en el
        # desplegable del grupo y no se quita)
        necesario = fila.winfo_reqwidth()
        if not visible:
            necesario += etiqueta.winfo_reqwidth()
        mostrar = fila.winfo_width() >= necesario
        if mostrar and not visible:
            etiqueta.pack(side="left", before=self.combo_sem_anadir_grupo)
        elif visible and not mostrar:
            etiqueta.pack_forget()

    def _sem_ensanchar_lista(self, _event=None):
        """Ensancha al abrirse la lista desplegable del ejercicio de
        «Añadir del catálogo»: los nombres del catálogo llegan a 114
        caracteres y en el desplegable se cortaban. Toma el ancho del
        nombre más largo (o el del desplegable si ya es mayor) sin
        salirse de la pantalla. Si Tk cambia por dentro y algo falla,
        se queda la lista normal."""
        combo = self.combo_sem_anadir
        try:
            tcl = combo.tk
            lista = tcl.call("ttk::combobox::PopdownWindow", str(combo))
            if tcl.call("wm", "state", lista) != "normal":
                return
            valores = [str(v) for v in combo["values"]]
            fuente = tcl.call(lista + ".f.l", "cget", "-font")
            texto = max(
                (tcl.call("font", "measure", fuente, v) for v in valores),
                default=0,
            )
            # lo que ocupa la lista alrededor del texto (bordes y la
            # barra de desplazamiento cuando la trae)
            marco = (
                tcl.call("winfo", "reqwidth", lista)
                - tcl.call("winfo", "reqwidth", lista + ".f.l")
            )
            ancho = max(combo.winfo_width(), texto + marco + 8)
            x = combo.winfo_rootx()
            if x + ancho > combo.winfo_screenwidth():
                x = max(0, combo.winfo_screenwidth() - ancho)
            alto = tcl.call("winfo", "reqheight", lista)
            y = combo.winfo_rooty() + combo.winfo_height()
            if y + alto > combo.winfo_screenheight():
                y = max(0, combo.winfo_rooty() - alto)
            tcl.call("wm", "geometry", lista, f"{ancho}x{alto}+{x}+{y}")
        except tk.TclError:
            pass

    # ------------------------------------------------------------------
    # Pesos desde el 1RM (recomendación bibliográfica por semana)
    # ------------------------------------------------------------------
    def _rm_mapa(self):
        """1RM por ejercicio (nombre normalizado → kg) para calcular los
        pesos de la rutina: los registros guardados del paciente activo
        (el más reciente de cada ejercicio, get_uno_rm ordena DESC) y,
        si no está guardado, el último calculado en la sesión."""
        mapa = {}
        paciente_id = self._paciente_actual()
        if paciente_id is not None:
            try:
                registros = database.get_uno_rm(paciente_id)
            except Exception:
                registros = []
            for reg in registros:
                nombre = _normalizar(reg.get("ejercicio"))
                if (nombre and reg.get("resultado")
                        and nombre not in mapa):
                    mapa[nombre] = float(reg["resultado"])
        sesion = self.rm_sesion or {}
        nombre = _normalizar(sesion.get("ejercicio"))
        if nombre and sesion.get("resultado") and nombre not in mapa:
            mapa[nombre] = float(sesion["resultado"])
        return mapa

    def _sem_pesos_desde_1rm(self):
        """Llena la columna Peso de la semana que se está diseñando con el
        1RM registrado del paciente según su NIVEL y su OBJETIVO (menú
        🏋 1RM ▾ y selector de objetivo: ACSM 2009): el % base del nivel,
        limitado por el cuadro 18.8 del NSCA para las repeticiones del
        ejercicio, redondeado a discos de 2.5 kg. Recalculo explícito:
        sobrescribe los pesos existentes."""
        mapa = self._rm_mapa()
        if not mapa:
            messagebox.showinfo(
                "Pesos desde 1RM",
                "El paciente no tiene 1RM registrados: abre la "
                "calculadora (🏋 1RM ▾ → Abrir calculadora 1RM), "
                "calcula y GUARDA al menos un ejercicio.",
                parent=self.marco_sem,
            )
            return
        nivel = self._sem_nivel_var.get()
        objetivo = self._sem_objetivo()
        pct_base = _sem_pct_nivel(nivel, objetivo)
        llenados = 0
        sin_rm = []
        for dia in DIAS_SEMANA:
            for ej in self._sem_datos[dia]["ejercicios"]:
                nombre = _normalizar(ej.get("nombre"))
                rm = mapa.get(nombre)
                pct = _sem_pct_reps(ej.get("repeticiones"), nivel,
                                    objetivo)
                if rm and pct:
                    peso = _discos_2_5(rm * pct / 100.0)
                    ej["peso"] = f"{peso:g} kg"
                    llenados += 1
                elif ej.get("nombre") and ej.get("nombre") not in sin_rm:
                    sin_rm.append(ej.get("nombre"))
        self._sem_pintar_ejercicios()
        detalle = ""
        if sin_rm:
            detalle = (" Sin 1RM registrado (quedaron sin peso): "
                       + ", ".join(sin_rm[:5])
                       + ("…" if len(sin_rm) > 5 else "")
                       + ". Regístralos con 🏋 1RM ▾.")
        self._mensaje(
            f"Pesos desde 1RM · nivel {nivel} · objetivo "
            f"{objetivo}: {llenados} ejercicios cargados al "
            f"{pct_base:g} % del 1RM como tope "
            f"({_sem_base_objetivo(objetivo, nivel)}), limitado por las "
            "repeticiones de cada ejercicio (cuadro 18.8 del NSCA)."
            + detalle
        )

    def _sem_aplicar_rm_guardado(self, datos):
        """Al GUARDAR un 1RM en la calculadora (abierta desde la rutina
        semanal) se aplica AL EJERCICIO en la semana que se está
        diseñando: peso = % del 1RM del nivel y el objetivo del paciente
        para sus repeticiones (limitado por el cuadro 18.8 NSCA),
        redondeado a discos de 2.5 kg.
        Llena todas las apariciones del ejercicio (mismo nombre) en
        todos los días."""
        nombre = _normalizar(datos.get("ejercicio"))
        rm = datos.get("resultado")
        if not nombre or not rm:
            return
        nivel = self._sem_nivel_var.get()
        objetivo = self._sem_objetivo()
        llenadas = 0
        reps_ref = pct_ref = peso_ref = None
        for dia in DIAS_SEMANA:
            for ej in self._sem_datos[dia]["ejercicios"]:
                if _normalizar(ej.get("nombre")) != nombre:
                    continue
                pct = _sem_pct_reps(ej.get("repeticiones"), nivel,
                                    objetivo)
                if not pct:
                    continue
                peso = _discos_2_5(rm * pct / 100.0)
                ej["peso"] = f"{peso:g} kg"
                llenadas += 1
                if reps_ref is None:
                    reps_ref = ej.get("repeticiones")
                    pct_ref = pct
                    peso_ref = ej["peso"]
        if not llenadas:
            self._mensaje(
                f"1RM de {datos.get('ejercicio')} ({rm:g} kg) guardado "
                "para el paciente: el ejercicio no está en la semana "
                "diseñada en las tablas."
            )
            return
        self._sem_pintar_ejercicios()
        self._mensaje(
            f"{datos.get('ejercicio')}: 1RM de {rm:g} kg GUARDADO y "
            f"aplicado (nivel {nivel} · objetivo {objetivo}, "
            f"{pct_ref:g} % para "
            f"{reps_ref} reps, cuadro 18.8 NSCA) → {peso_ref}."
        )

    # ------------------------------------------------------------------
    # Objetivo del paciente (ACSM 2009): decide el % del 1RM
    # ------------------------------------------------------------------
    def _sem_objetivo(self):
        """Objetivo elegido en el panel de la rutina semanal (Fuerza /
        Hipertrofia / Resistencia); Hipertrofia si no hay elección
        válida."""
        var = getattr(self, "_sem_objetivo_var", None)
        valor = var.get() if var is not None else None
        return valor if valor in SEM_OBJETIVOS_ACSM else SEM_OBJETIVO_DEFECTO

    def _sem_actualizar_resumen_objetivo(self):
        """Prescripción corta del ACSM 2009 para el objetivo elegido, a la
        derecha del selector (visible solo si cabe entera)."""
        etiqueta = getattr(self, "lbl_sem_objetivo", None)
        if etiqueta is None:
            return
        etiqueta.configure(
            text=_sem_cfg_objetivo(self._sem_objetivo())["resumen_corto"])
        self._sem_ajustar_resumen_objetivo()

    def _sem_ajustar_resumen_objetivo(self):
        """Muestra la prescripción corta del objetivo cuando cabe entera a
        la derecha de la fila; en un panel angosto (ventana mínima de
        880 px) la oculta en vez de cortarla."""
        import tkinter.font

        fila = getattr(self, "fila_sem_objetivo", None)
        etiqueta = getattr(self, "lbl_sem_objetivo", None)
        if fila is None or etiqueta is None:
            return
        ancho_texto = tkinter.font.Font(
            font=etiqueta["font"]).measure(etiqueta["text"])
        resto = max(
            [w.winfo_x() + w.winfo_width()
             for w in fila.winfo_children() if w is not etiqueta] or [0])
        cabe = fila.winfo_width() - resto - 16 >= ancho_texto
        if cabe and not etiqueta.winfo_manager():
            etiqueta.pack(side="right", padx=(8, 0))
        elif not cabe and etiqueta.winfo_manager():
            etiqueta.pack_forget()

    def _sem_abrir_1rm_fila(self):
        """Calculadora de 1RM preseleccionada con el ejercicio de la fila
        elegida de la tabla del día y con la lista de los ejercicios de
        la rutina cargada (con su 1RM si ya está registrado) para
        calcularlos uno a uno. Al GUARDAR, `_sem_aplicar_rm_guardado`
        deja el ejercicio con su peso en todos sus días de la semana; si
        solo calcula sin guardar, al cerrar queda el peso recomendado en
        esa fila."""
        import calculadora_1rm

        sel = self.tree_sem_ej.selection()
        idx = None
        ejercicio = None
        if sel and sel[0].isdigit():
            idx = int(sel[0])
            ejercicios = self._sem_datos[self._sem_dia]["ejercicios"]
            if 0 <= idx < len(ejercicios):
                ejercicio = ejercicios[idx].get("nombre")
        # ejercicios de la rutina cargada (sin repetir, en orden de días)
        # con su 1RM guardado si ya existe, para el panel del diálogo
        ejercicios_rutina = self._sem_ejercicios_cargada()
        nivel = self._sem_nivel_var.get()
        objetivo = self._sem_objetivo()
        nivel_info = (f"Nivel {nivel} · Objetivo {objetivo}: "
                      f"{_sem_base_objetivo(objetivo, nivel)}")
        resultado = calculadora_1rm.abrir_dialogo_1rm(
            self.marco, self.app, ejercicio=ejercicio,
            al_guardar=self._sem_aplicar_rm_guardado,
            ejercicios_rutina=ejercicios_rutina,
            nivel_info=nivel_info)
        if not resultado:
            return
        self.rm_sesion = resultado
        activo = (f"1RM activo: {resultado['ejercicio']} "
                  f"{resultado['resultado']:g} kg")
        if idx is None:
            self._mensaje(activo)
            return
        ejercicios = self._sem_datos[self._sem_dia]["ejercicios"]
        if not 0 <= idx < len(ejercicios):
            self._mensaje(activo)
            return
        ej = ejercicios[idx]
        if _normalizar(ej.get("nombre")) != _normalizar(
                resultado["ejercicio"]):
            # el 1RM calculado es de otro ejercicio: no toca la fila
            self._mensaje(activo)
            return
        nivel = self._sem_nivel_var.get()
        objetivo = self._sem_objetivo()
        pct = _sem_pct_reps(ej.get("repeticiones"), nivel, objetivo)
        if not pct:
            self._mensaje(
                activo + " (la fila no tiene repeticiones "
                "interpretables para el % del 1RM)."
            )
            return
        peso = _discos_2_5(resultado["resultado"] * pct / 100.0)
        ej["peso"] = f"{peso:g} kg"
        self._sem_pintar_ejercicios()
        self._mensaje(
            f"{ej.get('nombre')}: 1RM {resultado['resultado']:g} kg × "
            f"{pct:g} % para {ej.get('repeticiones')} reps → "
            f"{ej['peso']} (nivel {nivel} · objetivo {objetivo}; al "
            "GUARDAR se aplica al ejercicio en toda la semana)."
        )

    # ------------------------------------------------------------------
    # Añadir, quitar, reordenar y traer rutinas guardadas al día
    # ------------------------------------------------------------------
    def _sem_agregar_ejercicio(self):
        """Añade a la tabla del día el ejercicio elegido en la lista
        'Añadir del catálogo' (con 3×12 y 60 s para editar en
        celda); funciona también en sesiones nuevas y vacías."""
        info = self._sem_datos[self._sem_dia]
        if not info["sesion"]:
            info["sesion"] = f"Sesión {self._sem_dia}"
        etiqueta = self.combo_sem_anadir.get()
        destino = self._sem_opciones.get(etiqueta)
        if not destino:
            self._mensaje(
                "Elige un ejercicio en la lista «Añadir del catálogo»."
            )
            return
        try:
            ficha = database.get_rutina_ejercicio(
                destino["grupo"], destino["num"]
            )
        except Exception:
            ficha = None
        info["ejercicios"].append(
            self._sem_ficha_con_prescripcion(
                {
                    "grupo": destino["grupo"],
                    "num": destino["num"],
                    "nombre": (ficha or {}).get("nombre") or etiqueta,
                    "equipo": (ficha or {}).get("equipo") or "",
                }
            )
        )
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self.tree_sem_ej.see(str(len(info["ejercicios"]) - 1))

    def _sem_insertar_ejercicio(self, idx, etiqueta):
        """Añade un ejercicio nuevo del catálogo debajo de la fila
        idx de la tabla (doble clic en #): crea la sesión si el día
        descansaba y deja 3×12 con 60 s para editar en la celda."""
        destino = self._sem_opciones.get(etiqueta)
        if not destino:
            self._mensaje("Ese ejercicio no está en el catálogo.")
            return
        info = self._sem_datos[self._sem_dia]
        if not info["sesion"]:
            info["sesion"] = f"Sesión {self._sem_dia}"
        try:
            ficha = database.get_rutina_ejercicio(
                destino["grupo"], destino["num"]
            )
        except Exception:
            ficha = None
        nuevo = self._sem_ficha_con_prescripcion(
            {
                "grupo": destino["grupo"],
                "num": destino["num"],
                "nombre": (ficha or {}).get("nombre") or etiqueta,
                "equipo": (ficha or {}).get("equipo") or "",
            }
        )
        ejercicios = info["ejercicios"]
        posicion = min(idx + 1, len(ejercicios))
        ejercicios.insert(posicion, nuevo)
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self.tree_sem_ej.selection_set(str(posicion))
        self.tree_sem_ej.see(str(posicion))
        self._mensaje(
            f"Ejercicio añadido en {self._sem_dia}: "
            f"{nuevo['nombre']} (posición {posicion + 1})."
        )

    def _sem_quitar_ejercicio(self):
        sel = self.tree_sem_ej.selection()
        if not sel or not sel[0].isdigit():
            return
        idx = int(sel[0])
        ejercicios = self._sem_datos[self._sem_dia]["ejercicios"]
        if 0 <= idx < len(ejercicios):
            ejercicios.pop(idx)
            self._sem_pintar_semana()
            self._sem_pintar_ejercicios()

    def _sem_mover(self, delta):
        sel = self.tree_sem_ej.selection()
        if not sel or not sel[0].isdigit():
            return
        idx = int(sel[0])
        ejercicios = self._sem_datos[self._sem_dia]["ejercicios"]
        destino = idx + delta
        if not 0 <= idx < len(ejercicios) or not 0 <= destino < len(ejercicios):
            return
        ejercicios[idx], ejercicios[destino] = (
            ejercicios[destino], ejercicios[idx],
        )
        self._sem_pintar_ejercicios()
        self.tree_sem_ej.selection_set(str(destino))
        self.tree_sem_ej.see(str(destino))

    def _sem_agregar_guardada_al_dia(self):
        """Agrega al día seleccionado los ejercicios de una rutina simple
        guardada en la biblioteca (con su prescripción)."""
        etiqueta = self.combo_sem_simple.get()
        guardada = next(
            (r for r in getattr(self, "_sem_simples", [])
             if r["nombre"] == etiqueta),
            None,
        )
        if not guardada:
            self._mensaje("Elige una rutina guardada de la lista.")
            return
        try:
            rutina = database.get_rutina_guardada(guardada["id_rutina_guardada"])
        except Exception:
            rutina = None
        ejercicios = [
            e for e in (rutina or {}).get("ejercicios", [])
            if not e.get("descanso")
        ]
        if not ejercicios:
            self._mensaje("La rutina guardada está vacía.")
            return
        info = self._sem_datos[self._sem_dia]
        if not info["sesion"]:
            info["sesion"] = guardada["nombre"]
        for e in ejercicios:
            info["ejercicios"].append(self._sem_ficha_con_prescripcion(dict(e)))
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self._mensaje(
            f"Agregados {len(ejercicios)} ejercicios de "
            f"«{guardada['nombre']}» al día {self._sem_dia}."
        )

    def _sem_guardar_dia_simple(self):
        """Guarda los ejercicios del día seleccionado como una rutina
        simple NUEVA en la biblioteca (upsert por nombre): usa el
        nombre del campo Nombre o, si está vacío, el de la sesión del
        día; queda disponible en el desplegable ★ y en el combo."""
        ejercicios = self._sem_datos[self._sem_dia]["ejercicios"]
        if not ejercicios:
            self._mensaje("El día no tiene ejercicios para guardar.")
            return
        nombre = self.entrada_sem_nombre.get().strip()
        if not nombre:
            nombre = (self._sem_datos[self._sem_dia]["sesion"]
                      or f"Rutina {self._sem_dia}")
        filas = []
        for i, ej in enumerate(ejercicios, start=1):
            filas.append(
                {
                    "dia": "", "orden": i, "descanso": 0,
                    "grupo": ej.get("grupo"), "num": ej.get("num"),
                    "nombre": ej.get("nombre"), "equipo": ej.get("equipo"),
                    "series": ej.get("series") or "",
                    "repeticiones": ej.get("repeticiones") or "",
                    "descanso_rep": ej.get("descanso_rep") or "",
                    "descanso_series": ej.get("descanso_series") or "",
                    "peso": ej.get("peso") or "",
                    "notas": "",
                }
            )
        try:
            database.guardar_rutina_guardada(nombre, 0, filas)
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo guardar la rutina:\n{error}"
            )
            return
        self._sem_refrescar_selector()
        self._mensaje(
            f"Rutina nueva guardada: «{nombre}» "
            f"({len(ejercicios)} ejercicios del {self._sem_dia})."
        )

    def _sem_eliminar_simple(self):
        """Elimina de la biblioteca la rutina simple (★) elegida en el
        combo, con confirmación."""
        etiqueta = self.combo_sem_simple.get()
        rutina = next((r for r in getattr(self, "_sem_simples", [])
                       if r["nombre"] == etiqueta), None)
        if rutina is None:
            self._mensaje(
                "Elige en la lista la rutina guardada que quieras eliminar."
            )
            return
        if not messagebox.askyesno(
                "Eliminar rutina guardada",
                f"¿Eliminar de la biblioteca la rutina "
                f"«{rutina['nombre']}»?",
                parent=self.marco_sem):
            return
        try:
            database.delete_rutina_guardada(rutina["id_rutina_guardada"])
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo eliminar la rutina guardada:\n{error}"
            )
            return
        self._sem_refrescar_selector()
        self._mensaje(f"Rutina guardada eliminada: «{rutina['nombre']}».")

    # ------------------------------------------------------------------
    # Guardar, aplicar y eliminar la rutina semanal
    # ------------------------------------------------------------------
    def _sem_guardar(self):
        """Guarda la semana de las tablas como rutina semanal con nombre
        (upsert por nombre): sesiones, descansos y la prescripción de cada
        ejercicio quedan en la biblioteca."""
        nombre = self.entrada_sem_nombre.get().strip()
        if not nombre:
            self._mensaje("Escribe un nombre para guardar la rutina semanal.")
            return
        total = sum(len(d["ejercicios"]) for d in self._sem_datos.values())
        if not total:
            self._mensaje("La semana está vacía: añade ejercicios antes de guardar.")
            return
        filas = []
        for dia in DIAS_SEMANA:
            info = self._sem_datos[dia]
            if not info["sesion"]:
                filas.append(
                    {
                        "dia": dia, "orden": 1, "descanso": 1,
                        "grupo": None, "num": None, "nombre": "Descanso",
                        "equipo": "", "series": "", "repeticiones": "",
                        "descanso_rep": "", "descanso_series": "", "peso": "",
                        "notas": "",
                    }
                )
                continue
            for i, ej in enumerate(info["ejercicios"], start=1):
                filas.append(
                    {
                        "dia": dia, "orden": i, "descanso": 0,
                        "grupo": ej.get("grupo"), "num": ej.get("num"),
                        "nombre": ej.get("nombre"), "equipo": ej.get("equipo"),
                        "series": ej.get("series") or "",
                        "repeticiones": ej.get("repeticiones") or "",
                        "descanso_rep": ej.get("descanso_rep") or "",
                        "descanso_series": ej.get("descanso_series") or "",
                        "peso": ej.get("peso") or "",
                        "notas": info["sesion"],
                    }
                )
        try:
            database.guardar_rutina_guardada(nombre, True, filas)
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo guardar la rutina semanal:\n{error}"
            )
            return
        self._sem_nombre = nombre
        self._sem_origen = "guardada"
        self._sem_refrescar_selector()
        # ya está en la biblioteca: la semana de las tablas queda sin
        # cambios pendientes (con o sin paciente al que aplicarla)
        self._sem_tomar_foto()
        # guarda para el paciente: aplica la semana de las tablas
        if self._sem_aplicar_al_paciente(nombre):
            self.dia_actual = next(
                (d for d in DIAS_SEMANA if self._sem_datos[d]["sesion"]),
                DIAS_SEMANA[0],
            )
            self._cargar_rutina()
            self._marcar_rutina_guardada()
            self._mensaje(
                f"Rutina semanal guardada y aplicada al paciente: "
                f"«{nombre}» ({total} ejercicios)."
            )
        else:
            self._mensaje(
                f"Rutina semanal guardada en la biblioteca: «{nombre}» "
                f"({total} ejercicios). Sin paciente seleccionado para "
                "aplicarla."
            )

    @staticmethod
    def _sem_detalle_json(datos):
        """JSON del historial para una semana `datos`
        ({dia: {sesion, ejercicios}}): los 7 días con su sesión y la
        prescripción de cada ejercicio."""
        return json.dumps(
            [
                {
                    "dia": dia,
                    "sesion": datos[dia]["sesion"] or "",
                    "ejercicios": [
                        {
                            k: ej.get(k)
                            for k in (
                                "grupo", "num", "nombre", "equipo",
                                "series", "repeticiones", "descanso_rep",
                                "descanso_series", "peso",
                            )
                        }
                        for ej in datos[dia]["ejercicios"]
                    ],
                }
                for dia in DIAS_SEMANA
            ],
            ensure_ascii=False,
        )

    def _sem_escribir_rutina_paciente(self, paciente_id, datos):
        """Reemplaza la rutina activa del paciente con la semana `datos`:
        borra sus 7 días, inserta ejercicios y descansos."""
        database.delete_rutinas_paciente(paciente_id)
        for dia in DIAS_SEMANA:
            info = datos[dia]
            if not info["sesion"] or not info["ejercicios"]:
                database.marcar_descanso(paciente_id, dia)
                continue
            for ej in info["ejercicios"]:
                database.insert_rutina_paciente(
                    {
                        "paciente_id": paciente_id,
                        "dia": dia,
                        "grupo": ej.get("grupo"),
                        "num": ej.get("num"),
                        "nombre": ej.get("nombre"),
                        "equipo": ej.get("equipo"),
                        "series": ej.get("series") or "",
                        "repeticiones": ej.get("repeticiones") or "",
                        "descanso_rep": ej.get("descanso_rep") or "",
                        "descanso_series": ej.get("descanso_series") or "",
                        "peso": ej.get("peso") or "",
                        "notas": info["sesion"],
                    }
                )

    def _sem_escribir_semana(self, paciente_id, datos, nombre):
        """Escribe `datos` como rutina activa del paciente (borra su
        semana, inserta ejercicios y descansos), la etiqueta y guarda una
        copia en el historial: el núcleo de APLICAR AL PACIENTE, sin
        avisos ni refresco de pantalla. (True, '') o (False, motivo)."""
        try:
            self._sem_escribir_rutina_paciente(paciente_id, datos)
            database.marcar_semana_aplicada(paciente_id, nombre)
        except Exception as error:
            return False, f"No se pudo aplicar la rutina semanal:\n{error}"
        # historial: copia de la semana guardada del paciente con fecha
        try:
            database.guardar_rutina_historial(
                paciente_id, nombre, self._sem_detalle_json(datos)
            )
        except Exception:
            pass   # el historial no debe impedir la aplicación
        return True, ""

    def _sem_aplicar_al_paciente(self, nombre):
        """Escribe la semana de las tablas en la rutina del paciente:
        borra su semana actual, inserta ejercicios y descansos y
        etiqueta la semana aplicada. True si se escribió en la BD.
        (Núcleo común de GUARDAR y APLICAR AL PACIENTE.)"""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            return False
        ok, motivo = self._sem_escribir_semana(
            paciente_id, self._sem_datos, nombre
        )
        if not ok:
            messagebox.showerror("Rutinas", motivo)
            return False
        self._sem_tomar_foto()
        # refresca el historial de Semana y el del paciente
        try:
            self._sem_refrescar_historial()
            self._refrescar_historial_pac()
        except Exception:
            pass
        return True

    def _sem_aplicar(self):
        """Aplica la semana de las tablas a la rutina del paciente:
        reemplaza sus 7 días (ejercicios y descansos), carga el primer
        día entrenable en la sub-pestaña Rutina y cierra las tablas.
        (Para guardar además en la biblioteca, usa GUARDAR.)"""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            self._mensaje(
                "Selecciona un paciente antes de aplicar la rutina semanal."
            )
            return
        nombre = (
            self.entrada_sem_nombre.get().strip()
            or self._sem_nombre
            or "Semana del paciente"
        )
        if not self._sem_aplicar_al_paciente(nombre):
            return
        self.dia_actual = next(
            (d for d in DIAS_SEMANA if self._sem_datos[d]["sesion"]),
            DIAS_SEMANA[0],
        )
        self._cargar_rutina()
        self._marcar_rutina_guardada()
        self._mensaje(f"Rutina semanal aplicada: «{nombre}».")
        # cierra las tablas semanales y muestra la semana aplicada
        self._sem_cerrar_panel()
        try:
            self.notebook_rut.select(1)   # sub-pestaña Rutina
        except Exception:
            pass

    def _sem_refrescar_historial(self):
        """Tabla del historial: las rutinas semanales guardadas del
        paciente con su fecha, la más reciente primero."""
        if not hasattr(self, "tree_sem_historial"):
            return
        for iid in self.tree_sem_historial.get_children():
            self.tree_sem_historial.delete(iid)
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            self.tree_sem_historial.insert(
                "", "end", iid="sin",
                values=("Sin paciente seleccionado", "—", "—", "—"),
            )
            return
        try:
            entradas = database.get_rutinas_historial(paciente_id)
        except Exception:
            entradas = []
        if not entradas:
            self.tree_sem_historial.insert(
                "", "end", iid="sin",
                values=(
                    "Aún no hay rutinas guardadas para este paciente",
                    "—", "—", "—",
                ),
            )
            return
        for e in entradas:
            self.tree_sem_historial.insert(
                "", "end", iid=str(e["id_historial"]),
                values=(
                    e["nombre_semana"], e["fecha"],
                    e["ejercicios"], e["dias"],
                ),
            )

    def _sem_cargar_historial(self):
        """Carga en las tablas la rutina guardada del paciente elegida
        en el historial (doble clic): restaura los 7 días con su
        sesión y ejercicios y deja el nombre en el campo Nombre, lista
        para editarla y volver a aplicar o guardar."""
        tree = self.tree_sem_historial
        sel = tree.selection()
        if not sel or not sel[0].isdigit():
            self._mensaje(
                "Elige una rutina guardada del paciente en el historial."
            )
            return
        try:
            entrada = database.get_rutina_historial(int(sel[0]))
        except Exception:
            entrada = None
        if not entrada:
            self._mensaje("No se pudo leer la rutina guardada del paciente.")
            return
        self._sem_definir_datos(self._sem_semana_vacia())
        for d in entrada.get("dias", []):
            dia = d.get("dia") or "Lunes"
            if dia not in self._sem_datos:
                continue
            sesion = (d.get("sesion") or "").strip() or None
            self._sem_datos[dia]["sesion"] = sesion
            self._sem_datos[dia]["ejercicios"] = [
                self._sem_ficha_con_prescripcion(dict(e))
                for e in d.get("ejercicios", [])
            ]
        self._sem_nombre = entrada.get("nombre_semana") or "Rutina del paciente"
        self._sem_origen = "paciente"
        self._sem_guardada_id = None
        self.entrada_sem_nombre.delete(0, tk.END)
        self.entrada_sem_nombre.insert(0, self._sem_nombre)
        self._sem_dia = next(
            (d for d in DIAS_SEMANA if self._sem_datos[d]["sesion"]),
            DIAS_SEMANA[0],
        )
        self._sem_pintar_semana()
        self._sem_pintar_ejercicios()
        self._sem_tomar_foto()
        self._mensaje(
            f"Rutina del paciente cargada: «{self._sem_nombre}» "
            f"(guardada {entrada.get('fecha') or '—'})."
        )

    def _sem_eliminar_historial(self):
        """Elimina del historial del paciente la rutina semanal
        seleccionada (con confirmación): la copia guardada desaparece de
        la lista y ya no se puede cargar con doble clic. La rutina activa
        del paciente no se toca."""
        sel = self.tree_sem_historial.selection()
        if not sel or not sel[0].isdigit():
            self._mensaje(
                "Elige en el historial la rutina guardada que quieras "
                "eliminar."
            )
            return
        try:
            entrada = database.get_rutina_historial(int(sel[0]))
        except Exception:
            entrada = None
        nombre = (entrada or {}).get("nombre_semana") or "rutina guardada"
        if not messagebox.askyesno(
                "Eliminar del historial",
                f"¿Eliminar del historial del paciente la rutina "
                f"«{nombre}»?",
                parent=self.marco_sem):
            return
        try:
            database.delete_rutina_historial(int(sel[0]))
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo eliminar del historial:\n{error}"
            )
            return
        self._sem_refrescar_historial()
        self._refrescar_historial_pac()
        self._mensaje(f"Eliminada del historial: «{nombre}».")

    def _abrir_menu_sem_imprimir(self):
        """Despliega las opciones de impresión de la semana debajo del
        botón IMPRIMIR SEMANA."""
        boton = self.btn_sem_imprimir
        self.menu_sem_imprimir.tk_popup(
            boton.winfo_rootx(),
            boton.winfo_rooty() + boton.winfo_height(),
        )

    def _abrir_menu_sem_guardar(self):
        """Despliega las opciones de Guardar PDF de la semana debajo del
        botón GUARDAR PDF."""
        boton = self.btn_sem_guardar_pdf
        self.menu_sem_guardar.tk_popup(
            boton.winfo_rootx(),
            boton.winfo_rooty() + boton.winfo_height(),
        )

    def _sem_imprimir(self, modo="todo", guardar=False):
        """Genera el PDF de la rutina semanal tal como está en las
        tablas (vista de la semana, tabla por día y detalle con
        ilustraciones del catálogo) en el modo elegido ("tabla", solo
        el plan y las tablas; "descripcion", solo el detalle; "todo",
        ambos) y lo abre; funciona con o sin paciente seleccionado. Con
        guardar=True pide carpeta y nombre y el PDF se escribe ahí."""
        plan = []
        for dia in DIAS_SEMANA:
            info = self._sem_datos[dia]
            if not info["sesion"]:
                # los días de descanso entran como fila marcada
                plan.append(
                    {
                        "dia": dia, "orden": 1, "descanso": 1,
                        "nombre": "Descanso", "equipo": "",
                        "series": "", "repeticiones": "",
                        "descanso_rep": "", "descanso_series": "",
                        "peso": "", "notas": "",
                        "grupo": None, "num": None,
                    }
                )
                continue
            for i, ej in enumerate(info["ejercicios"], start=1):
                fila = {
                    "dia": dia,
                    "orden": i,
                    "descanso": 0,
                    "grupo": ej.get("grupo"),
                    "num": ej.get("num"),
                    "nombre": ej.get("nombre"),
                    "equipo": ej.get("equipo"),
                    "series": ej.get("series") or "",
                    "repeticiones": ej.get("repeticiones") or "",
                    "descanso_rep": ej.get("descanso_rep") or "",
                    "descanso_series": ej.get("descanso_series") or "",
                    "peso": ej.get("peso") or "",
                    "notas": info["sesion"],
                }
                try:
                    ficha = database.get_rutina_ejercicio(
                        fila["grupo"], fila["num"]
                    )
                except Exception:
                    ficha = None
                if ficha:
                    for campo in ("descripcion", "imagen_blob",
                                  "imagen_nombre"):
                        fila[campo] = ficha.get(campo)
                plan.append(fila)
        if not any(not f.get("descanso") for f in plan):
            self._mensaje(
                "La semana está vacía: añade ejercicios antes de imprimir."
            )
            return
        paciente_id = self._paciente_actual()
        paciente = {}
        if paciente_id is not None:
            try:
                paciente = database.obtener_paciente(paciente_id) or {}
            except Exception:
                paciente = {}
        nombre = (
            self.entrada_sem_nombre.get().strip()
            or getattr(self, "_sem_nombre", "")
            or "Rutina semanal"
        )
        if paciente.get("nombre"):
            nombre = f"{nombre} — {paciente['nombre']}"
        if guardar:
            # el usuario elige carpeta y nombre; cancelar no genera nada
            ruta = rutina_print.pedir_guardar_pdf(
                "Rutina", nombre, parent=self.marco.winfo_toplevel()
            )
            if not ruta:
                return
        else:
            ruta = rutina_print.ruta_temporal_pdf(nombre)
        try:
            rutina_print.generar_pdf_rutina(ruta, paciente, plan, modo=modo)
        except Exception as error:
            messagebox.showerror(
                "Imprimir", f"No se pudo generar el reporte:\n{error}"
            )
            return
        try:
            rutina_print.abrir_para_imprimir(ruta)
        except Exception as error:
            messagebox.showerror(
                "Imprimir",
                f"Se generó el PDF en:\n{ruta}\n\n"
                f"No se pudo abrir automáticamente: {error}",
            )
            return
        self._mensaje(
            f"PDF guardado: {ruta}"
            if guardar
            else "Rutina semanal: PDF en Documentos\\Nutrición Deportiva."
        )

    def _sem_eliminar_guardada(self):
        """Elimina de la biblioteca la rutina semanal guardada
        seleccionada en la tabla (las fijas del estudio no se borran),
        con confirmación."""
        sel = self.tree_sem_selector.selection()
        if not sel or sel[0] not in getattr(self, "_sem_selector_map", {}):
            self._mensaje(
                "Elige en la tabla la rutina guardada que quieras eliminar."
            )
            return
        origen, clave = self._sem_selector_map[sel[0]]
        if origen != "guardada":
            self._mensaje(
                "Las rutinas fijas del estudio no se pueden eliminar."
            )
            return
        try:
            guardada = database.get_rutina_guardada(clave)
        except Exception:
            guardada = None
        nombre = (guardada or {}).get("nombre") or "rutina guardada"
        if not messagebox.askyesno(
                "Eliminar rutina guardada",
                f"¿Eliminar de la biblioteca la rutina semanal "
                f"«{nombre}»?",
                parent=self.marco_sem):
            return
        try:
            database.delete_rutina_guardada(clave)
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo eliminar la rutina guardada:\n{error}"
            )
            return
        self._sem_refrescar_selector()
        self._mensaje(f"Rutina semanal guardada eliminada: «{nombre}».")

    # ------------------------------------------------------------------
    # Catálogo de ejercicios
    # ------------------------------------------------------------------
    def _cargar_ejercicios(self, grupo=None):
        """Lee los ejercicios del catálogo: TODOS los grupos si no se
        pide uno concreto (el selector diario ya no filtra por grupo)."""
        if grupo:
            self.grupo = grupo
        try:
            if grupo:
                filas = database.get_rutinas_ejercicios(self.grupo)
                if filas:
                    self.ejercicios = filas
                    return
            else:
                todos = []
                for g in GRUPOS_PREFERIDOS:
                    try:
                        todos.extend(database.get_rutinas_ejercicios(g) or [])
                    except Exception:
                        pass
                if todos:
                    self.ejercicios = todos
                    return
        except Exception:
            pass
        # Respaldo: JSON locales de los grupos pedidos
        self.ejercicios = []
        claves = [grupo] if grupo else list(GRUPOS_PREFERIDOS)
        for g in claves:
            nombre_json = CATALOGOS_JSON.get(g, "")
            ruta_json = os.path.join(base_dir(), nombre_json) if nombre_json else ""
            for codificacion in ("utf-8-sig", "utf-8"):
                try:
                    with open(ruta_json, "r", encoding=codificacion) as f:
                        self.ejercicios.extend(json.load(f))
                    break
                except Exception:
                    continue

    def create(self, parent):
        self.marco = ttk.Frame(parent, style="Gym.TFrame")
        parent.add(self.marco, text="  Rutinas  ")

        fila_titulo = ttk.Frame(self.marco, style="Gym.TFrame")
        fila_titulo.pack(fill="x", pady=(2, 0))

        self.titulo = tk.Label(
            fila_titulo,
            text="RUTINAS",
            font=("Impact", 15),
            fg=NEON,
            bg=GRIS_OSCURO,
        )


        # Calculadora 1RM (por ejercicio, ramas de árbol) a la derecha
        tk.Button(
            fila_titulo,
            text="🏋 1RM",
            command=self._abrir_1rm,
            font=("Impact", 12),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=14,
            pady=4,
            cursor="hand2",
        ).pack(side="right", padx=(0, 8))

        self.titulo.pack(side="left", fill="x", expand=True)

        self.lbl_estado = ttk.Label(
            self.marco,
            text="Rutinas: sin paciente seleccionado",
            style="Estado.TLabel",
        )
        self.lbl_estado.pack(anchor="w", padx=8, pady=(0, 4))

        self.notebook_rut = ttk.Notebook(self.marco)
        self.notebook_rut.pack(fill="both", expand=True, padx=8, pady=(0, 4))

        self._crear_tab_calentamiento()
        self._crear_tab_rutina()
        self._crear_panel_semana()
        self._crear_tab_estiramiento()
        self.notebook_rut.bind("<<NotebookTabChanged>>", self._al_cambiar_subpestana)
        self._sem_tomar_foto()
        self.cargar(getattr(self.app, "id_paciente_antro", None))

    # ------------------------------------------------------------------
    # Cambios sin guardar (pregunta al cerrar la app)
    # ------------------------------------------------------------------
    def cambios_pendientes(self):
        """Lo de esta pestaña que no está guardado: la semana diseñada en
        las tablas que no se aplicó al paciente. El resto de la pestaña
        (rutina diaria, calentamiento, estiramientos) se guarda en cada
        acción y no deja nada pendiente."""
        self._sem_confirmar_editor()
        pendientes = []
        if self._sem_hay_cambios():
            pendientes.append(cambios.Pendiente(
                "Rutinas",
                lambda: self._sem_guardar_cambios(self._sem_paciente()),
                cambios.detalle_con_paciente(
                    self,
                    "semana diseñada en las tablas sin aplicar",
                    self._sem_paciente(),
                ),
                puede=self._sem_puede_guardar,
            ))
        return pendientes

    # --- la semana de las tablas -------------------------------------
    def _sem_estado(self):
        """Lo diseñado en las tablas como texto comparable: el nombre y
        la semana. El día que se está mirando no cuenta: cambiarlo no
        cambia la rutina."""
        return cambios.estado_texto({
            "nombre": self.entrada_sem_nombre.get().strip(),
            "semana": self._sem_detalle_json(self._sem_datos),
        })

    def _sem_tomar_foto(self):
        """Deja la semana de las tablas como «sin cambios»: al cargar una
        rutina en ellas y al guardarla o aplicarla. Apunta además el
        paciente activo: lo que se diseñó con él puesto se le aplica a
        él, aunque después se cambie de paciente sin aplicar."""
        self._sem_foto_estado = self._sem_estado()
        self._sem_dueno = self._paciente_actual()

    def _sem_hay_cambios(self):
        return cambios.hay_cambios(
            self._sem_foto_estado, self._sem_estado()
        )

    def _sem_paciente(self):
        """Paciente al que pertenece la semana de las tablas: con el que
        se cargó por última vez o, si no había ninguno, el activo."""
        if self._sem_dueno is not None:
            return self._sem_dueno
        return self._paciente_actual()

    def _sem_hay_ejercicios(self):
        """True si la semana diseñada en las tablas tiene ejercicios."""
        return any(self._sem_datos[dia]["ejercicios"] for dia in DIAS_SEMANA)

    def _sem_puede_guardar(self):
        if not self._sem_hay_ejercicios():
            return (
                "la semana quedó sin ejercicios (una semana vacía no se "
                "aplica sola: borraría la rutina del paciente)"
            )
        return cambios.motivo_sin_paciente(self, self._sem_paciente())

    def _sem_guardar_cambios(self, paciente_id):
        """Aplica al paciente la semana diseñada en las tablas, sin
        avisos: como APLICAR AL PACIENTE. Devuelve (True, texto) o
        (False, motivo)."""
        if paciente_id is None:
            return False, cambios.SIN_PACIENTE
        if not self._sem_hay_ejercicios():
            return False, self._sem_puede_guardar()
        nombre = (
            self.entrada_sem_nombre.get().strip()
            or getattr(self, "_sem_nombre", "")
            or "Semana del paciente"
        )
        ok, texto = self._sem_escribir_semana(
            paciente_id, self._sem_datos, nombre)
        if ok:
            self._sem_tomar_foto()
        return ok, texto

    def _sem_confirmar_editor(self):
        """Confirma la celda que esté abierta al cerrar la app: su edición
        todavía no había pasado a la semana."""
        confirmar = self._sem_editor_commit
        if confirmar is None:
            return
        try:
            confirmar()
        except Exception:
            pass

    def _crear_tab_calentamiento(self):
        marco = ttk.Frame(self.notebook_rut, style="Gym.TFrame")
        self.notebook_rut.add(marco, text="  Calentamiento  ")

        self.calent_items = self._cargar_catalogo_calentamiento()
        self.calent_catalogo = []      # fichas que muestra la lista (la zona elegida)
        self.calent_actual = None      # ficha del catálogo elegida
        self.calent_seleccion = []     # ejercicios del paciente (su tabla)
        self.calent_rutinas = calentamiento_print.cargar_rutinas()

        contenedor = ttk.Frame(marco, style="Gym.TFrame")
        contenedor.pack(fill="both", expand=True, padx=10, pady=(2, 6))

        # --- Filtros del catálogo ---
        filtros = ttk.Frame(contenedor, style="Gym.TFrame")
        tk.Label(
            filtros, text="Zona:", font=("Segoe UI", 8), fg=GRIS_TEXTO, bg=GRIS_OSCURO
        ).pack(side="left")
        self.calent_zona_var = tk.StringVar(value="Todos")
        self.calent_zona_combo = ttk.Combobox(
            filtros, textvariable=self.calent_zona_var, state="readonly", width=14,
            style="Gym.TCombobox",
        )
        self.calent_zona_combo.pack(side="left", padx=(6, 12))
        self.calent_zona_combo.bind(
            "<<ComboboxSelected>>", self._al_cambiar_zona_calent
        )

        tk.Label(
            filtros, text="Ejercicio:", font=("Segoe UI", 8), fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(side="left")
        self.calent_combo = ttk.Combobox(
            filtros, state="readonly", style="Gym.TCombobox"
        )
        self.calent_combo.pack(side="left", fill="x", expand=True, padx=(6, 0))
        self.calent_combo.bind("<<ComboboxSelected>>", self._al_seleccionar_calent)

        # --- Vista previa del ejercicio del catálogo ---
        superior = ttk.Frame(contenedor, style="Gym.TFrame")

        panel_desc = ttk.LabelFrame(superior, text="Cómo realizarlo", padding=4)
        panel_desc.pack(side="left", fill="both", expand=True, padx=(0, 6))
        self.calent_desc = tk.Text(
            panel_desc, width=40, height=8, wrap="word", bg=GRIS_OSCURO, fg=BLANCO,
            relief="flat", padx=6, pady=4, font=("Segoe UI", 9), highlightthickness=0,
        )
        self.calent_desc.configure(state="disabled")
        barra_desc = ttk.Scrollbar(
            panel_desc, orient="vertical", command=self.calent_desc.yview
        )
        self.calent_desc.configure(yscrollcommand=barra_desc.set)
        self.calent_desc.pack(side="left", fill="both", expand=True)
        barra_desc.pack(side="right", fill="y")

        panel_img = ttk.LabelFrame(superior, text="Ilustración", padding=4,
                                   width=330, height=40)
        panel_img.pack(side="right", fill="both", expand=True)
        # el panel no toma el tamaño de la ilustración: al encajarla en su
        # hueco no cambia el reparto de anchos con «Cómo realizarlo»
        panel_img.pack_propagate(False)
        self.calent_img = tk.Label(
            panel_img, bg=GRIS_OSCURO, fg=GRIS_TEXTO, font=("Segoe UI", 9), text=""
        )
        self.calent_img.pack(expand=True, fill="both")
        self.calent_img.bind("<Configure>", self._al_cambiar_tamano_calent)
        self.calent_previa = None       # ("ejercicio" | "rutina", [imágenes])
        self._calent_repinto = None     # reencuadrado pendiente (after)
        self._calent_pintado_en = None  # tamaño del panel del último encaje
        self._calent_minis = {}         # láminas ya reducidas, por clave

        # --- Selección del paciente ---
        marco_pac = ttk.LabelFrame(
            contenedor, text="Calentamiento del paciente", padding=6
        )
        # Empaquetar acciones a la derecha antes de la tabla para que
        # IMPRIMIR CALENTAMIENTO y GUARDAR PDF no se recorten a 880 px.
        acciones = ttk.Frame(marco_pac, style="Gym.TFrame")
        acciones.pack(side="right", fill="y", padx=(8, 0))

        cols = ("orden", "nombre", "zona", "duracion")
        self.calent_tree = ttk.Treeview(
            marco_pac, columns=cols, show="headings", height=5,
            selectmode="browse", style="Gym.Treeview",
        )
        for col, texto, ancho, alineacion in (
            ("orden", "#", 36, "center"),
            ("nombre", "Ejercicio", 240, "w"),
            ("zona", "Zona", 110, "w"),
            ("duracion", "Duración", 90, "center"),
        ):
            self.calent_tree.heading(col, text=texto, anchor=alineacion)
            self.calent_tree.column(
                col, width=ancho,
                minwidth=120 if col == "nombre" else ancho,
                anchor=alineacion, stretch=(col == "nombre"),
            )
        barra_pac = ttk.Scrollbar(marco_pac, orient="vertical", command=self.calent_tree.yview)
        self.calent_tree.configure(yscrollcommand=barra_pac.set)
        self.calent_tree.pack(side="left", fill="both", expand=True)
        barra_pac.pack(side="left", fill="y")
        tk.Button(
            acciones, text="Quitar seleccionado", command=self._quitar_calent,
            font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO, relief="flat",
            padx=8, pady=2, cursor="hand2",
        ).pack(fill="x", pady=(0, 4))
        tk.Button(
            acciones, text="Vaciar selección", command=self._vaciar_calent,
            font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO, relief="flat",
            padx=8, pady=2, cursor="hand2",
        ).pack(fill="x")
        tk.Button(
            acciones,
            text="IMPRIMIR CALENTAMIENTO",
            command=self._imprimir_calent,
            font=("Impact", 9),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=8,
            pady=3,
            cursor="hand2",
        ).pack(fill="x", pady=(6, 0))
        tk.Button(
            acciones,
            text="GUARDAR PDF",
            command=lambda: self._imprimir_calent(guardar=True),
            font=("Impact", 9),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=8,
            pady=3,
            cursor="hand2",
        ).pack(fill="x", pady=(4, 0))
        self.calent_lbl_total = ttk.Label(
            acciones, text="0 ejercicios", style="Estado.TLabel"
        )
        self.calent_lbl_total.pack(anchor="w", pady=(8, 0))

        # --- Alta ---
        marco_alta = ttk.LabelFrame(
            contenedor, text="Añadir a la selección del paciente", padding=6
        )
        tk.Label(
            marco_alta, text="Duración:", font=("Segoe UI", 8), fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(side="left")
        self.calent_dur_var = tk.StringVar(value=CALENT_DURACIONES[0])
        ttk.Combobox(
            marco_alta, textvariable=self.calent_dur_var, values=CALENT_DURACIONES,
            state="readonly", width=12, style="Gym.TCombobox",
        ).pack(side="left", padx=(6, 12))
        tk.Button(
            marco_alta, text="+ AÑADIR CALENTAMIENTO", command=self._anadir_calent,
            font=("Impact", 10), fg=NEGRO, bg=NEON, activebackground=NARANJA,
            activeforeground=BLANCO, relief="flat", padx=12, pady=3, cursor="hand2",
        ).pack(side="left")

        # --- Rutinas predefinidas (calentamiento_rutinas.json) ---
        self.calent_rutina_combo = ttk.Combobox(
            marco_alta, state="readonly", width=24, style="Gym.TCombobox",
        )
        self.calent_rutina_combo.pack(side="left", fill="x", expand=True, padx=(18, 6))
        self.calent_rutina_combo.bind(
            "<<ComboboxSelected>>", self._al_elegir_rutina_calent
        )
        tk.Button(
            marco_alta, text="CARGAR RUTINA", command=self._cargar_rutina_calent,
            font=("Impact", 9), fg=NEGRO, bg=NEON, activebackground=NARANJA,
            activeforeground=BLANCO, relief="flat", padx=8, pady=3, cursor="hand2",
        ).pack(side="left")

        # Rejilla en vez de pack: la fila de arriba («Cómo realizarlo» e
        # «Ilustración») es la única que crece con la ventana; la tabla del
        # paciente conserva su alto (cinco renglones y sus botones). Si la
        # ventana es más baja que el contenido, lo que se sacrifica es esa
        # fila de arriba, nunca los botones.
        contenedor.columnconfigure(0, weight=1)
        filtros.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        superior.grid(row=1, column=0, sticky="nsew")
        marco_pac.grid(row=2, column=0, sticky="nsew", pady=(6, 0))
        marco_alta.grid(row=3, column=0, sticky="ew", pady=(6, 0))
        contenedor.rowconfigure(1, weight=1)

        # antes de mostrar el primer ejercicio, que devuelve el desplegable
        # de rutinas a su rótulo
        self._cargar_rutinas_calent()
        self._cargar_zonas_calent()

    # ------------------------------------------------------------------
    # Calentamiento: catálogo y selección del paciente
    # ------------------------------------------------------------------
    def _cargar_catalogo_calentamiento(self):
        ruta = os.path.join(base_dir(), "calentamiento_powerlifting.json")
        try:
            with open(ruta, encoding="utf-8") as fh:
                datos = json.load(fh)
        except Exception:
            return []
        return sorted(datos, key=lambda d: (int(d.get("orden", 0)), str(d.get("num", ""))))

    def _cargar_zonas_calent(self):
        """Filtro por zona con las zonas del catálogo, en el orden en que
        aparecen."""
        zonas = []
        for ficha in getattr(self, "calent_items", []):
            etiqueta = _calent_zona_etiqueta(ficha.get("zona"))
            if etiqueta and etiqueta not in zonas:
                zonas.append(etiqueta)
        self.calent_zona_combo["values"] = ["Todos"] + zonas
        self.calent_zona_combo.current(0)
        self._cargar_catalogo_calent()

    def _cargar_rutinas_calent(self):
        """Llena el desplegable de rutinas predefinidas."""
        self.calent_rutina_combo["values"] = [CALENT_SIN_RUTINA] + [
            str(r.get("nombre") or "") for r in getattr(self, "calent_rutinas", [])
        ]
        self.calent_rutina_combo.current(0)

    def _rutina_calent_elegida(self):
        """Rutina del desplegable, o None si está en el rótulo inicial."""
        idx = self.calent_rutina_combo.current()
        rutinas = getattr(self, "calent_rutinas", [])
        if idx <= 0 or idx > len(rutinas):
            return None
        return rutinas[idx - 1]

    def _al_elegir_rutina_calent(self, event=None):
        rutina = self._rutina_calent_elegida()
        if rutina:
            self._mostrar_rutina_calent(rutina)

    def _mostrar_rutina_calent(self, rutina):
        """Describe la rutina en el panel «Cómo realizarlo» y pone en el de
        ilustración sus ejercicios en orden."""
        ejercicios = rutina.get("ejercicios", [])
        total = calentamiento_print.duracion_total([e.get("duracion") for e in ejercicios])
        texto = [f"RUTINA: {rutina.get('nombre', '')}"
                 + (f"  ·  unos {int(round(total / 60))} min" if total is not None else "")]
        if rutina.get("objetivo"):
            texto.append(f"Objetivo: {rutina['objetivo']}")
        texto.append("")
        for posicion, item in enumerate(ejercicios, start=1):
            ficha = self._ficha_calentamiento(item.get("num")) or {}
            texto.append(
                f"{posicion}. {ficha.get('nombre') or item.get('num')}"
                f" — {item.get('duracion') or ficha.get('duracion', '')}"
            )
        if rutina.get("descripcion"):
            texto.extend(["", rutina["descripcion"]])
        if rutina.get("fuente"):
            texto.extend(["", "Fuente: " + str(rutina["fuente"])])
        texto.extend(["", "Pulsa CARGAR RUTINA para añadírsela al paciente."])
        self.calent_desc.configure(state="normal")
        self.calent_desc.delete("1.0", "end")
        self.calent_desc.insert("1.0", "\n".join(texto))
        self.calent_desc.configure(state="disabled")

        miniaturas = [m for m in (self._miniatura_calent(
            (self._ficha_calentamiento(item.get("num")) or {}).get("imagen"))
            for item in rutina.get("ejercicios", [])) if m is not None]
        self.calent_previa = ("rutina", miniaturas)
        self._calent_franja = None
        self._pintar_previa_calent()

    def _miniatura_calent(self, clave):
        """Versión reducida (640 px de ancho) de una lámina, leída una sola
        vez: así reencuadrar al redimensionar la ventana es inmediato.
        None si la lámina no existe."""
        clave = str(clave or "")
        minis = self.__dict__.setdefault("_calent_minis", {})
        if clave not in minis:
            ruta = os.path.join(RUTA_IMAGENES, "calentamiento", f"cal_{clave}.jpeg")
            try:
                with Image.open(ruta) as imagen:
                    # decodifica el JPEG ya reducido (una cuarta parte)
                    imagen.draft("RGB", (640, 534))
                    minis[clave] = imagen.convert("RGB")
            except Exception:
                minis[clave] = None
        return minis[clave]

    def _zona_dibujo_calent(self, clave):
        """[arriba, abajo] —fracciones del alto— que ocupa el dibujo dentro de
        una lámina, según laminas.json (lo escribe el generador de láminas).
        None si esa lámina no está anotada."""
        zonas = self.__dict__.setdefault("_calent_zonas", {})
        if not zonas:
            try:
                with open(os.path.join(RUTA_IMAGENES, "calentamiento", "laminas.json"),
                          encoding="utf-8") as fh:
                    zonas.update(json.load(fh))
            except Exception:
                pass
        valor = zonas.get(str(clave or ""))
        if not (isinstance(valor, list) and len(valor) == 2
                and 0 <= valor[0] < valor[1] <= 1):
            return None
        return float(valor[0]), float(valor[1])

    def _al_cambiar_tamano_calent(self, event=None):
        """El panel cambia de tamaño: se reencuadra la ilustración, esperando
        un instante para no pintar en cada paso del redimensionado."""
        if getattr(self, "_calent_repinto", None) is not None:
            self.calent_img.after_cancel(self._calent_repinto)
        self._calent_repinto = self.calent_img.after(120, self._repintar_previa_calent)

    def _repintar_previa_calent(self):
        self._calent_repinto = None
        if ImageTk is None:
            return
        if (self.calent_img.winfo_width(), self.calent_img.winfo_height()) != \
                getattr(self, "_calent_pintado_en", None):
            self._pintar_previa_calent()

    def _pintar_previa_calent(self):
        """Encaja la vista previa —un ejercicio o la hoja de una rutina— en
        el espacio que tenga el panel «Ilustración», entera y sin recortes."""
        ancho, alto = self.calent_img.winfo_width(), self.calent_img.winfo_height()
        self._calent_pintado_en = (ancho, alto)
        if ancho < 40 or alto < 40:
            ancho, alto = 300, 200      # el panel todavía no está en pantalla
        tipo, imagenes = getattr(self, "calent_previa", None) or ("ejercicio", [])
        if ImageTk is None:
            self.calent_foto = None
            self.calent_img.configure(
                image="", text="Sin vista previa (Pillow no disponible)")
            return
        if not imagenes:
            self.calent_foto = None
            self.calent_img.configure(
                image="", text="Sin ilustración" if tipo == "ejercicio"
                else "Sin ilustraciones")
            return
        if tipo == "ejercicio":
            foto = imagenes[0]
            franja = getattr(self, "_calent_franja", None)
            if alto < 230 and franja:
                # panel bajo (lo habitual): solo la zona del dibujo, para que
                # muñecos y flechas salgan más grandes; título y claves ya
                # están en «Cómo realizarlo»
                ancho_img, alto_img = foto.size
                foto = foto.crop((0, int(franja[0] * alto_img), ancho_img,
                                  int(franja[1] * alto_img)))
            foto = foto.copy()
            foto.thumbnail((ancho, alto), Image.Resampling.LANCZOS)
        else:
            foto = self._hoja_calent(imagenes, ancho, alto)
        if foto is None:        # el panel es tan pequeño que no cabe nada
            self.calent_foto = None
            self.calent_img.configure(image="", text="")
            return
        self.calent_foto = ImageTk.PhotoImage(foto)
        self.calent_img.configure(image=self.calent_foto, text="")

    @staticmethod
    def _hoja_calent(imagenes, ancho, alto):
        """Miniaturas en orden dentro de un hueco de ancho x alto: prueba
        todas las columnas y se queda con la que deja las láminas más
        grandes (miden 1280 x 1067, tres quintos más anchas que altas)."""
        total = len(imagenes)
        separacion = 6
        mejor = None
        for columnas in range(1, total + 1):
            filas = -(-total // columnas)
            celda_ancho = (ancho - separacion * (columnas - 1)) // columnas
            celda_alto = (alto - separacion * (filas - 1)) // filas
            if celda_ancho < 24 or celda_alto < 20:
                continue
            largo = min(celda_ancho, int(celda_alto * 1.2))
            if mejor is None or largo > mejor[0]:
                mejor = (largo, columnas, filas, celda_ancho, celda_alto)
        if mejor is None:
            return None
        _largo, columnas, filas, celda_ancho, celda_alto = mejor
        hoja = Image.new(
            "RGB",
            (columnas * celda_ancho + separacion * (columnas - 1),
             filas * celda_alto + separacion * (filas - 1)),
            (30, 30, 30),   # el gris oscuro del panel: separa unas láminas de otras
        )
        for i, imagen in enumerate(imagenes):
            copia = imagen.copy()
            copia.thumbnail((celda_ancho, celda_alto), Image.Resampling.LANCZOS)
            fila, columna = divmod(i, columnas)
            hoja.paste(
                copia,
                (columna * (celda_ancho + separacion) + (celda_ancho - copia.width) // 2,
                 fila * (celda_alto + separacion) + (celda_alto - copia.height) // 2),
            )
        return hoja

    def _cargar_rutina_calent(self):
        """CARGAR RUTINA: añade al paciente, en su orden y con su duración,
        los ejercicios de la rutina que todavía no tiene. Los que ya estaban
        se conservan (para empezar de cero, Vaciar selección)."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Calentamiento", "Selecciona un paciente antes de cargar una rutina."
            )
            return
        rutina = self._rutina_calent_elegida()
        if not rutina:
            messagebox.showwarning(
                "Calentamiento",
                "Elige una rutina del desplegable."
                if getattr(self, "calent_rutinas", [])
                else "No hay rutinas predefinidas (falta calentamiento_rutinas.json).",
            )
            return
        tenidos = {
            str(registro.get("num")) for registro in getattr(self, "calent_seleccion", [])
        }
        anadidos, error = 0, None
        for item in rutina.get("ejercicios", []):
            num = str(item.get("num"))
            ficha = self._ficha_calentamiento(num)
            if num in tenidos or ficha is None:
                continue
            duracion = item.get("duracion")
            if duracion not in CALENT_DURACIONES:
                duracion = ficha.get("duracion")
            try:
                database.insert_calentamiento_seleccion(
                    {
                        "paciente_id": paciente_id,
                        "num": num,
                        "nombre": ficha.get("nombre"),
                        "zona": ficha.get("zona"),
                        "equipo": ficha.get("equipo"),
                        "imagen": ficha.get("imagen"),
                        "duracion": duracion,
                    }
                )
            except Exception as exc:
                error = exc
                break
            tenidos.add(num)
            anadidos += 1
        self._cargar_calentamiento_paciente()
        if error is not None:
            messagebox.showerror(
                "Calentamiento", f"No se pudo cargar la rutina:\n{error}"
            )
            return
        if anadidos == 0:
            messagebox.showinfo(
                "Calentamiento",
                "El paciente ya tiene todos los ejercicios de esta rutina.",
            )
            return
        repetidos = len(rutina.get("ejercicios", [])) - anadidos
        self._mensaje(
            f"Rutina «{rutina.get('nombre', '')}»: {anadidos} añadidos"
            + (f", {repetidos} ya los tenía" if repetidos else "")
        )

    def _al_cambiar_zona_calent(self, event=None):
        self._cargar_catalogo_calent()

    def _cargar_catalogo_calent(self):
        """Llena la lista de ejercicios con la zona elegida (o todos)."""
        zona = self.calent_zona_var.get()
        self.calent_catalogo = [
            ficha for ficha in getattr(self, "calent_items", [])
            if zona == "Todos" or _calent_zona_etiqueta(ficha.get("zona")) == zona
        ]
        opciones = []
        for ficha in self.calent_catalogo:
            num = str(ficha.get("num") or "")
            prefijo = f"{int(num):02d}. " if num.isdigit() else ""
            opciones.append(prefijo + (ficha.get("nombre") or ""))
        self.calent_combo["values"] = opciones
        if opciones:
            self.calent_combo.current(0)
            self._al_seleccionar_calent()
        else:
            self.calent_combo.set("")
            self.calent_actual = None
            self._mostrar_calent({})

    def _al_seleccionar_calent(self, event=None):
        idx = self.calent_combo.current()
        if idx < 0 or idx >= len(self.calent_catalogo):
            return
        self.calent_actual = self.calent_catalogo[idx]
        self._mostrar_calent(self.calent_actual)

    def _mostrar_calent(self, ficha):
        """Muestra el ejercicio del catálogo elegido y deja seleccionada su
        duración sugerida (se puede cambiar antes de añadirlo)."""
        texto = ""
        if ficha:
            texto = f"{ficha.get('nombre', '')}\n\n{ficha.get('descripcion', '')}"
        self.calent_desc.configure(state="normal")
        self.calent_desc.delete("1.0", "end")
        self.calent_desc.insert("1.0", texto)
        self.calent_desc.configure(state="disabled")
        self._cargar_imagen_calent(ficha)
        sugerida = str(ficha.get("duracion") or "").strip()
        if sugerida in CALENT_DURACIONES:
            self.calent_dur_var.set(sugerida)
        # el desplegable de rutinas vuelve a su rótulo: los paneles ya no
        # muestran una rutina
        if hasattr(self, "calent_rutina_combo"):
            self.calent_rutina_combo.current(0)

    def _cargar_imagen_calent(self, ficha):
        if ImageTk is None:
            self.calent_previa = None
            self.calent_img.configure(image="", text="Sin vista previa (Pillow no disponible)")
            return
        # la ilustración de ahora manda sobre la que se guardó con el catálogo
        # anterior
        ficha = self._ficha_vigente_calent(ficha)
        mini = self._miniatura_calent(ficha.get("imagen"))
        self._calent_franja = (
            self._zona_dibujo_calent(ficha.get("imagen")) if mini is not None else None
        )
        self.calent_previa = ("ejercicio", [mini] if mini is not None else [])
        self._pintar_previa_calent()

    def _anadir_calent(self):
        """+ AÑADIR CALENTAMIENTO: guarda al momento en la selección del
        paciente (igual que los estiramientos) y recarga la tabla."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Calentamiento", "Selecciona un paciente antes de añadir."
            )
            return
        ficha = self.calent_actual
        if not ficha:
            messagebox.showwarning(
                "Calentamiento", "Selecciona un ejercicio del catálogo."
            )
            return
        num = str(ficha.get("num"))
        if any(
            str(registro.get("num")) == num
            for registro in getattr(self, "calent_seleccion", [])
        ):
            messagebox.showwarning(
                "Calentamiento",
                "Ese ejercicio ya está en el calentamiento del paciente.",
            )
            return
        try:
            database.insert_calentamiento_seleccion(
                {
                    "paciente_id": paciente_id,
                    "num": num,
                    "nombre": ficha.get("nombre"),
                    "zona": ficha.get("zona"),
                    "equipo": ficha.get("equipo"),
                    "imagen": ficha.get("imagen"),
                    "duracion": self.calent_dur_var.get(),
                }
            )
        except Exception as error:
            messagebox.showerror(
                "Calentamiento", f"No se pudo añadir el ejercicio:\n{error}"
            )
            return
        self._cargar_calentamiento_paciente()
        self._mensaje(f"Añadido: {ficha.get('nombre')}")

    def _quitar_calent(self):
        seleccion = self.calent_tree.selection()
        if not seleccion:
            messagebox.showwarning(
                "Calentamiento", "Selecciona un ejercicio de la lista."
            )
            return
        try:
            database.delete_calentamiento_seleccion(int(seleccion[0]))
        except Exception as error:
            messagebox.showerror(
                "Calentamiento", f"No se pudo quitar:\n{error}"
            )
            return
        self._cargar_calentamiento_paciente()
        self._mensaje("Ejercicio quitado del calentamiento.")

    def _vaciar_calent(self):
        paciente_id = self._paciente_actual()
        if paciente_id is None or not getattr(self, "calent_seleccion", []):
            return
        if not messagebox.askyesno(
            "Calentamiento",
            "¿Vaciar todo el calentamiento de este paciente?",
        ):
            return
        try:
            database.delete_calentamiento_seleccion_paciente(paciente_id)
        except Exception as error:
            messagebox.showerror("Calentamiento", f"No se pudo vaciar:\n{error}")
            return
        self._cargar_calentamiento_paciente()
        self._mensaje("Calentamiento del paciente vaciado.")

    def _cargar_calentamiento_paciente(self):
        """Trae la selección del paciente activo. Si todavía solo tiene el
        orden o la duración del modelo viejo (catálogo completo con
        ajustes), se convierten aquí, la primera vez que se abre."""
        if not hasattr(self, "calent_tree"):
            return
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            self.calent_seleccion = []
        else:
            try:
                self.calent_seleccion = database.get_calentamiento_seleccion(paciente_id)
                if not self.calent_seleccion:
                    self.calent_seleccion = database.migrar_calentamiento_paciente(
                        paciente_id, getattr(self, "calent_items", [])
                    )
            except Exception:
                self.calent_seleccion = []
        self._render_calentamiento()

    def _ficha_calentamiento(self, num):
        for ficha in getattr(self, "calent_items", []):
            if str(ficha.get("num")) == str(num):
                return ficha
        return None

    def _ficha_vigente_calent(self, registro):
        """Datos con los que se muestra y se imprime un ejercicio del
        paciente. Manda el catálogo de ahora (nombre, zona, equipo e
        ilustración corregidos); lo guardado cuando se añadió solo sirve
        para los ejercicios que ya no están en el catálogo."""
        ficha = self._ficha_calentamiento(registro.get("num"))
        if not ficha:
            return registro
        vigente = dict(registro)
        for campo in ("nombre", "zona", "equipo", "imagen"):
            if ficha.get(campo):
                vigente[campo] = ficha[campo]
        return vigente

    def _render_calentamiento(self):
        for item in self.calent_tree.get_children():
            self.calent_tree.delete(item)
        for posicion, registro in enumerate(
            getattr(self, "calent_seleccion", []), start=1
        ):
            registro = self._ficha_vigente_calent(registro)
            self.calent_tree.insert(
                "",
                "end",
                iid=str(registro.get("id_seleccion")),
                values=(
                    posicion,
                    registro.get("nombre") or "-",
                    _calent_zona_etiqueta(registro.get("zona")) or "-",
                    registro.get("duracion") or "-",
                ),
            )
        total = len(getattr(self, "calent_seleccion", []))
        self.calent_lbl_total.configure(
            text=f"{total} ejercicio" + ("" if total == 1 else "s")
        )

    def _plan_calentamiento(self):
        """Ejercicios del calentamiento del paciente —solo los de su tabla,
        en su orden— con la ficha del catálogo (descripción e ilustración)."""
        plan = []
        for posicion, registro in enumerate(
            getattr(self, "calent_seleccion", []), start=1
        ):
            registro = self._ficha_vigente_calent(registro)
            ficha = self._ficha_calentamiento(registro.get("num")) or {}
            plan.append(
                {
                    "num": str(registro.get("num")),
                    "nombre": registro.get("nombre") or ficha.get("nombre", ""),
                    "zona": registro.get("zona") or ficha.get("zona", ""),
                    "equipo": registro.get("equipo") or ficha.get("equipo", ""),
                    "orden": posicion,
                    "duracion": registro.get("duracion") or ficha.get("duracion", ""),
                    "imagen": registro.get("imagen") or ficha.get("imagen", ""),
                    "descripcion": ficha.get("descripcion", ""),
                }
            )
        return plan

    def _imprimir_calent(self, guardar=False):
        """Genera el PDF del calentamiento —solo los ejercicios de la tabla
        del paciente— y lo abre para impresión. Con guardar=True (botón
        GUARDAR PDF) se escribe donde elija el usuario."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Calentamiento", "Selecciona un paciente antes de imprimir."
            )
            return
        plan = self._plan_calentamiento()
        if not plan:
            messagebox.showwarning(
                "Calentamiento",
                "No hay ejercicios de calentamiento seleccionados para imprimir.",
            )
            return

        paciente = database.obtener_paciente(paciente_id) or {}
        nombre = paciente.get("nombre") or f"paciente_{paciente_id}"
        ruta = destino_reporte(
            calentamiento_print.ruta_temporal_pdf(nombre), guardar,
            parent=self.marco.winfo_toplevel(),
        )
        if not ruta:
            return
        titulo_err = "Guardar PDF" if guardar else "Imprimir"
        # si lo que tiene el paciente es, exactamente, una rutina
        # predefinida, el PDF la presenta con su descripción y su fuente
        rutina = calentamiento_print.rutina_del_plan(
            plan, getattr(self, "calent_rutinas", [])
        )
        try:
            calentamiento_print.generar_pdf_calentamiento(
                ruta, paciente, plan, rutina=rutina
            )
        except Exception as error:
            messagebox.showerror(
                titulo_err, f"No se pudo generar el reporte:\n{error}"
            )
            return

        try:
            calentamiento_print.abrir_para_imprimir(ruta)
        except Exception as error:
            messagebox.showerror(
                titulo_err,
                f"Se generó el PDF en:\n{ruta}\n\n"
                f"No se pudo abrir automáticamente: {error}",
            )
            return

        self._mensaje(
            f"Calentamiento: PDF guardado en {ruta}"
            if guardar
            else "Calentamiento: reporte generado."
        )

    def _crear_tab_rutina(self):
        self.marco_rut = ttk.Frame(self.notebook_rut, style="Gym.TFrame")
        marco = self.marco_rut
        self.notebook_rut.add(marco, text="  Rutina  ")

        # contenedor con scroll vertical: en pantallas donde el contenido
        # no cabe (1366x768 con la vista diaria o las tablas abiertas) la
        # barra llega hasta el fondo en vez de cortar el historial y la
        # barra de días
        lienzo = tk.Canvas(
            marco, bg=GRIS_OSCURO, highlightthickness=0, yscrollincrement=48
        )
        scroll_rut = ttk.Scrollbar(
            marco, orient="vertical", command=lienzo.yview
        )
        lienzo.configure(yscrollcommand=scroll_rut.set)
        lienzo.pack(side="left", fill="both", expand=True)
        scroll_rut.pack(side="right", fill="y")
        interior = ttk.Frame(lienzo, style="Gym.TFrame")
        self.interior_rut = interior
        ventana_rut = lienzo.create_window((0, 0), window=interior, anchor="nw")

        def _ajustar_region(_evento=None):
            lienzo.configure(scrollregion=lienzo.bbox("all"))

        def _ajustar_ancho(evento):
            lienzo.itemconfigure(ventana_rut, width=evento.width)

        def _rueda_lienzo(evento):
            bajo = marco.winfo_toplevel().winfo_containing(
                evento.x_root, evento.y_root
            )
            if bajo is None:
                return
            # solo cuando el puntero está sobre el contenido de Rutina
            dentro = False
            w = bajo
            while w is not None:
                if w is lienzo:
                    dentro = True
                    break
                w = getattr(w, "master", None)
            if not dentro:
                return
            if isinstance(bajo, (ttk.Treeview, tk.Text)):
                return   # los widgets con scroll propio mandan
            paso = -1 * (evento.delta // 120)
            if paso:
                lienzo.yview_scroll(paso, "units")
                return "break"

        interior.bind("<Configure>", _ajustar_region)
        lienzo.bind("<Configure>", _ajustar_ancho)
        marco.bind_all("<MouseWheel>", _rueda_lienzo, add="+")

        # botón que muestra/oculta las tablas de la rutina semanal
        # dentro de esta sub-pestaña (sin cuadros de diálogo)
        fila_sem = ttk.Frame(interior, style="Gym.TFrame")
        fila_sem.pack(side="top", fill="x", padx=10, pady=(4, 0))
        tk.Label(
            fila_sem,
            text="Rutina semanal:",
            font=("Segoe UI", 8),
            fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(side="left")
        self.btn_ver_semana = tk.Button(
            fila_sem,
            text="📅 ABRIR RUTINA SEMANAL",
            command=self._alternar_panel_semana,
            font=("Segoe UI", 8, "bold"),
            fg=NEON,
            bg=GRIS,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=10,
            pady=3,
            cursor="hand2",
        )
        self.btn_ver_semana.pack(side="left", padx=(6, 0))

        self.contenedor_rut = ttk.Frame(interior, style="Gym.TFrame")
        contenedor_principal = self.contenedor_rut
        contenedor_principal.pack(fill="both", expand=True, padx=10, pady=(2, 6))

        superior = ttk.Frame(contenedor_principal, style="Gym.TFrame")

        panel_sel = ttk.LabelFrame(superior, text="Seleccionar ejercicio", padding=6)
        self.panel_sel = panel_sel
        panel_sel.pack(side="left", fill="y", padx=(0, 6))

        self.combo_ej = ttk.Combobox(
            panel_sel, values=[], width=46, state="readonly", style="Gym.TCombobox"
        )
        self.combo_ej.pack(pady=(4, 0))
        self.combo_ej.bind("<<ComboboxSelected>>", self._al_seleccionar_combo)
        # agrega el ejercicio seleccionado a la rutina/sesion elegida en
        # el arbol (o al dia activo), con prescripcion inicial 3x12
        tk.Button(
            panel_sel,
            text="＋ AGREGAR A LA RUTINA",
            command=self._agregar_ejercicio_seleccionado,
            font=("Impact", 10),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=12,
            pady=3,
            cursor="hand2",
        ).pack(fill="x", pady=(4, 0))

        self.lbl_catalogo = tk.Label(
            panel_sel,
            text="",
            font=("Segoe UI", 8),
            fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
            justify="left",
        )
        self.lbl_catalogo.pack(anchor="w", pady=(6, 0))

        marco_desc = ttk.LabelFrame(
            panel_sel, text="Descripción guardada en la base de datos", padding=4
        )
        marco_desc.pack(fill="both", expand=True, pady=(10, 0))

        self.txt_preview_desc = tk.Text(
            marco_desc,
            width=32,
            height=6,
            wrap="word",
            bg=GRIS_OSCURO,
            fg=BLANCO,
            relief="flat",
            padx=6,
            pady=4,
            font=("Segoe UI", 9),
            highlightthickness=0,
        )
        self.txt_preview_desc.configure(state="disabled")
        barra_desc = ttk.Scrollbar(marco_desc, orient="vertical", command=self.txt_preview_desc.yview)
        self.txt_preview_desc.configure(yscrollcommand=barra_desc.set)
        self.txt_preview_desc.pack(side="left", fill="both", expand=True)
        barra_desc.pack(side="right", fill="y")

        panel_der = ttk.LabelFrame(
            superior,
            text="Previsualización (imagen desde la base de datos)",
            padding=6,
        )
        self.panel_der = panel_der
        panel_der.pack(side="right", fill="both", expand=True)

        self.lbl_preview_titulo = tk.Label(
            panel_der,
            text="Selecciona un ejercicio de la lista desplegable",
            font=("Segoe UI", 10, "bold"),
            fg=NEON,
            bg=GRIS_OSCURO,
            anchor="w",
            justify="left",
        )
        self.lbl_preview_titulo.pack(fill="x")

        cont_img = ttk.Frame(panel_der, style="Gym.TFrame")
        cont_img.pack(fill="both", expand=True, pady=(4, 2))
        cont_img.bind("<Configure>", self._al_redimensionar)
        self._contenedor_img = cont_img

        self.lbl_preview_img = tk.Label(
            cont_img,
            bg=GRIS_OSCURO,
            text="",
            fg=GRIS_TEXTO,
            font=("Segoe UI", 9),
        )
        self.lbl_preview_img.pack(expand=True)

        self.lbl_preview_fuente = tk.Label(
            panel_der,
            text="",
            font=("Segoe UI", 7),
            fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
            anchor="w",
        )
        self.lbl_preview_fuente.pack(fill="x")

        # --- Rutina acumulada del paciente ---
        marco_rutina_pac = ttk.LabelFrame(
            contenedor_principal, text="Rutina del paciente", padding=6
        )

        # Empaquetar acciones a la derecha antes de la tabla para que
        # IMPRIMIR RUTINA y GUARDAR PDF sigan visibles a 880 y 960 px.
        acciones = ttk.Frame(marco_rutina_pac, style="Gym.TFrame")
        acciones.pack(side="right", fill="y", padx=(8, 0))

        cols = ("nombre", "equipo", "series", "reps", "desc_rep", "desc_serie", "peso")
        self.tree_rutina = ttk.Treeview(
            marco_rutina_pac,
            columns=cols,
            show="tree headings",
            height=12,
            selectmode="browse",
            style="Gym.Treeview.Compacta",
        )
        # columna #0: jerarquia semana -> dia/sesion -> ejercicios
        self.tree_rutina.heading("#0", text="Semana / Día", anchor="w")
        self.tree_rutina.column(
            "#0", width=200, minwidth=110, anchor="w", stretch=False
        )
        self.tree_rutina.tag_configure("activa", foreground=NEON)
        for col, texto, ancho, alineacion in (
            ("nombre", "Ejercicio", 150, "w"),
            ("equipo", "Equipo", 80, "w"),
            ("series", "Series", 44, "center"),
            ("reps", "Reps", 44, "center"),
            ("desc_rep", "Desc. ej. (s)", 74, "center"),
            ("desc_serie", "Desc. serie (s)", 78, "center"),
            ("peso", "Peso (kg)", 58, "center"),
        ):
            self.tree_rutina.heading(col, text=texto, anchor=alineacion)
            self.tree_rutina.column(
                col, width=ancho, minwidth=min(ancho, 44), anchor=alineacion,
                stretch=(col == "nombre"),
            )
        barra_rutina = ttk.Scrollbar(
            marco_rutina_pac, orient="vertical", command=self.tree_rutina.yview
        )
        self.tree_rutina.configure(yscrollcommand=barra_rutina.set)
        barra_rutina.pack(side="right", fill="y")
        self.tree_rutina.pack(side="left", fill="both", expand=True)
        tk.Button(
            acciones,
            text="Quitar seleccionado",
            command=self._quitar_ejercicio,
            font=("Segoe UI", 8, "bold"),
            fg=BLANCO,
            bg=GRIS,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=8,
            pady=2,
            cursor="hand2",
        ).pack(fill="x", pady=(0, 4))
        tk.Button(
            acciones,
            text="Vaciar rutina",
            command=self._vaciar_rutina,
            font=("Segoe UI", 8, "bold"),
            fg=BLANCO,
            bg=GRIS,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=8,
            pady=2,
            cursor="hand2",
        ).pack(fill="x")
        # cambiar la sesion del dia seleccionado en el arbol: sesiones de
        # la semana, rutinas guardadas con estrella o descanso
        tk.Label(
            acciones,
            text="Sesión del día:",
            font=("Segoe UI", 8),
            fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(anchor="w", pady=(10, 0))
        self.combo_sesion_dia = ttk.Combobox(
            acciones, state="readonly", width=22, style="Gym.TCombobox"
        )
        self.combo_sesion_dia.pack(fill="x")
        self.combo_sesion_dia.bind(
            "<<ComboboxSelected>>", self._al_elegir_sesion_dia
        )
        self._actualizar_sesion_dia()
        self.btn_imprimir_rutina = tk.Button(
            acciones,
            text="IMPRIMIR RUTINA",
            command=self._abrir_menu_imprimir,
            font=("Impact", 9),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=8,
            pady=3,
            cursor="hand2",
        )
        self.btn_imprimir_rutina.pack(fill="x", pady=(6, 0))
        self.btn_guardar_rutina = tk.Button(
            acciones,
            text="GUARDAR PDF",
            command=self._abrir_menu_guardar_rutina,
            font=("Impact", 9),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=8,
            pady=3,
            cursor="hand2",
        )
        self.btn_guardar_rutina.pack(fill="x", pady=(4, 0))
        self.menu_imprimir = tk.Menu(self.tree_rutina, tearoff=0, font=("Segoe UI", 9))
        self.menu_imprimir.add_command(
            label="Tabla semanal", command=lambda: self._imprimir_rutina("tabla")
        )
        self.menu_imprimir.add_command(
            label="Descripciones de ejercicios",
            command=lambda: self._imprimir_rutina("descripcion"),
        )
        self.menu_imprimir.add_separator()
        self.menu_imprimir.add_command(
            label="Tabla + descripciones (todo)",
            command=lambda: self._imprimir_rutina("todo"),
        )
        # guardar sin pasar por Acrobat: elige carpeta y nombre y el PDF
        # se escribe ahí directo (misma elección tabla/descripciones/todo)
        self.menu_imprimir.add_separator()
        self.menu_guardar_rutina = tk.Menu(
            self.menu_imprimir, tearoff=0, font=("Segoe UI", 9)
        )
        self.menu_guardar_rutina.add_command(
            label="Tabla semanal",
            command=lambda: self._imprimir_rutina("tabla", guardar=True),
        )
        self.menu_guardar_rutina.add_command(
            label="Descripciones de ejercicios",
            command=lambda: self._imprimir_rutina("descripcion", guardar=True),
        )
        self.menu_guardar_rutina.add_command(
            label="Tabla + descripciones (todo)",
            command=lambda: self._imprimir_rutina("todo", guardar=True),
        )
        self.menu_imprimir.add_cascade(
            label="💾 Guardar PDF…", menu=self.menu_guardar_rutina
        )
        # clic derecho sobre la rutina: editar / quitar el ejercicio;
        # doble clic edita, igual que en Menús
        self.tree_rutina.bind("<Button-3>", self._menu_rutina_contextual)
        self.tree_rutina.bind("<Double-1>", self._editar_ejercicio_rutina)
        # la tabla manda: clic en una fila muestra ese ejercicio en el
        # selector y en la previsualizacion (que viven al fondo)
        self.tree_rutina.bind("<<TreeviewSelect>>", self._al_seleccionar_fila_rutina)
        self.menu_rutina_ctx = tk.Menu(self.tree_rutina, tearoff=0, font=("Segoe UI", 9))
        self.menu_rutina_ctx.add_command(
            label="✏ Editar ejercicio", command=self._editar_ejercicio_rutina
        )
        self.menu_rutina_ctx.add_separator()
        self.menu_rutina_ctx.add_command(
            label="🗑 Quitar de la rutina", command=self._quitar_ejercicio
        )
        self.menu_rutina_ctx.add_command(label="Cancelar")
        self.lbl_rutina_total = ttk.Label(
            acciones, text="0 ejercicios", style="Estado.TLabel"
        )
        self.lbl_rutina_total.pack(anchor="w", pady=(8, 0))
        # la rutina se guarda sola en la BD con cada cambio; este letrero
        # lo hace visible ("Guardada en la BD ✓ HH:MM" tras cada escritura)
        self.lbl_rutina_guardada = ttk.Label(
            acciones,
            text="",
            style="Estado.TLabel",
            font=("Segoe UI", 8),
            foreground=GRIS_TEXTO,
        )
        self.lbl_rutina_guardada.pack(anchor="w")


        # --- Barra de días de la rutina semanal (patrón de Menús) ---
        barra_dias = ttk.Frame(contenedor_principal, style="Gym.TFrame")
        tk.Label(
            barra_dias, text="Día:", font=("Segoe UI", 8),
            fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        ).pack(side="left", padx=(6, 6))
        for dia in DIAS_SEMANA:
            btn = tk.Button(
                barra_dias, text=dia,
                command=lambda d=dia: self._cambiar_dia(d),
                font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
                activebackground=NARANJA, activeforeground=BLANCO,
                relief="flat", padx=8, pady=3, cursor="hand2",
            )
            btn.pack(side="left", padx=2)
            self.dia_buttons[dia] = btn
        self.btn_descanso = tk.Button(
            barra_dias, text="MARCAR DÍA DE DESCANSO",
            command=self._alternar_descanso,
            font=("Impact", 9), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=10, pady=3, cursor="hand2",
        )
        self.btn_descanso.pack(side="right", padx=(6, 0))

        # --- Historial del paciente: rutinas semanales guardadas con
        # fecha (cada GUARDAR/APLICAR deja una copia; doble clic la
        # recupera como rutina actual del paciente) ---
        marco_historial_pac = ttk.LabelFrame(
            contenedor_principal,
            text="Historial del paciente — doble clic: recuperar esta "
                 "rutina fechada",
            padding=4,
            style="Gym.TLabelframe",
        )
        cols_hist = ("nombre", "fecha", "ejercicios", "dias")
        self.tree_historial_pac = ttk.Treeview(
            marco_historial_pac, columns=cols_hist, show="headings",
            height=3, selectmode="browse", style="Gym.Treeview.Compacta",
        )
        for col, texto, ancho, alineacion in (
            ("nombre", "Rutina guardada", 340, "w"),
            ("fecha", "Guardada", 150, "w"),
            ("ejercicios", "Ejercicios", 90, "center"),
            ("dias", "Días", 60, "center"),
        ):
            self.tree_historial_pac.heading(col, text=texto, anchor=alineacion)
            self.tree_historial_pac.column(
                col, width=ancho, minwidth=ancho, anchor=alineacion,
                stretch=(col == "nombre"),
            )
        self.tree_historial_pac.pack(side="left", fill="both", expand=True)
        barra_hist_pac = ttk.Scrollbar(
            marco_historial_pac, orient="vertical",
            command=self.tree_historial_pac.yview,
        )
        self.tree_historial_pac.configure(yscrollcommand=barra_hist_pac.set)
        barra_hist_pac.pack(side="right", fill="y")
        self.tree_historial_pac.bind(
            "<Double-1>", lambda _e: self._aplicar_historial_pac()
        )
        self.marco_historial_pac = marco_historial_pac

        # orden vertical con prioridad: barra de días (arriba) y el
        # historial del paciente (abajo) se empaquetan primero; la tabla
        # del árbol y el selector con su previsualización comparten el
        # resto en un Panedwindow con separador arrastrable: la tabla se
        # puede abrir más o menos a voluntad y, si la ventana no alcanza,
        # los dos paneles ceden proporcionalmente sin desaparecer
        barra_dias.pack(side="top", fill="x", pady=(6, 0))
        self.marco_historial_pac.pack(side="bottom", fill="x", pady=(6, 0))
        panes = ttk.Panedwindow(contenedor_principal, orient="vertical")
        panes.add(marco_rutina_pac, weight=2)
        panes.add(superior, weight=1)
        panes.pack(fill="both", expand=True)
        # reparto inicial: la tabla del árbol se lleva ~68% del cuadro y
        # se recalcula en cada cambio de tamaño hasta que el usuario
        # arrastra el separador (a partir de ahí se respeta su elección)
        reparto = {"ratio": 0.68, "tocado": False}

        def reparto_inicial(_evento=None):
            alto = panes.winfo_height()
            if alto > 60 and not reparto["tocado"]:
                # la tabla se lleva ~68% dejando al panel de abajo lo
                # justo para el combo y AGREGAR A LA RUTINA (>= 82px)
                panes.sashpos(0, min(int(alto * reparto["ratio"]), alto - 82))

        def separador_tocado(evento):
            if "sash" in str(panes.identify(evento.x, evento.y)):
                reparto["tocado"] = True

        panes.bind("<Configure>", reparto_inicial)
        panes.bind("<ButtonPress-1>", separador_tocado)

        self.marco_rutina_pac = marco_rutina_pac

        self._poblar_combo_ejercicios()

    def _poblar_combo_ejercicios(self):
        opciones = [
            f"{ej.get('num','')}. {ej.get('nombre','')} ({ej.get('equipo') or '-'})"
            for ej in self.ejercicios
        ]
        self.combo_ej.configure(values=opciones)
        self.lbl_catalogo.configure(
            text=f"{len(self.ejercicios)} ejercicios · {database.DB_PATH.name}"
        )
        if self.ejercicios:
            self.combo_ej.current(0)
            self._al_seleccionar_combo()
        else:
            self.ejercicio_seleccionado = None
            self.combo_ej.set("")
            self.lbl_preview_titulo.configure(
                text=f"Sin ejercicios cargados para {self.grupo}"
            )
            self._mostrar_descripcion({})
            self.lbl_preview_img.configure(image="", text="")
            self.lbl_preview_fuente.configure(text="")


    def _subpestana_actual(self):
        try:
            return self.notebook_rut.index("current")
        except Exception:
            return 1

    def _al_cambiar_subpestana(self, event=None):
        """En Estiramientos el título cambia, y al cambiar de sub-pestaña
        se restablece la barra de estado para que no queden mensajes
        viejos pegados."""
        sub = self._subpestana_actual()
        self.lbl_estado.configure(
            text=getattr(self, "_estado_base", "") or "Rutinas")
        if sub == 2:
            self.titulo.configure(text="ESTIRAMIENTOS")
            self._cargar_est_paciente()
        else:
            self.titulo.configure(text="RUTINAS")

    def _al_seleccionar_combo(self, event=None):
        idx = self.combo_ej.current()
        if idx < 0 or idx >= len(self.ejercicios):
            return
        ej = self.ejercicios[idx]
        self.ejercicio_seleccionado = ej
        self._mostrar_ejercicio(ej)

    def _al_seleccionar_fila_rutina(self, _event=None):
        """Clic en una fila de la rutina del paciente: lleva el ejercicio
        al selector y la previsualización muestra su título,
        descripción e imagen; el combo Sesión del día se sincroniza
        con el día de la fila."""
        self._actualizar_sesion_dia()
        seleccion = self.tree_rutina.selection()
        if not seleccion or not seleccion[0].isdigit():
            return
        fila = next(
            (r for r in getattr(self, "rutina", [])
             if str(r["id_rutina"]) == seleccion[0]),
            None,
        )
        if not fila:
            return
        num = str(fila.get("num") or "")
        indice = self._indice_ejercicio_combo(fila, num)
        if indice is not None:
            self.combo_ej.current(indice)
            self._al_seleccionar_combo()
        else:
            # el catalogo cambio y ya no esta: muestra al menos el nombre
            self.lbl_preview_titulo.configure(
                text=f"{fila.get('nombre','')}  |  Equipo: "
                f"{fila.get('equipo') or '-'}"
            )

    def _indice_ejercicio_combo(self, fila, num):
        """Índice del ejercicio de la fila en el combo completo (por
        grupo y número; si el catálogo se renumeró, por nombre)."""
        grupo = (fila.get("grupo") or "").strip()
        for indice, ej in enumerate(self.ejercicios):
            if (
                num
                and str(ej.get("num") or "") == num
                and (not grupo or (ej.get("grupo") or "").strip() == grupo)
            ):
                return indice
        for indice, ej in enumerate(self.ejercicios):
            if fila.get("nombre") and ej.get("nombre") == fila.get("nombre"):
                return indice
        return None

    def _dia_destino_rutina(self):
        """Día de la rutina que recibirá el ejercicio añadido: el nodo
        elegido en el árbol (día/sesión o ejercicio) o, si no hay ninguno,
        el día activo."""
        seleccion = self.tree_rutina.selection()
        if seleccion:
            iid = seleccion[0]
            if iid.startswith("dia:"):
                return iid.split(":", 1)[1]
            if iid.isdigit():
                fila = next(
                    (r for r in getattr(self, "rutina", [])
                     if str(r["id_rutina"]) == iid),
                    None,
                )
                if fila:
                    return fila.get("dia") or DIAS_SEMANA[0]
        return getattr(self, "dia_actual", DIAS_SEMANA[0])

    def _agregar_ejercicio_seleccionado(self):
        """Añade el ejercicio del combo a la rutina seleccionada en el
        árbol (su día/sesión conserva la nota) o al día activo; la
        prescripción arranca 3×12 y se ajusta editando la fila. Si el día
        estaba de descanso, pregunta antes de quitar la marca."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Rutinas", "Selecciona un paciente antes de añadir ejercicios."
            )
            return
        ej = getattr(self, "ejercicio_seleccionado", None)
        if not ej:
            messagebox.showwarning(
                "Rutinas", "Selecciona un ejercicio de la lista."
            )
            return
        dia = self._dia_destino_rutina()
        filas_dia = [
            r for r in getattr(self, "rutina", [])
            if (r.get("dia") or "Lunes") == dia
        ]
        notas = next((r.get("notas") for r in filas_dia if r.get("notas")), "")
        if any(r.get("descanso") for r in filas_dia) and not messagebox.askyesno(
            "Rutinas",
            f"{dia} está marcado como día de descanso.\n"
            "¿Quitar el descanso y añadir el ejercicio?",
        ):
            return
        if any(r.get("descanso") for r in filas_dia):
            try:
                database.quitar_descanso(paciente_id, dia)
            except Exception as error:
                messagebox.showerror(
                    "Rutinas", f"No se pudo quitar el descanso:\n{error}"
                )
                return
        try:
            database.insert_rutina_paciente(
                {
                    "paciente_id": paciente_id,
                    "dia": dia,
                    "grupo": ej.get("grupo") or self.grupo,
                    "num": ej.get("num"),
                    "nombre": ej.get("nombre"),
                    "equipo": ej.get("equipo"),
                    "series": "3",
                    "repeticiones": "12",
                    "notas": notas,
                }
            )
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo añadir el ejercicio:\n{error}"
            )
            return
        self.dia_actual = dia
        self._cargar_rutina()
        self._marcar_rutina_guardada()
        self._mensaje(f"Añadido a {dia}: {ej.get('nombre')}")

    # ------------------------------------------------------------------
    # Sesión del día: cambiar los ejercicios del día seleccionado en el
    # árbol por los de una rutina guardada, de otra sesión de la semana,
    # o marcarlo como descanso.
    # ------------------------------------------------------------------

    def _sesiones_disponibles(self):
        """Sesiones que se pueden asignar a un día: las de la semana del
        paciente y las rutinas guardadas con nombre (prefijo estrella)."""
        sesiones_semana = sorted({
            (r.get("notas") or "").strip()
            for r in getattr(self, "rutina", [])
            if r.get("notas") and not r.get("descanso")
        })
        try:
            guardadas = database.get_rutinas_guardadas(semanal=0)
        except Exception:
            guardadas = []
        return sesiones_semana, ["★ " + g["nombre"] for g in guardadas]

    def _sesion_del_dia(self, dia):
        """Sesión actual del día (su nota) o None si está de descanso;
        cadena vacía si el día está vacío."""
        filas = [
            r for r in getattr(self, "rutina", [])
            if (r.get("dia") or "Lunes") == dia
        ]
        if any(r.get("descanso") for r in filas):
            return None
        return next(
            ((r.get("notas") or "").strip() for r in filas if r.get("notas")),
            "",
        )

    def _actualizar_sesion_dia(self):
        """Llena el combo Sesión del día según la selección del árbol y
        deja marcada la sesión actual del día."""
        if not hasattr(self, "combo_sesion_dia"):
            return
        dia = self._dia_destino_rutina()
        sesiones_semana, rutinas_guardadas = self._sesiones_disponibles()
        self.combo_sesion_dia.configure(
            values=sesiones_semana + rutinas_guardadas + ["Día de descanso"]
        )
        actual = self._sesion_del_dia(dia)
        if actual is None:
            self.combo_sesion_dia.set("Día de descanso")
        elif actual and actual in sesiones_semana + rutinas_guardadas:
            self.combo_sesion_dia.set(actual)
        else:
            self.combo_sesion_dia.set("")

    def _al_elegir_sesion_dia(self, _event=None):
        """Cambio en el combo Sesión del día: reemplaza los ejercicios
        del día seleccionado en el árbol por los de la rutina o sesión
        elegida, o lo marca como descanso; pide confirmación si el día
        tenía ejercicios."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Rutinas", "Selecciona un paciente antes de cambiar sesiones."
            )
            return
        dia = self._dia_destino_rutina()
        eleccion = self.combo_sesion_dia.get()
        if not eleccion:
            return
        filas_dia = [
            r for r in getattr(self, "rutina", [])
            if (r.get("dia") or "Lunes") == dia
        ]
        con_ejercicios = [r for r in filas_dia if not r.get("descanso")]
        actual = self._sesion_del_dia(dia)
        if (actual or "") == eleccion or (
            actual is None and eleccion == "Día de descanso"
        ):
            return
        if eleccion == "Día de descanso":
            if con_ejercicios and not messagebox.askyesno(
                "Rutinas",
                f"{dia} tiene {len(con_ejercicios)} ejercicio(s).\n"
                "¿Borrarlos y marcar el día como descanso?",
            ):
                return
            database.marcar_descanso(paciente_id, dia)
            self.dia_actual = dia
            self._cargar_rutina()
            self._marcar_rutina_guardada()
            self._mensaje(f"{dia}: día de descanso.")
            return
        if eleccion.startswith("★ "):
            guardada = database.get_rutina_guardada(
                next(
                    g["id_rutina_guardada"]
                    for g in database.get_rutinas_guardadas(semanal=0)
                    if "★ " + g["nombre"] == eleccion
                )
            )
            fichas = [
                dict(e) for e in guardada["ejercicios"]
                if not e.get("descanso")
            ]
            notas = guardada["nombre"]
        else:
            fichas = [
                dict(r) for r in getattr(self, "rutina", [])
                if (r.get("notas") or "").strip() == eleccion
                and not r.get("descanso")
            ]
            notas = eleccion
        if not fichas:
            messagebox.showinfo(
                "Rutinas", "La sesión elegida no tiene ejercicios."
            )
            return
        if con_ejercicios and not messagebox.askyesno(
            "Rutinas",
            f"{dia} tiene {len(con_ejercicios)} ejercicio(s) de "
            f"«{actual or 'otra sesión'}».\n"
            f"¿Reemplazarlos por «{notas}»?",
        ):
            return
        try:
            database.delete_rutina_dia(paciente_id, dia)
            for ficha in fichas:
                database.insert_rutina_paciente(
                    {
                        "paciente_id": paciente_id,
                        "dia": dia,
                        "grupo": ficha.get("grupo"),
                        "num": ficha.get("num"),
                        "nombre": ficha.get("nombre"),
                        "equipo": ficha.get("equipo"),
                        "series": ficha.get("series"),
                        "repeticiones": ficha.get("repeticiones"),
                        "descanso_rep": ficha.get("descanso_rep"),
                        "descanso_series": ficha.get("descanso_series"),
                        "peso": ficha.get("peso"),
                        "notas": notas,
                    }
                )
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo cambiar la sesión:\n{error}"
            )
            return
        self.dia_actual = dia
        self._cargar_rutina()
        self._marcar_rutina_guardada()
        self._mensaje(f"{dia}: sesión cambiada a «{notas}».")

    def _mostrar_ejercicio(self, ej):
        self.lbl_preview_titulo.configure(
            text=f"{ej.get('num','')}. {ej.get('nombre','')}  |  Equipo: {ej.get('equipo') or '-'}"
        )
        self._mostrar_descripcion(ej)
        self._cargar_imagen(ej)

    def _mostrar_descripcion(self, ej):
        texto = (ej.get("descripcion") or "").strip()
        if not texto:
            texto = "Este ejercicio no tiene descripción guardada en la base de datos."
        self.txt_preview_desc.configure(state="normal")
        self.txt_preview_desc.delete("1.0", "end")
        self.txt_preview_desc.insert("1.0", texto)
        self.txt_preview_desc.configure(state="disabled")

    def _cargar_imagen(self, ej):
        """Usa el blob guardado en la BD y, si faltara, el archivo del disco."""
        self._img_origen = None
        self.imagen_actual = None
        self._img_fuente = ""
        self.lbl_preview_img.configure(image="", text="")
        self.lbl_preview_fuente.configure(text="")

        if Image is None:
            self.lbl_preview_img.configure(
                text="Pillow no está instalado: no se pueden mostrar las imágenes JPEG."
            )
            return

        blob = ej.get("imagen_blob")
        if blob:
            try:
                with Image.open(io.BytesIO(blob)) as imagen:
                    self._img_origen = imagen.convert("RGB")
                self._img_fuente = f"BD · imagen_blob ({len(blob) / 1024:.0f} KB)"
            except Exception:
                self._img_origen = None

        if self._img_origen is None:
            nombre = ej.get("imagen_nombre") or ej.get("imagen") or ""
            ruta = os.path.join(
                RUTA_IMAGENES, ej.get("grupo") or self.grupo, nombre
            ) if nombre else ""
            if ruta and os.path.exists(ruta):
                try:
                    with Image.open(ruta) as imagen:
                        self._img_origen = imagen.convert("RGB")
                    self._img_fuente = f"archivo · {nombre}"
                except Exception:
                    self._img_origen = None

        if self._img_origen is None:
            self.lbl_preview_img.configure(text="Sin imagen asociada a este ejercicio")
            return

        ancho, alto = self._img_origen.size
        self.lbl_preview_fuente.configure(
            text=f"Imagen desde {self._img_fuente} · original {ancho}x{alto} px"
        )
        self._render_imagen()

    def _al_redimensionar(self, event):
        if event.width < 40 or event.height < 40:
            return
        self._tam_panel = (event.width, event.height)
        self.lbl_preview_titulo.configure(wraplength=max(event.width - 20, 200))
        if self._img_after is not None:
            try:
                self.lbl_preview_img.after_cancel(self._img_after)
            except Exception:
                pass
        self._img_after = self.lbl_preview_img.after(140, self._render_imagen)

    def _render_imagen(self):
        self._img_after = None
        if self._img_origen is None:
            return
        if not self.lbl_preview_img.winfo_exists():
            return
        if ImageTk is None:
            self.lbl_preview_img.configure(
                image="", text="Pillow no está instalado: no se pueden mostrar las imágenes JPEG."
            )
            return
        ancho, alto = self._tam_panel
        ancho = max(int(ancho) - 12, 120)
        alto = max(int(alto) - 12, 120)
        copia = self._img_origen.copy()
        copia.thumbnail((ancho, alto), Image.LANCZOS)
        self.imagen_actual = ImageTk.PhotoImage(copia)
        self.lbl_preview_img.configure(image=self.imagen_actual, text="")

    def _crear_tab_estiramiento(self):
        marco = ttk.Frame(self.notebook_rut, style="Gym.TFrame")
        self.notebook_rut.add(marco, text="  Estiramiento  ")

        contenedor = ttk.Frame(marco, style="Gym.TFrame")
        contenedor.pack(fill="both", expand=True, padx=10, pady=(2, 6))

        # --- Filtros ---
        filtros = ttk.Frame(contenedor, style="Gym.TFrame")
        tk.Label(
            filtros, text="Grupo:", font=("Segoe UI", 8), fg=GRIS_TEXTO, bg=GRIS_OSCURO
        ).pack(side="left")
        self.est_grupo_var = tk.StringVar(value="Todos")
        self.est_grupo_combo = ttk.Combobox(
            filtros, textvariable=self.est_grupo_var, state="readonly", width=14,
            style="Gym.TCombobox",
        )
        self.est_grupo_combo.pack(side="left", padx=(6, 12))
        self.est_grupo_combo.bind("<<ComboboxSelected>>", self._al_cambiar_grupo_est)

        tk.Label(
            filtros, text="Estiramiento:", font=("Segoe UI", 8), fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(side="left")
        self.est_combo = ttk.Combobox(filtros, state="readonly", style="Gym.TCombobox")
        self.est_combo.pack(side="left", fill="x", expand=True, padx=(6, 0))
        self.est_combo.bind("<<ComboboxSelected>>", self._al_seleccionar_est)

        # --- Vista previa ---
        superior = ttk.Frame(contenedor, style="Gym.TFrame")

        panel_desc = ttk.LabelFrame(superior, text="Cómo realizarlo", padding=4)
        panel_desc.pack(side="left", fill="both", expand=True, padx=(0, 6))
        self.est_txt = tk.Text(
            panel_desc, width=40, height=8, wrap="word", bg=GRIS_OSCURO, fg=BLANCO,
            relief="flat", padx=6, pady=4, font=("Segoe UI", 9), highlightthickness=0,
        )
        self.est_txt.configure(state="disabled")
        barra_desc = ttk.Scrollbar(panel_desc, orient="vertical", command=self.est_txt.yview)
        self.est_txt.configure(yscrollcommand=barra_desc.set)
        self.est_txt.pack(side="left", fill="both", expand=True)
        barra_desc.pack(side="right", fill="y")

        panel_img = ttk.LabelFrame(superior, text="Ilustración", padding=4)
        panel_img.pack(side="right", fill="both", expand=True)
        self.est_lbl_img = tk.Label(
            panel_img, bg=GRIS_OSCURO, fg=GRIS_TEXTO, font=("Segoe UI", 9), text=""
        )
        self.est_lbl_img.pack(expand=True, fill="both")
        self.est_lbl_fuente = ttk.Label(panel_img, text="", style="Estado.TLabel")
        self.est_lbl_fuente.pack(anchor="w")

        # --- Selección del paciente ---
        marco_pac = ttk.LabelFrame(
            contenedor, text="Estiramientos del paciente", padding=6
        )
        # Empaquetar acciones a la derecha antes de la tabla para que
        # IMPRIMIR ESTIRAMIENTOS y GUARDAR PDF no se recorten a 880 px.
        acciones = ttk.Frame(marco_pac, style="Gym.TFrame")
        acciones.pack(side="right", fill="y", padx=(8, 0))

        cols = ("nombre", "grupo", "momento", "duracion")
        self.est_tree = ttk.Treeview(
            marco_pac, columns=cols, show="headings", height=3,
            selectmode="browse", style="Gym.Treeview",
        )
        for col, texto, ancho, alineacion in (
            ("nombre", "Estiramiento", 240, "w"),
            ("grupo", "Grupo", 100, "w"),
            ("momento", "Momento", 170, "w"),
            ("duracion", "Duración", 80, "center"),
        ):
            self.est_tree.heading(col, text=texto, anchor=alineacion)
            self.est_tree.column(
                col, width=ancho,
                minwidth=120 if col == "nombre" else ancho,
                anchor=alineacion, stretch=(col == "nombre"),
            )
        barra_pac = ttk.Scrollbar(marco_pac, orient="vertical", command=self.est_tree.yview)
        self.est_tree.configure(yscrollcommand=barra_pac.set)
        self.est_tree.pack(side="left", fill="both", expand=True)
        barra_pac.pack(side="left", fill="y")
        tk.Button(
            acciones, text="Quitar seleccionado", command=self._quitar_est,
            font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO, relief="flat",
            padx=8, pady=2, cursor="hand2",
        ).pack(fill="x", pady=(0, 4))
        tk.Button(
            acciones, text="Vaciar selección", command=self._vaciar_est,
            font=("Segoe UI", 8, "bold"), fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO, relief="flat",
            padx=8, pady=2, cursor="hand2",
        ).pack(fill="x")
        tk.Button(
            acciones,
            text="IMPRIMIR ESTIRAMIENTOS",
            command=self._imprimir_est,
            font=("Impact", 9),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=8,
            pady=3,
            cursor="hand2",
        ).pack(fill="x", pady=(6, 0))
        tk.Button(
            acciones,
            text="GUARDAR PDF",
            command=lambda: self._imprimir_est(guardar=True),
            font=("Impact", 9),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=8,
            pady=3,
            cursor="hand2",
        ).pack(fill="x", pady=(4, 0))
        self.est_lbl_total = ttk.Label(acciones, text="0 estiramientos", style="Estado.TLabel")
        self.est_lbl_total.pack(anchor="w", pady=(8, 0))

        # --- Alta ---
        marco_alta = ttk.LabelFrame(
            contenedor, text="Añadir a la selección del paciente", padding=6
        )
        tk.Label(
            marco_alta, text="Momento:", font=("Segoe UI", 8), fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(side="left")
        self.est_momento_var = tk.StringVar(value=MOMENTOS[0])
        ttk.Combobox(
            marco_alta, textvariable=self.est_momento_var, values=MOMENTOS,
            state="readonly", width=26, style="Gym.TCombobox",
        ).pack(side="left", padx=(6, 12))
        tk.Label(
            marco_alta, text="Duración:", font=("Segoe UI", 8), fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(side="left")
        self.est_duracion_var = tk.StringVar(value=DURACIONES[3])
        ttk.Combobox(
            marco_alta, textvariable=self.est_duracion_var, values=DURACIONES,
            state="readonly", width=12, style="Gym.TCombobox",
        ).pack(side="left", padx=(6, 12))
        tk.Button(
            marco_alta, text="+ AÑADIR ESTIRAMIENTO", command=self._anadir_est,
            font=("Impact", 10), fg=NEGRO, bg=NEON, activebackground=NARANJA,
            activeforeground=BLANCO, relief="flat", padx=12, pady=3, cursor="hand2",
        ).pack(side="left")

        filtros.pack(fill="x", pady=(0, 6))
        marco_pac.pack(side="bottom", fill="both", pady=(6, 0))
        marco_alta.pack(side="bottom", fill="x", pady=(6, 0))
        superior.pack(fill="both", expand=True)

        self._cargar_grupos_est()

    # ------------------------------------------------------------------
    # Estiramientos: catálogo y selección del paciente
    # ------------------------------------------------------------------
    def _cargar_grupos_est(self):
        try:
            grupos = database.get_estiramientos_grupos()
        except Exception:
            grupos = []
        self.est_grupo_combo["values"] = ["Todos"] + grupos
        self.est_grupo_combo.current(0)
        self._cargar_catalogo_est()

    def _al_cambiar_grupo_est(self, event=None):
        self._cargar_catalogo_est()

    def _cargar_catalogo_est(self):
        grupo = self.est_grupo_var.get()
        try:
            self.est_catalogo = database.get_estiramientos(
                None if grupo.lower().startswith("todos") else grupo
            )
        except Exception:
            self.est_catalogo = []
        opciones = []
        for est in self.est_catalogo:
            numero = est.get("numero")
            prefijo = f"{int(numero):02d}. " if isinstance(numero, int) else ""
            opciones.append(prefijo + (est.get("nombre") or ""))
        self.est_combo["values"] = opciones
        if opciones:
            self.est_combo.current(0)
            self._al_seleccionar_est()
        else:
            self.est_combo.set("")
            self.est_actual = None
            self._mostrar_est({})

    def _al_seleccionar_est(self, event=None):
        idx = self.est_combo.current()
        if idx < 0 or idx >= len(self.est_catalogo):
            return
        self.est_actual = self.est_catalogo[idx]
        self._mostrar_est(self.est_actual)

    def _mostrar_est(self, est):
        partes = []
        for titulo, clave in (
            ("CÓMO REALIZARLO", "descripcion"),
            ("MÚSCULOS ESTIRADOS", "musculos"),
            ("VARIANTES", "variantes"),
            ("OBSERVACIONES", "observaciones"),
            ("ATENCIÓN", "atencion"),
        ):
            valor = (est.get(clave) or "").strip()
            if valor:
                partes.append(f"{titulo}\n{valor}")
        texto = "\n\n".join(partes) or "Selecciona un estiramiento del catálogo."
        self.est_txt.configure(state="normal")
        self.est_txt.delete("1.0", "end")
        self.est_txt.insert("1.0", texto)
        self.est_txt.configure(state="disabled")
        self._cargar_imagen_est(est)

    def _cargar_imagen_est(self, est):
        self.est_lbl_img.configure(image="", text="")
        self.est_lbl_fuente.configure(text="")
        self._est_foto = None
        if Image is None:
            self.est_lbl_img.configure(text="Pillow no está instalado")
            return

        origen = None
        fuente = ""
        blob = est.get("imagen_blob")
        if blob:
            try:
                with Image.open(io.BytesIO(blob)) as imagen:
                    origen = imagen.convert("RGB")
                fuente = f"BD · imagen_blob ({len(blob) / 1024:.0f} KB)"
            except Exception:
                origen = None
        if origen is None:
            nombre = est.get("imagen") or ""
            if nombre:
                for ext in (".png", ".jpg", ".jpeg"):
                    ruta = os.path.join(
                        base_dir(),
                        "estiramientos_img", nombre + ext,
                    )
                    if os.path.exists(ruta):
                        try:
                            with Image.open(ruta) as imagen:
                                origen = imagen.convert("RGB")
                            fuente = f"archivo · {nombre}{ext}"
                        except Exception:
                            origen = None
                        break
        if origen is None:
            self.est_lbl_img.configure(text="Sin ilustración guardada")
            return

        copia = origen.copy()
        copia.thumbnail((460, 320), Image.LANCZOS)
        self._est_foto = ImageTk.PhotoImage(copia)
        self.est_lbl_img.configure(image=self._est_foto, text="")
        ancho, alto = origen.size
        self.est_lbl_fuente.configure(
            text=f"Imagen desde {fuente} · original {ancho}x{alto} px"
        )

    def _anadir_est(self):
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Estiramientos", "Selecciona un paciente antes de añadir."
            )
            return
        est = self.est_actual
        if not est:
            messagebox.showwarning(
                "Estiramientos", "Selecciona un estiramiento del catálogo."
            )
            return
        try:
            database.insert_estiramiento_paciente(
                {
                    "paciente_id": paciente_id,
                    "id_estiramiento": est.get("id_estiramiento"),
                    "grupo": est.get("grupo"),
                    "nombre": est.get("nombre"),
                    "momento": self.est_momento_var.get(),
                    "duracion": self.est_duracion_var.get(),
                    "notas": "",
                }
            )
        except Exception as error:
            messagebox.showerror(
                "Estiramientos", f"No se pudo añadir el estiramiento:\n{error}"
            )
            return
        self._cargar_est_paciente()
        self._mensaje(f"Añadido: {est.get('nombre')}")

    def _quitar_est(self):
        seleccion = self.est_tree.selection()
        if not seleccion:
            messagebox.showwarning(
                "Estiramientos", "Selecciona un estiramiento de la lista."
            )
            return
        try:
            database.delete_estiramiento_paciente(int(seleccion[0]))
        except Exception as error:
            messagebox.showerror(
                "Estiramientos", f"No se pudo quitar:\n{error}"
            )
            return
        self._cargar_est_paciente()
        self._mensaje("Estiramiento quitado de la selección.")

    def _vaciar_est(self):
        paciente_id = self._paciente_actual()
        if paciente_id is None or not getattr(self, "est_seleccion", []):
            return
        if not messagebox.askyesno(
            "Estiramientos", "¿Vaciar todos los estiramientos de este paciente?"
        ):
            return
        try:
            database.delete_estiramientos_paciente(paciente_id)
        except Exception as error:
            messagebox.showerror("Estiramientos", f"No se pudo vaciar:\n{error}")
            return
        self._cargar_est_paciente()
        self._mensaje("Selección de estiramientos vaciada.")

    def _cargar_est_paciente(self):
        if not hasattr(self, "est_tree"):
            return
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            self.est_seleccion = []
        else:
            try:
                self.est_seleccion = database.get_estiramientos_paciente(paciente_id)
            except Exception:
                self.est_seleccion = []
        self._render_est_paciente()

    def _render_est_paciente(self):
        for item in self.est_tree.get_children():
            self.est_tree.delete(item)
        for registro in getattr(self, "est_seleccion", []):
            self.est_tree.insert(
                "",
                "end",
                iid=str(registro.get("id_seleccion")),
                values=(
                    registro.get("nombre") or "-",
                    registro.get("grupo") or "-",
                    registro.get("momento") or "-",
                    registro.get("duracion") or "-",
                ),
            )
        total = len(getattr(self, "est_seleccion", []))
        self.est_lbl_total.configure(
            text=f"{total} estiramiento" + ("" if total == 1 else "s")
        )

    def _imprimir_est(self, guardar=False):
        """Genera el PDF de los estiramientos seleccionados (resumen +
        detalle con ilustración y descripción) y lo abre para impresión.
        Con guardar=True (botón GUARDAR PDF) se escribe donde elija el
        usuario."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Estiramientos", "Selecciona un paciente antes de imprimir."
            )
            return
        seleccion = getattr(self, "est_seleccion", None)
        if not seleccion:
            messagebox.showwarning(
                "Estiramientos",
                "No hay estiramientos seleccionados para imprimir.",
            )
            return

        # la selección ya trae el catálogo unido (descripcion, imagen,
        # imagen_blob); se indexa por id para el detalle del reporte
        catalogo = {}
        for reg in seleccion:
            catalogo[reg.get("id_estiramiento")] = reg

        paciente = database.obtener_paciente(paciente_id) or {}
        nombre = paciente.get("nombre") or f"paciente_{paciente_id}"
        ruta = destino_reporte(
            estiramientos_print.ruta_temporal_pdf(nombre), guardar,
            parent=self.marco.winfo_toplevel(),
        )
        if not ruta:
            return
        titulo_err = "Guardar PDF" if guardar else "Imprimir"
        try:
            estiramientos_print.generar_pdf_estiramientos(
                ruta, paciente, seleccion, estiramientos_por_id=catalogo
            )
        except Exception as error:
            messagebox.showerror(
                titulo_err, f"No se pudo generar el reporte:\n{error}"
            )
            return

        try:
            estiramientos_print.abrir_para_imprimir(ruta)
        except Exception as error:
            messagebox.showerror(
                titulo_err,
                f"Se generó el PDF en:\n{ruta}\n\n"
                f"No se pudo abrir automáticamente: {error}",
            )
            return

        self._mensaje(
            f"Estiramientos: PDF guardado en {ruta}"
            if guardar
            else "Estiramientos: reporte generado."
        )

    # ------------------------------------------------------------------
    # Rutina del paciente (alta, listado y borrado)
    # ------------------------------------------------------------------
    def _mensaje(self, texto):
        """Muestra una confirmación breve en la barra de estado."""
        base = getattr(self, "_estado_base", "") or "Rutinas"
        self.lbl_estado.configure(text=f"{base}  ·  {texto}")

    def _paciente_actual(self):
        if self.paciente_id is not None:
            return self.paciente_id
        return getattr(self.app, "id_paciente_antro", None)

    def _quitar_ejercicio(self):
        seleccion = self.tree_rutina.selection()
        if not seleccion:
            messagebox.showwarning(
                "Rutinas", "Selecciona un ejercicio de la rutina del paciente."
            )
            return
        iid = seleccion[0]
        if iid.startswith("dia:"):
            # el nodo de un día de descanso también se quita aquí
            dia = iid.split(":", 1)[1]
            paciente_id = self._paciente_actual()
            filas = [
                r for r in getattr(self, "rutina", [])
                if (r.get("dia") or "Lunes") == dia
            ]
            if not any(r.get("descanso") for r in filas):
                messagebox.showinfo(
                    "Rutinas",
                    f"«{dia}» no está de descanso: selecciona un ejercicio "
                    "concreto para quitarlo.",
                )
                return
            try:
                database.quitar_descanso(paciente_id, dia)
            except Exception as error:
                messagebox.showerror(
                    "Rutinas", f"No se pudo quitar el descanso:\n{error}"
                )
                return
            self.dia_actual = dia
            self._cargar_rutina()
            self._marcar_rutina_guardada()
            self._mensaje(f"{dia}: día de descanso quitado.")
            return
        if not iid.isdigit():
            # nodo raíz de la semana: no se quita
            return
        try:
            database.delete_rutina_paciente(int(iid))
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo quitar el ejercicio:\n{error}"
            )
            return
        self._cargar_rutina()
        self._marcar_rutina_guardada()
        self._mensaje("Ejercicio quitado de la rutina.")

    def _menu_rutina_contextual(self, event):
        """Clic derecho sobre la rutina (misma lógica que Menús):
        selecciona la fila y ofrece editarla o quitarla; solo los
        ejercicios tienen menú (días y raíz de la semana no se editan).
        El editar también queda al alcance del doble clic."""
        fila = self.tree_rutina.identify_row(event.y)
        if not fila or not fila.isdigit():
            return "break"
        self.tree_rutina.selection_set(fila)
        self.tree_rutina.focus(fila)
        try:
            self.menu_rutina_ctx.tk_popup(event.x_root, event.y_root)
        finally:
            self.menu_rutina_ctx.grab_release()
        return "break"

    def _refrescar_historial_pac(self):
        """Tabla del historial en la sub-pestaña Rutina: las rutinas
        semanales guardadas del paciente con su fecha, la más reciente
        primero; doble clic restaura esa copia como su rutina actual."""
        if not hasattr(self, "tree_historial_pac"):
            return
        for iid in self.tree_historial_pac.get_children():
            self.tree_historial_pac.delete(iid)
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            self.tree_historial_pac.insert(
                "", "end", iid="sin",
                values=("Sin paciente seleccionado", "—", "—", "—"),
            )
            return
        try:
            entradas = database.get_rutinas_historial(paciente_id)
        except Exception:
            entradas = []
        if not entradas:
            self.tree_historial_pac.insert(
                "", "end", iid="sin",
                values=(
                    "Aún no hay rutinas guardadas para este paciente",
                    "—", "—", "—",
                ),
            )
            return
        for e in entradas:
            self.tree_historial_pac.insert(
                "", "end", iid=str(e["id_historial"]),
                values=(
                    e["nombre_semana"], e["fecha"],
                    e["ejercicios"], e["dias"],
                ),
            )

    def _aplicar_historial_pac(self):
        """Doble clic en el historial de la sub-pestaña Rutina: restaura
        esa copia fechada como la rutina actual del paciente (pide
        confirmación porque reemplaza su semana; la copia queda en el
        historial y puede recuperarse otra vez)."""
        sel = self.tree_historial_pac.selection()
        if not sel or not sel[0].isdigit():
            self._mensaje(
                "Elige una rutina guardada del paciente en el historial."
            )
            return
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Rutinas",
                "Selecciona un paciente antes de recuperar una rutina.",
            )
            return
        try:
            entrada = database.get_rutina_historial(int(sel[0]))
        except Exception:
            entrada = None
        if not entrada:
            self._mensaje("No se pudo leer la rutina guardada del paciente.")
            return
        dias = entrada.get("dias") or []
        total = sum(len(d.get("ejercicios") or []) for d in dias)
        paciente = database.obtener_paciente(paciente_id) or {}
        nombre_paciente = paciente.get("nombre") or f"paciente {paciente_id}"
        if not messagebox.askyesno(
            "Rutinas",
            f"¿Recuperar «{entrada.get('nombre_semana')}» "
            f"({total} ejercicios, guardada el "
            f"{entrada.get('fecha') or '—'}) como la rutina actual de "
            f"{nombre_paciente}? Reemplaza su rutina actual.",
        ):
            return
        try:
            database.delete_rutinas_paciente(paciente_id)
            for d in dias:
                dia = d.get("dia") or "Lunes"
                sesion = (d.get("sesion") or "").strip()
                ejercicios = d.get("ejercicios") or []
                if not sesion or not ejercicios:
                    database.marcar_descanso(paciente_id, dia)
                    continue
                for ej in ejercicios:
                    database.insert_rutina_paciente(
                        {
                            "paciente_id": paciente_id,
                            "dia": dia,
                            "grupo": ej.get("grupo"),
                            "num": ej.get("num"),
                            "nombre": ej.get("nombre"),
                            "equipo": ej.get("equipo"),
                            "series": ej.get("series") or "",
                            "repeticiones": ej.get("repeticiones") or "",
                            "descanso_rep": ej.get("descanso_rep") or "",
                            "descanso_series": ej.get("descanso_series") or "",
                            "peso": ej.get("peso") or "",
                            "notas": sesion,
                        }
                    )
            database.marcar_semana_aplicada(
                paciente_id, entrada.get("nombre_semana") or ""
            )
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo recuperar la rutina:\n{error}"
            )
            return
        # deja activo el primer día entrenable de la copia recuperada
        self.dia_actual = next(
            (
                d.get("dia") or "Lunes"
                for d in dias
                if d.get("sesion") and d.get("ejercicios")
            ),
            DIAS_SEMANA[0],
        )
        self._cargar_rutina()
        self._marcar_rutina_guardada()
        self._mensaje(
            f"Rutina recuperada del historial: "
            f"«{entrada.get('nombre_semana')}» "
            f"({entrada.get('fecha') or '—'})."
        )

    def _renombrar_semana_paciente(self):
        """Doble clic sobre el nombre de la semana (nodo raíz del árbol
        de la rutina del paciente): pide el nombre nuevo y lo guarda como
        nombre_semana del paciente activo; la biblioteca y las plantillas
        no se tocan."""
        if not getattr(self, "rutina", []):
            messagebox.showinfo(
                "Rutinas",
                "La rutina está vacía: añade ejercicios antes de "
                "renombrar la semana.",
            )
            return
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Rutinas",
                "Selecciona un paciente antes de renombrar la semana.",
            )
            return
        actual = next(
            (
                r.get("nombre_semana")
                for r in self.rutina
                if r.get("nombre_semana")
            ),
            "Semana del paciente",
        )
        nuevo = simpledialog.askstring(
            "Rutinas",
            "Nombre de la semana:",
            initialvalue=actual,
            parent=self.marco.winfo_toplevel(),
        )
        nuevo = (nuevo or "").strip()
        if not nuevo or nuevo == actual:
            return
        try:
            database.marcar_semana_aplicada(paciente_id, nuevo)
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo renombrar la semana:\n{error}"
            )
            return
        # recarga las filas desde la BD: la raíz del árbol y el marco
        # muestran el nombre nuevo
        self._cargar_rutina()
        self._marcar_rutina_guardada()
        self._mensaje(f"Semana renombrada: «{nuevo}».")

    def _editar_ejercicio_rutina(self, _event=None):
        """Cuadro para editar la prescripción de un ejercicio de la rutina
        (doble clic o clic derecho > Editar, como el edit de equivalentes
        en Menús). Al guardar, el cambio queda solo en la rutina del
        paciente activo: la plantilla semanal y las rutinas de los demás
        pacientes no se tocan. Doble clic sobre la raíz de la semana
        renombra la semana del paciente."""
        seleccion = self.tree_rutina.selection()
        if seleccion and seleccion[0] == "semana":
            self._renombrar_semana_paciente()
            return
        if not seleccion or not seleccion[0].isdigit():
            return
        paciente_id = self._paciente_actual()
        id_rutina = int(seleccion[0])
        registro = next(
            (
                r for r in getattr(self, "rutina", [])
                if r.get("id_rutina") == id_rutina
            ),
            None,
        )
        if registro is None or paciente_id is None:
            return

        dialogo = tk.Toplevel(self.marco)
        dialogo.title("Editar ejercicio")
        dialogo.configure(bg=GRIS_OSCURO)
        dialogo.transient(self.marco)
        dialogo.grab_set()

        tk.Label(
            dialogo,
            text=(registro.get("nombre") or "").upper(),
            font=("Impact", 12),
            fg=NEON,
            bg=GRIS_OSCURO,
        ).pack(anchor="w", padx=12, pady=(10, 0))
        tk.Label(
            dialogo,
            text=f"{getattr(self, 'dia_actual', '')} · {registro.get('equipo') or '-'}",
            font=("Segoe UI", 8),
            fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(anchor="w", padx=12, pady=(0, 8))

        campos = (
            ("Series", "series"),
            ("Repeticiones", "repeticiones"),
            ("Descanso entre ejercicios (seg)", "descanso_rep"),
            ("Descanso entre series (seg)", "descanso_series"),
            ("Peso (kg)", "peso"),
        )
        entradas = {}
        for texto, clave in campos:
            f = tk.Frame(dialogo, bg=GRIS_OSCURO)
            f.pack(fill="x", padx=12, pady=2)
            tk.Label(
                f, text=texto, font=("Segoe UI", 8), fg=GRIS_TEXTO, bg=GRIS_OSCURO
            ).pack(anchor="w")
            e = ttk.Entry(f, width=14, style="Gym.TEntry")
            e.pack(anchor="w")
            e.insert(0, registro.get(clave) or "")
            entradas[clave] = e

        def guardar():
            datos = {clave: entradas[clave].get().strip() for _, clave in campos}
            if not datos["series"] and not datos["repeticiones"]:
                messagebox.showwarning(
                    "Rutinas", "Indica al menos las series o las repeticiones."
                )
                return
            try:
                database.actualizar_rutina_paciente(id_rutina, paciente_id, datos)
            except Exception as error:
                messagebox.showerror(
                    "Rutinas", f"No se pudo guardar el cambio:\n{error}"
                )
                return
            self._cargar_rutina()
            self._marcar_rutina_guardada()
            self._mensaje(f"Actualizado: {registro.get('nombre')}")
            dialogo.destroy()

        botones = tk.Frame(dialogo, bg=GRIS_OSCURO)
        botones.pack(fill="x", padx=12, pady=(10, 12))
        tk.Button(
            botones,
            text="GUARDAR",
            command=guardar,
            font=("Impact", 10),
            fg=NEGRO, bg=NEON,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=14, pady=4, cursor="hand2",
        ).pack(side="left")
        tk.Button(
            botones,
            text="CANCELAR",
            command=dialogo.destroy,
            font=("Impact", 10),
            fg=BLANCO, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=14, pady=4, cursor="hand2",
        ).pack(side="right")

        dialogo.wait_window()

    def _vaciar_rutina(self):
        paciente_id = self._paciente_actual()
        if paciente_id is None or not getattr(self, "rutina", []):
            return
        if not messagebox.askyesno(
            "Rutinas",
            "¿Vaciar toda la rutina de este paciente (todos los días de la semana)?",
        ):
            return
        try:
            database.delete_rutinas_paciente(paciente_id)
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo vaciar la rutina:\n{error}"
            )
            return
        self._cargar_rutina()
        self._marcar_rutina_guardada()
        self._mensaje("Rutina vaciada.")

    def _abrir_menu_imprimir(self):
        """Despliega las opciones de impresión debajo del botón."""
        boton = self.btn_imprimir_rutina
        self.menu_imprimir.tk_popup(
            boton.winfo_rootx(),
            boton.winfo_rooty() + boton.winfo_height(),
        )

    def _abrir_menu_guardar_rutina(self):
        """Despliega las opciones de Guardar PDF debajo del botón."""
        boton = self.btn_guardar_rutina
        self.menu_guardar_rutina.tk_popup(
            boton.winfo_rootx(),
            boton.winfo_rooty() + boton.winfo_height(),
        )

    def _imprimir_rutina(self, modo="todo", guardar=False):
        """Genera el PDF de la rutina en el modo elegido ("tabla" = solo
        plan semanal y tablas por día; "descripcion" = solo el detalle
        con imagen y descripción; "todo" = ambos) y lo abre. Con
        guardar=True pide carpeta y nombre (el PDF se escribe ahí en
        lugar de la carpeta de reportes de Documentos)."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Rutinas", "Selecciona un paciente antes de imprimir."
            )
            return
        rutina = getattr(self, "rutina", None)
        if not rutina:
            messagebox.showwarning(
                "Rutinas", "No hay ejercicios en la rutina para imprimir."
            )
            return

        # el plan enriquece cada fila con la descripción y la ilustración
        # del catálogo para el detalle del reporte (las filas de descanso
        # no están en el catálogo)
        plan = []
        for fila in rutina:
            fila = dict(fila)
            if not fila.get("descanso"):
                try:
                    ficha = database.get_rutina_ejercicio(
                        fila.get("grupo"), fila.get("num")
                    )
                except Exception:
                    ficha = None
                if ficha:
                    for campo in ("descripcion", "imagen_blob", "imagen_nombre"):
                        fila[campo] = ficha.get(campo)
            plan.append(fila)

        paciente = database.obtener_paciente(paciente_id) or {}
        nombre = paciente.get("nombre") or f"paciente_{paciente_id}"
        if guardar:
            # el usuario elige carpeta y nombre; cancelar no genera nada
            ruta = rutina_print.pedir_guardar_pdf(
                "Rutina", nombre, parent=self.marco.winfo_toplevel()
            )
            if not ruta:
                return
        else:
            ruta = rutina_print.ruta_temporal_pdf(nombre)
        try:
            rutina_print.generar_pdf_rutina(ruta, paciente, plan, modo=modo)
        except Exception as error:
            messagebox.showerror(
                "Imprimir", f"No se pudo generar el reporte:\n{error}"
            )
            return

        try:
            rutina_print.abrir_para_imprimir(ruta)
        except Exception as error:
            messagebox.showerror(
                "Imprimir",
                f"Se generó el PDF en:\n{ruta}\n\n"
                f"No se pudo abrir automáticamente: {error}",
            )
            return

        self._mensaje(
            f"PDF guardado: {ruta}" if guardar else "Rutina: reporte generado."
        )

    def _cargar_rutina(self):
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            self.rutina = []
        else:
            try:
                self.rutina = database.get_rutinas_paciente(paciente_id)
            except Exception:
                self.rutina = []
        self._render_rutina()

    def _marcar_rutina_guardada(self):
        """Enciende el letrero de guardado tras una escritura exitosa."""
        hora = datetime.now().strftime("%H:%M")
        self.lbl_rutina_guardada.configure(
            text=f"Guardada en la BD ✓ {hora}", foreground=NEON,
        )

    def _render_rutina(self):
        if not hasattr(self, "tree_rutina"):
            return
        for item in self.tree_rutina.get_children():
            self.tree_rutina.delete(item)
        semana = getattr(self, "rutina", [])
        dia_activo = getattr(self, "dia_actual", DIAS_SEMANA[0])
        self._resaltar_dia()
        filas_activas = [
            r for r in semana if (r.get("dia") or "Lunes") == dia_activo
        ]
        descanso_activo = any(r.get("descanso") for r in filas_activas)
        if hasattr(self, "btn_descanso"):
            self.btn_descanso.configure(
                text="✓ QUITAR DESCANSO" if descanso_activo else "MARCAR DÍA DE DESCANSO",
                bg=NARANJA if descanso_activo else GRIS,
                fg=NEGRO if descanso_activo else BLANCO,
            )
        # nivel raíz: la rutina semanal aplicada (guardada con las filas
        # en nombre_semana); sin nombre queda "Semana del paciente"
        nombre_semana = next(
            (r.get("nombre_semana") for r in semana if r.get("nombre_semana")),
            "",
        )
        if hasattr(self, "marco_rutina_pac"):
            self.marco_rutina_pac.configure(
                text="Rutina del paciente · "
                + (nombre_semana or "semana del paciente")
            )
        raiz = "semana"
        self.tree_rutina.insert(
            "", "end", iid=raiz, open=True,
            text=nombre_semana or "Semana del paciente",
            values=("", "", "", "", "", "", ""),
        )
        total_semana = 0
        for dia in DIAS_SEMANA:
            filas = [r for r in semana if (r.get("dia") or "Lunes") == dia]
            descanso = any(r.get("descanso") for r in filas)
            ejercicios = [r for r in filas if not r.get("descanso")]
            total_semana += len(ejercicios)
            sesion = next((r.get("notas") for r in filas if r.get("notas")), "")
            if descanso:
                texto_dia = f"{dia} · DESCANSO"
            else:
                texto_dia = (
                    f"{dia} · {len(ejercicios)} ejercicio"
                    + ("" if len(ejercicios) == 1 else "s")
                )
                if sesion:
                    texto_dia = (
                        f"{dia} · {sesion} · "
                        f"{len(ejercicios)} ejercicio"
                        + ("" if len(ejercicios) == 1 else "s")
                    )
            # la semana se abre entera de una sola vez: todos los días
            # con sus ejercicios a la vista al entrar en la subpestaña
            nodo = self.tree_rutina.insert(
                raiz, "end", iid="dia:" + dia,
                open=True,
                text=texto_dia,
                tags=("activa",) if dia == dia_activo else (),
            )
            for posicion, registro in enumerate(ejercicios, start=1):
                self.tree_rutina.insert(
                    nodo, "end", iid=str(registro["id_rutina"]),
                    text=f"{posicion}.",
                    values=(
                        registro["nombre"],
                        registro["equipo"] or "-",
                        registro["series"] or "-",
                        registro["repeticiones"] or "-",
                        registro["descanso_rep"] or "-",
                        registro["descanso_series"] or "-",
                        registro["peso"] or "-",
                    ),
                )
        total_dia = len([r for r in filas_activas if not r.get("descanso")])
        self.lbl_rutina_total.configure(
            text=f"{total_dia} ejercicio" + ("" if total_dia == 1 else "s")
            + f" · semana: {total_semana}"
        )
        # deja visible y seleccionado el día activo
        if "dia:" + dia_activo in self.tree_rutina.get_children(raiz):
            self.tree_rutina.see("dia:" + dia_activo)
            self.tree_rutina.selection_set("dia:" + dia_activo)
        self._actualizar_sesion_dia()
        # estado neutro del letrero: lo que se ve viene de la BD; los
        # escritos lo encienden en neón con la hora (_marcar_rutina_guardada)
        if hasattr(self, "lbl_rutina_guardada"):
            self.lbl_rutina_guardada.configure(
                text="Guardada en la BD ✓" if semana else "Rutina vacía",
                foreground=GRIS_TEXTO,
            )

    # ------------------------------------------------------------------
    # Rutina semanal: día en edición y días de descanso
    # ------------------------------------------------------------------

    def _cambiar_dia(self, dia):
        if dia == self.dia_actual:
            return
        self.dia_actual = dia
        self._render_rutina()

    def _resaltar_dia(self):
        for dia, btn in getattr(self, "dia_buttons", {}).items():
            seleccionado = dia == self.dia_actual
            btn.configure(
                bg=NEON if seleccionado else GRIS,
                fg=NEGRO if seleccionado else BLANCO,
            )

    def _alternar_descanso(self):
        """Marca el día actual como descanso (borrando sus ejercicios,
        con confirmación) o quita la marca si ya era descanso."""
        paciente_id = self._paciente_actual()
        if paciente_id is None:
            messagebox.showwarning(
                "Rutinas", "Selecciona un paciente antes de marcar descansos."
            )
            return
        dia = self.dia_actual
        filas = [
            r for r in getattr(self, "rutina", [])
            if (r.get("dia") or "Lunes") == dia
        ]
        if any(r.get("descanso") for r in filas):
            try:
                database.quitar_descanso(paciente_id, dia)
            except Exception as error:
                messagebox.showerror(
                    "Rutinas", f"No se pudo quitar el descanso:\n{error}"
                )
                return
            self._cargar_rutina()
            self._mensaje(f"{dia}: día de descanso quitado.")
            return
        ejercicios = [r for r in filas if not r.get("descanso")]
        if ejercicios and not messagebox.askyesno(
            "Rutinas",
            f"{dia} tiene {len(ejercicios)} ejercicio(s).\n"
            f"¿Borrarlos y marcar el día como descanso?",
        ):
            return
        try:
            database.marcar_descanso(paciente_id, dia)
        except Exception as error:
            messagebox.showerror(
                "Rutinas", f"No se pudo marcar el descanso:\n{error}"
            )
            return
        self._cargar_rutina()
        self._marcar_rutina_guardada()
        self._mensaje(f"{dia}: marcado como día de descanso.")

    def cargar(self, paciente_id):
        self.paciente_id = paciente_id
        if paciente_id is None:
            self._estado_base = "Rutinas: sin paciente seleccionado"
            self.lbl_estado.configure(text=self._estado_base)
        else:
            nombre = ""
            try:
                paciente = database.obtener_paciente(paciente_id)
                nombre = (paciente or {}).get("nombre") or ""
            except Exception:
                nombre = ""
            if nombre:
                texto = f"Rutina de {nombre} (ID {paciente_id})"
            else:
                texto = f"Rutina del paciente {paciente_id}"
            self._estado_base = texto
            self.lbl_estado.configure(text=texto)
        self._cargar_rutina()
        self._cargar_est_paciente()
        self._cargar_calentamiento_paciente()
        if hasattr(self, "tree_sem_historial"):
            self._sem_refrescar_historial()
        self._refrescar_historial_pac()

    def refrescar_estado(self):
        paciente_id = getattr(self.app, "id_paciente_antro", None)
        if paciente_id != self.paciente_id:
            self.cargar(paciente_id)
            return
        # Mismo paciente: refresca la selección de estiramientos por si cambió
        # desde la pestaña Estiramientos.
        self._cargar_est_paciente()


# Pesos desde el 1RM según el NIVEL del paciente (menú «🏋 1RM ▾» de la
# pestaña Rutina), con base en la bibliografía (ACSM 2009, Position
# Stand "Progression Models in Resistance Training for Healthy Adults",
# Med Sci Sports Exerc 41(3):687-708):
#  · Principiante: el ACSM prescribe 60-70 % del 1RM con 8-12 reps para
#    principiantes/intermedios (los novatos pueden empezar con 50-60 %
#    para aprender la técnica): se inicia por el punto medio, 65 %.
#  · Intermedio: hipertrofia principiantes/intermedios 70-85 % del 1RM
#    con 8-12 reps: se inicia al entrar al rango, 75 %.
#  · Avanzado: 70-100 % con mayoría de 6-12 RM (hipertrofia) y fuerza
#    en ciclos de 80-100 %; el meta-análisis que cita sitúa el mayor
#    efecto en el 85 % (atletas): se inicia al 85 %.
# En todos los casos el % queda limitado por el cuadro 18.8 del NSCA
# para las repeticiones del ejercicio (nunca se prescribe un % mayor
# del que corresponde a esas reps).
SEM_NIVELES_ACSM = {
    "Principiante": {
        "pct": 65, "rir": "2-3",
        "base": "65 % = ACSM 2009: 60-70 % del 1RM con 8-12 reps en "
                "principiantes/intermedios (punto medio)",
    },
    "Intermedio": {
        "pct": 75, "rir": "1-2",
        "base": "75 % = ACSM 2009: hipertrofia 70-85 % del 1RM con 8-12 "
                "reps (se inicia al entrar al rango)",
    },
    "Avanzado": {
        "pct": 85, "rir": "0-1",
        "base": "85 % = ACSM 2009: avanzados 70-100 % del 1RM con mayoría "
                "de 6-12 RM y fuerza en ciclos de 80-100 % (mayor efecto "
                "en atletas)",
    },
}

# ----------------------------------------------------------------------
# Prescripción por OBJETIVO (pedido del autor: «opciones de progresión
# para cada semana según si son para fuerza, hipertrofia o resistencia»).
# El objetivo elegido decide con qué % del 1RM se cargan los ejercicios
# de la semana (pesos desde 1RM). Base: ACSM 2009, Position Stand
# «Progression Models in Resistance Training for Healthy Adults», Med Sci
# Sports Exerc 41(3):687-708 (el PDF que acompaña a la app): cuadro 2 y
# las secciones «Program design recommendations» de cada objetivo.
# Hipertrofia conserva los valores que siempre usó la app
# (SEM_NIVELES_ACSM): es el objetivo por defecto y con él nada cambia.
#   pct : % del 1RM por nivel, limitado por el cuadro 18.8 del NSCA
#         para las reps del ejercicio (_sem_pct_reps).
#   base: texto bibliográfico de ese % por nivel (mensajes y calculadora).
#   resumen_corto: prescripción corta que va junto al selector de objetivo.
# Lo demás (carga, reps, series, descanso, velocidad, frecuencia, regla y
# modelos) es la referencia del Position Stand para cada objetivo.
# ----------------------------------------------------------------------
SEM_OBJETIVOS = ("Fuerza", "Hipertrofia", "Resistencia")
SEM_OBJETIVO_DEFECTO = "Hipertrofia"

SEM_OBJETIVOS_ACSM = {
    "Fuerza": {
        # cat. A: novato-intermedio 60-70 % del 1RM con 8-12 reps;
        # avanzados ciclos de 80-100 %
        "pct": {"Principiante": 65, "Intermedio": 70, "Avanzado": 85},
        "carga": {"Principiante": "60-70 % 1RM", "Intermedio": "60-70 % 1RM",
                  "Avanzado": "80-100 % 1RM"},
        "base": {
            "Principiante": "65 % = ACSM 2009: 60-70 % del 1RM con 8-12 "
                            "reps en principiantes/intermedios (punto "
                            "medio)",
            "Intermedio": "70 % = ACSM 2009: 60-70 % del 1RM con 8-12 "
                          "reps (tope del rango; 80 % si el ejercicio es "
                          "de 6 reps o menos)",
            "Avanzado": "85 % = ACSM 2009: ciclos de 80-100 % del 1RM "
                        "(mayor efecto en atletas)",
        },
        "reps": {"Principiante": "8-12", "Intermedio": "8-12",
                 "Avanzado": "1-6 (énfasis en cargas pesadas)"},
        "series": {"Principiante": "1-3",
                   "Intermedio": "múltiples, con variación sistemática",
                   "Avanzado": "múltiples, con variación sistemática"},
        "descanso": {
            n: "2-3 min base · 1-2 min asistencia"
            for n in SEM_NIVELES_ACSM
        },
        "descanso_app": "120-180",
        "velocidad": {
            "Principiante": "lenta y moderada",
            "Intermedio": "moderada (1-2 s conc · 1-2 s exc)",
            "Avanzado": "lenta no intencional → rápida",
        },
        "frecuencia": {"Principiante": "2-3 d/sem · cuerpo completo",
                       "Intermedio": "3-4 d/sem", "Avanzado": "4-6 d/sem"},
        "resumen": "60-70 % 1RM (avanzados 80-100 %) · 8-12 reps · "
                   "descanso 2-3 min · la carga sube 2,5-5 % por semana "
                   "(regla 2-10 %)",
        "resumen_corto": "60-70 % · 8-12 reps · 2-3 min",
        "regla": "Regla de progresión del ACSM 2009 (cat. B): al "
                 "completar 1-2 repeticiones por encima de las objetivo "
                 "con la carga actual en DOS sesiones consecutivas, "
                 "subir la carga 2-10 % (menos en ejercicios de "
                 "musculatura pequeña, más en los grandes). El novato "
                 "empieza con 1-3 series; intermedio y avanzado trabajan "
                 "con series múltiples variando volumen e intensidad de "
                 "forma sistemática, sin aumentar el volumen de golpe "
                 "(cat. A).",
        "modelos": "Modelos del ACSM 2009: periodización LINEAL o "
                   "clásica (mucho volumen y poca intensidad al inicio; "
                   "el volumen baja y la intensidad sube con las "
                   "semanas), superior al entrenamiento no periodizado "
                   "para la fuerza máxima, y ONDULANTE (rota cargas "
                   "pesadas, medias y ligeras, p. ej. 3-5, 8-10 y 12-15 "
                   "RM, dentro del ciclo).",
    },
    "Hipertrofia": {
        # los valores de siempre de la app (cat. A: 70-85 % del 1RM con
        # 8-12 reps y 1-3 series en novatos/intermedios; avanzados
        # 70-100 %, 1-12 reps y 3-6 series con mayoría de 6-12 RM)
        "pct": {n: c["pct"] for n, c in SEM_NIVELES_ACSM.items()},
        "base": {n: c["base"] for n, c in SEM_NIVELES_ACSM.items()},
        "carga": {"Principiante": "70-85 % 1RM", "Intermedio": "70-85 % 1RM",
                  "Avanzado": "70-100 % 1RM"},
        "reps": {"Principiante": "8-12", "Intermedio": "8-12",
                 "Avanzado": "1-12 (mayoría 6-12 RM)"},
        "series": {"Principiante": "1-3", "Intermedio": "1-3",
                   "Avanzado": "3-6"},
        "descanso": {
            "Principiante": "1-2 min",
            "Intermedio": "1-2 min",
            "Avanzado": "2-3 min pesados · 1-2 min resto",
        },
        "descanso_app": "60-120",
        "velocidad": {
            "Principiante": "lenta a moderada",
            "Intermedio": "lenta a moderada",
            "Avanzado": "lenta, moderada o rápida",
        },
        "frecuencia": {
            "Principiante": "2-3 d/sem · cuerpo completo",
            "Intermedio": "2-3 cuerpo completo o 4 (superior/inferior)",
            "Avanzado": "4-6 d/sem · rutinas divididas",
        },
        "resumen": "70-85 % 1RM · 8-12 reps · descanso 1-2 min · series "
                   "múltiples; la carga sube 2,5-5 % por semana",
        "resumen_corto": "70-85 % · 8-12 reps · 1-2 min",
        "regla": "Regla de progresión del ACSM 2009: series múltiples "
                 "(volumen moderado a alto) con 70-85 % del 1RM y 8-12 "
                 "reps y descansos de 1-2 min (cat. A y C); a largo plazo "
                 "hace falta aumentar el volumen poco a poco para seguir "
                 "progresando. Avanzados: 70-100 % del 1RM, 1-12 reps en "
                 "3-6 series periodizadas, con la mayoría del trabajo en "
                 "6-12 RM (cat. C).",
        "modelos": "Modelos del ACSM 2009: para hipertrofia conviene "
                   "combinar el trabajo de fuerza (carga mecánica) con el "
                   "de hipertrofia (carga moderada, reps altas y "
                   "descansos cortos); la variación sistemática de "
                   "volumen e intensidad (lineal u ondulante) es lo más "
                   "eficaz a largo plazo.",
    },
    "Resistencia": {
        # resistencia muscular local: cargas ligeras a moderadas
        # (40-60 % del 1RM) con reps altas (≥15) y descansos ≤90 s; el
        # nivel cambia el VOLUMEN (10-15 reps novato/intermedio; 10-25 o
        # más en avanzado, cat. A y C), no la carga
        "pct": {"Principiante": 50, "Intermedio": 60, "Avanzado": 60},
        "carga": {"Principiante": "40-60 % 1RM", "Intermedio": "40-60 % 1RM",
                  "Avanzado": "40-60 % 1RM"},
        "base": {
            "Principiante": "50 % = ACSM 2009: punto medio de 40-60 % del "
                            "1RM (carga ligera a moderada con 15 reps o "
                            "más y descansos ≤90 s); la carga no sube, "
                            "progresa el volumen (10-15 reps)",
            "Intermedio": "60 % = ACSM 2009: tope de 40-60 % del 1RM; la "
                          "carga no sube, progresa el volumen (10-15 reps "
                          "en series múltiples)",
            "Avanzado": "60 % = ACSM 2009: tope de 40-60 % del 1RM; la "
                        "carga no sube, progresa el volumen (10-25 reps o "
                        "más, mayor volumen con intensidades ligeras)",
        },
        "reps": {"Principiante": "10-15", "Intermedio": "10-15",
                 "Avanzado": "10-25 o más"},
        "series": {"Principiante": "múltiples (volumen moderado a alto)",
                   "Intermedio": "múltiples (volumen moderado a alto)",
                   "Avanzado": "múltiples (mayor volumen total)"},
        "descanso": {
            n: "<1 min (10-15 reps) · 1-2 min (15+)"
            for n in SEM_NIVELES_ACSM
        },
        "descanso_app": "30-60",
        "velocidad": {
            n: "lenta (10-15 reps) · mod.-rápida (15+)"
            for n in SEM_NIVELES_ACSM
        },
        "frecuencia": {
            "Principiante": "2-3 d/sem · cuerpo completo",
            "Intermedio": "3 cuerpo completo o 4 (superior/inferior)",
            "Avanzado": "4-6 d/sem · rutinas divididas",
        },
        "resumen": "carga ligera 40-60 % 1RM · 10-15 reps (15-25 o más) · "
                   "descansos de menos de 1-2 min · progresa el volumen, "
                   "no la carga",
        "resumen_corto": "40-60 % · 10-25 reps · <1-2 min",
        "regla": "Regla de progresión del ACSM 2009: cargas ligeras con "
                 "repeticiones altas (15-25 o más) y descansos cortos "
                 "(≤90 s) son lo más eficaz; avanzados: varias "
                 "estrategias de carga en series múltiples (10-25 reps o "
                 "más) periodizadas hacia un mayor volumen con "
                 "intensidades ligeras (cat. C). Se progresa subiendo "
                 "repeticiones y series o acortando los descansos, no la "
                 "carga.",
        "modelos": "Modelos del ACSM 2009: la periodización LINEAL "
                   "INVERSA (toda la intensidad y poco volumen al inicio; "
                   "la intensidad baja y el volumen sube) fue superior a "
                   "los otros modelos para la resistencia muscular local "
                   "(Rhea et al. 2003); el entrenamiento en CIRCUITO "
                   "(descanso mínimo entre estaciones) también la "
                   "aumenta.",
    },
}


def _sem_cfg_objetivo(objetivo=None):
    """Prescripción ACSM 2009 del objetivo (Fuerza / Hipertrofia /
    Resistencia); sin objetivo válido, la de Hipertrofia (los valores de
    siempre de la app)."""
    cfg = SEM_OBJETIVOS_ACSM.get(objetivo)
    return cfg or SEM_OBJETIVOS_ACSM[SEM_OBJETIVO_DEFECTO]


def _sem_nivel_valido(nivel):
    return nivel if nivel in SEM_NIVELES_ACSM else "Principiante"


def _sem_base_objetivo(objetivo, nivel):
    """Texto bibliográfico del % del 1RM para el objetivo y el nivel (el
    que va en los mensajes y en la calculadora de 1RM)."""
    cfg = _sem_cfg_objetivo(objetivo)
    return cfg["base"][_sem_nivel_valido(nivel)]


def _sem_pct_nivel(nivel, objetivo=None):
    """% del 1RM con el que se carga un ejercicio según el nivel elegido y
    el OBJETIVO (Fuerza / Hipertrofia / Resistencia; sin objetivo,
    Hipertrofia): el % base del nivel. Lo limita después el cuadro 18.8
    del NSCA para las repeticiones (_sem_pct_reps)."""
    nivel = _sem_nivel_valido(nivel)
    return _sem_cfg_objetivo(objetivo)["pct"][nivel]


def _sem_pct_reps(reps, nivel="Principiante", objetivo=None):
    """% del 1RM para un ejercicio según el nivel del paciente y el
    objetivo, limitado por el cuadro 18.8 del NSCA para las repeticiones
    del ejercicio (nunca mayor): min(% nivel, % cuadro). Fuerza: en
    intermedios y avanzados un ejercicio de 6 reps o menos (fuerza
    pesada) entra al rango de avanzados del ACSM 2009 (80-100 % del 1RM),
    nunca por debajo del 80 %. None si las repeticiones no son
    interpretables."""
    import calculadora_1rm

    nivel = _sem_nivel_valido(nivel)
    pct_nivel = _sem_pct_nivel(nivel, objetivo)
    pct_cuadro = calculadora_1rm.pct_para_reps(reps)
    if pct_cuadro is None:
        return None
    m = re.search(r"\d+", str(reps or ""))
    if (objetivo == "Fuerza" and nivel != "Principiante" and m
            and int(m.group()) <= 6):
        pct_nivel = max(float(pct_nivel), 80.0)
    return min(float(pct_nivel), pct_cuadro)
