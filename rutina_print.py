"""
Generación del reporte imprimible de la rutina de ejercicio.

Exporta a PDF con ReportLab: membrete institucional, datos del paciente
y, según el modo elegido, el plan semanal (día a día con sus descansos)
con la tabla de ejercicios de cada día y/o el detalle de cada uno con su
ilustración y su descripción tal como están guardadas en el catálogo de
la base de datos.  Modos: "todo", "tabla" y "descripcion".
"""
import io
import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (
    Image as RLImage,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from impresion_utils import (
    abrir_para_imprimir,
    calcular_edad,
    crear_membrete,
    nombre_pdf,
    pedir_guardar_pdf,
)
from impresion_utils import ruta_temporal_pdf as _ruta_temporal_pdf
from rutas import base_dir

__all__ = [
    "abrir_para_imprimir",
    "calcular_edad",
    "generar_pdf_rutina",
    "nombre_pdf",
    "pedir_guardar_pdf",
    "ruta_temporal_pdf",
]

NEGRO = colors.HexColor("#121212")
GRIS_OSCURO = colors.HexColor("#1E1E1E")
GRIS = colors.HexColor("#2C2C2C")
NARANJA = colors.HexColor("#FF6D00")
GRIS_TEXTO = colors.HexColor("#B0B0B0")

RUTA_IMAGENES = os.path.join(base_dir(), "assets", "rutinas")

MAX_ANCHO_IMAGEN = 3.1 * inch
MAX_ALTO_IMAGEN = 3.4 * inch

# Días de la semana de la rutina (mismo orden que la pestaña Menús)
DIAS_SEMANA = (
    "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo",
)


def _por_dia(plan):
    """Agrupa las filas de la rutina por día en orden de semana; cada
    grupo conserva el orden guardado."""
    por_dia = {}
    for fila in plan:
        por_dia.setdefault(fila.get("dia") or "Lunes", []).append(fila)
    dias = [d for d in DIAS_SEMANA if d in por_dia]
    dias += [d for d in por_dia if d not in DIAS_SEMANA]
    return [(d, por_dia[d]) for d in dias]


def _escapar(texto):
    """Escapa caracteres XML para ReportLab."""
    if texto is None:
        return ""
    texto = str(texto)
    return texto.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _multi(texto):
    """Escapa el texto y conserva los saltos de línea como <br/>."""
    return _escapar(texto).replace("\n", "<br/>")


def _estilos():
    base = getSampleStyleSheet()
    return {
        "titulo": ParagraphStyle(
            "titulo", parent=base["Title"], fontName="Helvetica-Bold",
            fontSize=18, leading=22, textColor=NEGRO, spaceAfter=2,
        ),
        "subtitulo": ParagraphStyle(
            "subtitulo", parent=base["Normal"], fontName="Helvetica",
            fontSize=10, leading=13, textColor=GRIS_TEXTO, spaceAfter=8,
        ),
        "seccion": ParagraphStyle(
            "seccion", parent=base["Heading2"], fontName="Helvetica-Bold",
            fontSize=12, leading=15, textColor=NARANJA,
            spaceBefore=10, spaceAfter=4, keepWithNext=1,
        ),
        "ejercicio": ParagraphStyle(
            "ejercicio", parent=base["Heading3"], fontName="Helvetica-Bold",
            fontSize=11.5, leading=15, textColor=NEGRO, spaceAfter=2,
            keepWithNext=1,
        ),
        "normal": ParagraphStyle(
            "normal", parent=base["Normal"], fontName="Helvetica",
            fontSize=9, leading=12, textColor=NEGRO, alignment=TA_LEFT,
        ),
        "etiqueta": ParagraphStyle(
            "etiqueta", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=9, leading=12, textColor=colors.HexColor("#444444"),
        ),
        # la misma en blanco, para etiquetas sobre fondo oscuro (la columna
        # gris de los datos del paciente): la oscura no se lee encima
        "etiqueta_clara": ParagraphStyle(
            "etiqueta_clara", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=9, leading=12, textColor=colors.white,
        ),
        "centro": ParagraphStyle(
            "centro", parent=base["Normal"], fontName="Helvetica-Bold",
            fontSize=8.5, leading=11, textColor=colors.white, alignment=TA_CENTER,
        ),
        "celda": ParagraphStyle(
            "celda", parent=base["Normal"], fontName="Helvetica",
            fontSize=8.5, leading=11, textColor=NEGRO, alignment=TA_LEFT,
        ),
        "pie": ParagraphStyle(
            "pie", parent=base["Normal"], fontName="Helvetica-Oblique",
            fontSize=8, leading=10, textColor=GRIS_TEXTO, alignment=TA_CENTER,
        ),
    }


def ruta_temporal_pdf(nombre_paciente):
    """Ruta del PDF temporal de rutina para un paciente."""
    return _ruta_temporal_pdf("Rutina", nombre_paciente)


def _imagen_flowable(ficha):
    """Ilustración del ejercicio (blob de la BD o archivo) ajustada a la
    caja de la página; None si no hay imagen disponible."""
    fuente = None
    blob = ficha.get("imagen_blob")
    if blob:
        fuente = io.BytesIO(blob)
    else:
        nombre = ficha.get("imagen_nombre") or ""
        if nombre:
            ruta = os.path.join(
                RUTA_IMAGENES, ficha.get("grupo") or "", nombre
            )
            if os.path.exists(ruta):
                fuente = ruta
    if fuente is None:
        return None
    try:
        ancho_px, alto_px = ImageReader(fuente).getSize()
    except Exception:
        return None
    if not ancho_px or not alto_px:
        return None
    escala = min(MAX_ANCHO_IMAGEN / ancho_px, MAX_ALTO_IMAGEN / alto_px)
    imagen = RLImage(
        fuente, width=ancho_px * escala, height=alto_px * escala
    )
    imagen.hAlign = "CENTER"
    return imagen


def _tabla_datos(estilos, paciente, momento):
    fecha_nac = paciente.get("fecha_nacimiento") or paciente.get("dob") or ""
    edad = calcular_edad(fecha_nac)
    datos = [
        ("Nombre", paciente.get("nombre") or "-"),
        ("Edad", f"{edad} años" if edad is not None else "-"),
        ("Dirección", paciente.get("direccion") or "-"),
        ("Teléfono", paciente.get("telefono") or "-"),
        ("Fecha de impresión", momento.strftime("%d/%m/%Y %H:%M")),
    ]
    tabla = Table(
        [
            [
                Paragraph(f"{etiqueta}:", estilos["etiqueta_clara"]),
                Paragraph(_escapar(valor), estilos["normal"]),
            ]
            for etiqueta, valor in datos
        ],
        colWidths=[1.6 * inch, 4.6 * inch],
        hAlign="LEFT",
    )
    tabla.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), GRIS),
                ("TEXTCOLOR", (0, 0), (0, -1), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, GRIS),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    return tabla


def _tabla_plan_semanal(estilos, grupos):
    """Vista de la semana: cada día con su número de ejercicios o su
    marca de descanso."""
    resumen = [
        [
            Paragraph("Día", estilos["centro"]),
            Paragraph("Contenido", estilos["centro"]),
        ]
    ]
    for dia, filas in grupos:
        if any(f.get("descanso") for f in filas):
            contenido = "DÍA DE DESCANSO"
        else:
            ejercicios = [f for f in filas if not f.get("descanso")]
            total = len(ejercicios)
            # sesión de la plantilla semanal guardada en las notas
            sesion = next(
                (f.get("notas") for f in ejercicios if f.get("notas")), ""
            )
            plural = "" if total == 1 else "s"
            contenido = (
                f"{sesion} · " if sesion else ""
            ) + f"{total} ejercicio{plural}"
        resumen.append(
            [
                Paragraph(_escapar(dia), estilos["celda"]),
                Paragraph(contenido, estilos["celda"]),
            ]
        )
    tabla = Table(
        resumen, colWidths=[1.4 * inch, 4.8 * inch], repeatRows=1, hAlign="LEFT"
    )
    tabla.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), GRIS_OSCURO),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, GRIS),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1),
                 [colors.white, colors.HexColor("#F2F2F2")]),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return tabla


def _tabla_resumen(estilos, plan):
    """Tabla de la rutina: ejercicio, series, repeticiones, descansos y
    peso de cada ejercicio en el orden del paciente."""
    resumen = [
        [
            Paragraph("#", estilos["centro"]),
            Paragraph("Ejercicio", estilos["centro"]),
            Paragraph("Series", estilos["centro"]),
            Paragraph("Reps", estilos["centro"]),
            Paragraph("Descanso entre ejercicios (s)", estilos["centro"]),
            Paragraph("Descanso entre series (s)", estilos["centro"]),
            Paragraph("Peso", estilos["centro"]),
        ]
    ]
    for posicion, fila in enumerate(plan, start=1):
        resumen.append(
            [
                Paragraph(str(posicion), estilos["celda"]),
                Paragraph(_escapar(fila.get("nombre", "")), estilos["celda"]),
                Paragraph(_escapar(fila.get("series") or "-"), estilos["celda"]),
                Paragraph(_escapar(fila.get("repeticiones") or "-"), estilos["celda"]),
                Paragraph(_escapar(fila.get("descanso_rep") or "-"), estilos["celda"]),
                Paragraph(_escapar(fila.get("descanso_series") or "-"), estilos["celda"]),
                Paragraph(_escapar(fila.get("peso") or "-"), estilos["celda"]),
            ]
        )
    tabla = Table(
        resumen,
        colWidths=[
            0.3 * inch, 2.1 * inch, 0.55 * inch, 0.55 * inch,
            1.1 * inch, 1.1 * inch, 1.1 * inch,
        ],
        repeatRows=1,
        hAlign="LEFT",
    )
    tabla.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), GRIS_OSCURO),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, GRIS),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1),
                 [colors.white, colors.HexColor("#F2F2F2")]),
                ("TOPPADDING", (0, 0), (-1, -1), 3),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return tabla


def _clave_ejercicio(fila):
    """Identidad del ejercicio para describirlo una sola vez: el del
    catálogo (grupo y número) o, si no viene de ahí, su nombre sin
    mayúsculas ni espacios de más."""
    grupo, num = fila.get("grupo"), fila.get("num")
    if grupo and num is not None and str(num) != "":
        return ("catálogo", str(grupo), str(num))
    return ("nombre", " ".join(str(fila.get("nombre") or "").lower().split()))


def _prescripcion(fila):
    """(texto, peso, descansos) de la prescripción de una fila: series ×
    repeticiones; el peso; y los descansos (solo los que trae)."""
    partes = []
    if fila.get("series"):
        partes.append(f"{_escapar(fila['series'])} series")
    if fila.get("repeticiones"):
        partes.append(f"{_escapar(fila['repeticiones'])} repeticiones")
    peso = f"Peso: {_escapar(fila['peso'])}" if fila.get("peso") else ""
    descansos = []
    if fila.get("descanso_series"):
        descansos.append(
            f"Descanso entre series: {_escapar(fila['descanso_series'])} s"
        )
    if fila.get("descanso_rep"):
        descansos.append(
            f"Descanso entre ejercicios: {_escapar(fila['descanso_rep'])} s"
        )
    return " × ".join(partes), peso, tuple(descansos)


def _bloque_detalle(estilos, fila, posicion, apariciones=None):
    """Flowables del detalle de un ejercicio (texto + ilustración).
    `apariciones` son todas las filas de la rutina con ese ejercicio (los
    días en que se hace): como el detalle se imprime una sola vez, con
    ellas se anotan los días y la prescripción de cada uno si cambia."""
    bloque = []
    bloque.append(
        Paragraph(f"{posicion}. {_escapar(fila.get('nombre', ''))}", estilos["ejercicio"])
    )

    apariciones = apariciones or [fila]
    meta = []
    if fila.get("equipo"):
        meta.append(f"Equipo: {_escapar(fila['equipo'])}")

    prescripciones = [_prescripcion(f) for f in apariciones]
    dias = []
    for otra in apariciones:
        dia = otra.get("dia") or ""
        if dia and dia not in dias:
            dias.append(dia)
    if all(p == prescripciones[0] for p in prescripciones):
        # la misma prescripción siempre: como siempre se imprimió
        texto, peso, descansos = prescripciones[0]
        if texto:
            meta.append(f"Prescripción: {texto}")
        if peso:
            meta.append(peso)
        meta.extend(descansos)
        if len(dias) > 1:
            meta.append("Días: " + ", ".join(d.capitalize() for d in dias))
    else:
        # la prescripción cambia según el día: una línea por prescripción
        # con los días que la comparten; los descansos, si son los mismos
        # todos los días, se ponen una sola vez al final
        mismo_descanso = len({p[2] for p in prescripciones}) == 1
        grupos = []
        for otra, p in zip(apariciones, prescripciones):
            dia = otra.get("dia") or ""
            if grupos and grupos[-1][0] == p:
                if dia and dia not in grupos[-1][1]:
                    grupos[-1][1].append(dia)
            else:
                grupos.append((p, [dia] if dia else []))
        for (texto, peso, descansos), dias_grupo in grupos:
            partes = [t for t in (texto, peso) if t]
            if not mismo_descanso:
                partes.extend(descansos)
            if partes:
                quien = ", ".join(d.capitalize() for d in dias_grupo)
                meta.append((f"{quien}: " if quien else "") + " | ".join(partes))
        if mismo_descanso:
            meta.extend(prescripciones[0][2])
    if meta:
        bloque.append(Paragraph(" | ".join(meta), estilos["normal"]))

    imagen = _imagen_flowable(fila)
    if imagen is not None:
        bloque.append(imagen)

    if fila.get("descripcion"):
        bloque.append(Paragraph(_multi(fila["descripcion"]), estilos["normal"]))

    return bloque


SUBTITULOS_POR_MODO = {
    "todo": "Nutrición Deportiva — Rutina semanal de resistencia del paciente",
    "tabla": "Nutrición Deportiva — Plan semanal y tablas de la rutina del paciente",
    "descripcion": "Nutrición Deportiva — Descripción e ilustración de los ejercicios del paciente",
}


def generar_pdf_rutina(ruta, paciente, plan, modo="todo", momento_impresion=None):
    """
    Genera el PDF del reporte de la rutina de ejercicio.

    paciente: dict con nombre, fecha_nacimiento/dob, direccion, telefono.
    plan: filas de rutinas_paciente en orden, cada una enriquecida con
          descripcion, imagen_blob e imagen_nombre del catálogo.
    modo: "todo" (plan semanal + tablas por día + detalle con imagen y
          descripción), "tabla" (solo el plan semanal y las tablas de
          cada día, sin descripciones) o "descripcion" (solo el detalle
          de cada ejercicio con su ilustración y su descripción).
          Cada ejercicio se describe UNA sola vez, la primera vez que
          aparece: si la rutina lo repite otro día, su fila sigue en la
          tabla de ese día pero la descripción no se vuelve a imprimir.
    """
    estilos = _estilos()
    momento = momento_impresion or datetime.now()

    doc = SimpleDocTemplate(
        ruta,
        pagesize=letter,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch,
        title=f"Rutina — {paciente.get('nombre', '')}",
        author="Nutrición Deportiva",
    )

    elementos = []

    # --- Membrete institucional (logo + datos del profesional) ---
    elementos.extend(crear_membrete())

    # --- Encabezado ---
    elementos.append(Paragraph("REPORTE DE RUTINA DE EJERCICIO", estilos["titulo"]))
    elementos.append(
        Paragraph(
            SUBTITULOS_POR_MODO.get(modo, SUBTITULOS_POR_MODO["todo"]),
            estilos["subtitulo"],
        )
    )

    # --- Datos del paciente ---
    elementos.append(_tabla_datos(estilos, paciente, momento))
    elementos.append(Spacer(1, 0.12 * inch))

    # --- Plan semanal y detalle por día ---
    grupos = _por_dia(plan)
    if not plan:
        elementos.append(Paragraph("RUTINA SEMANAL", estilos["seccion"]))
        elementos.append(
            Paragraph("No hay ejercicios en la rutina.", estilos["normal"])
        )
    else:
        if modo != "descripcion":
            elementos.append(Paragraph("PLAN SEMANAL", estilos["seccion"]))
            elementos.append(_tabla_plan_semanal(estilos, grupos))
            elementos.append(Spacer(1, 0.1 * inch))

        # cada ejercicio se describe una sola vez: estas son todas sus
        # filas en la rutina (los días en que se hace)
        apariciones = {}
        for fila in plan:
            if not fila.get("descanso"):
                apariciones.setdefault(_clave_ejercicio(fila), []).append(fila)
        descritos = set()

        for dia, filas in grupos:
            es_descanso = any(f.get("descanso") for f in filas)
            ejercicios = [f for f in filas if not f.get("descanso")]
            # los que aún no están descritos, y cada uno una sola vez
            # aunque se repita en la tabla del día
            nuevas, vistas = [], set()
            for f in ejercicios:
                clave = _clave_ejercicio(f)
                if clave not in descritos and clave not in vistas:
                    nuevas.append(f)
                    vistas.add(clave)
            if modo == "descripcion" and not es_descanso and not nuevas:
                # los de este día ya quedaron descritos: no se imprime el
                # título del día solo
                continue
            elementos.append(Paragraph(dia.upper(), estilos["seccion"]))
            if es_descanso:
                elementos.append(
                    Paragraph(
                        "Día de descanso: recuperación, sueño e hidratación. "
                        "Opcionalmente caminata ligera o movilidad articular.",
                        estilos["normal"],
                    )
                )
                elementos.append(Spacer(1, 0.1 * inch))
                continue
            if modo != "descripcion":
                elementos.append(_tabla_resumen(estilos, ejercicios))
                elementos.append(Spacer(1, 0.08 * inch))
            if modo != "tabla":
                # sin tabla el detalle se numera corrido; con tabla, con la
                # posición que tiene el ejercicio en la de su día
                posicion_en_dia = {
                    id(f): i for i, f in enumerate(ejercicios, start=1)
                }
                for i, fila in enumerate(nuevas, start=1):
                    posicion = i if modo == "descripcion" else posicion_en_dia[id(fila)]
                    elementos.extend(
                        _bloque_detalle(
                            estilos, fila, posicion,
                            apariciones[_clave_ejercicio(fila)],
                        )
                    )
                    elementos.append(Spacer(1, 0.14 * inch))
                descritos.update(_clave_ejercicio(f) for f in ejercicios)

    # --- Pie ---
    elementos.append(Spacer(1, 0.2 * inch))
    elementos.append(
        Paragraph(
            "Este reporte es informativo y no sustituye la valoración de un "
            "profesional de la salud. Realiza los ejercicios con la técnica "
            "descrita, de forma progresiva y ante cualquier molestia detén "
            "la actividad y consulta a tu profesional.",
            estilos["pie"],
        )
    )

    doc.build(elementos)
    return ruta
