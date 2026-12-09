"""
Pestaña Antecedentes - Antecedentes patológicos y no patológicos.

Estructurado según la Historia Clínica Nutricional:
  - Antecedentes patológicos: familiares, personales, quirúrgicos
  - Antecedentes no patológicos: hábitos (tabaco, alcohol, drogas, café),
    medicamentos, actividad física y problemas intestinales
"""
import tkinter as tk
from tkinter import messagebox, ttk

import antecedentes_print
import cambios
import database
import voz
from antecedentes_defs import (
    ETIQUETA_HABITOS,
    HABITOS_OPCIONES,
    OPCIONES_ESTILO,
    OPCIONES_SELECCION,
    SECCION_EVALUACION_SELECCION,
    SECCION_EVALUACION_TEXTO,
    SECCION_ESTILO_SELECCION,
    SECCION_ESTILO_TEXTO,
    SECCION_NOPATOLOGICOS_HABITOS,
    SECCION_NOPATOLOGICOS_TEXTO,
    SECCION_PATOLOGICOS,
)
from impresion_utils import destino_reporte

NEGRO = "#121212"
GRIS_OSCURO = "#1E1E1E"
GRIS = "#2C2C2C"
NEON = "#C6FF00"
NARANJA = "#FF6D00"
BLANCO = "#F5F5F5"
GRIS_TEXTO = "#B0B0B0"

# (clave, etiqueta, alto_en_caracteres)
CAMPOS_PATOLOGICOS = [
    ("pat_familiares", "Antecedentes familiares", 6),
    ("pat_personales", "Antecedentes personales", 5),
    ("pat_alergia_alimentaria", "Alergia alimentaria", 4),
    ("pat_quirurgicos", "Antecedentes quirúrgicos", 5),
]

CAMPOS_NOPATOLOGICOS_TEXTO = [
    ("nopat_medicamentos", "Medicamentos", 4),
    ("nopat_actividad_fisica", "Actividad física", 4),
    ("nopat_problemas_intestinales", "Problemas intestinales", 4),
]


class AntecedentesTab:
    def __init__(self, app):
        self.app = app
        self.paciente_id = None
        self.textos = {}
        self.habitos = {}
        self.desplegables = {}
        self.selecciones = {}
        self._foto = None   # estado del formulario tal como se cargó/guardó

    # ------------------------------------------------------------------
    def create(self, parent):
        self.marco = ttk.Frame(parent, style="Gym.TFrame")
        parent.add(self.marco, text="  📋 Antecedentes  ")

        titulo = tk.Label(
            self.marco,
            text="ANTECEDENTES CLÍNICOS",
            font=("Impact", 20), fg=NEON, bg=GRIS_OSCURO,
        )
        titulo.pack(fill="x", pady=(4, 2))

        self.lbl_estado = ttk.Label(
            self.marco, text="Antecedentes: sin paciente seleccionado",
            style="Estado.TLabel",
        )
        self.lbl_estado.pack(anchor="w", padx=8, pady=(0, 4))

        # La barra va primero para que pack le reserve el pie de la
        # pestaña: los paneles no pueden comprimirla ni taparla aunque
        # su contenido sea más alto que la ventana.
        self._crear_barra_acciones(self.marco)

        paned = ttk.PanedWindow(self.marco, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self._crear_panel_patologicos(paned)
        self._crear_panel_nopatologicos(paned)
        self._crear_panel_evaluacion(paned)
        self._crear_panel_estilo(paned)

        self._foto = self._estado()

    def _crear_barra_acciones(self, parent):
        """Barra GUARDAR · EDITAR · IMPRIMIR · GUARDAR PDF · LIMPIAR al
        pie de la pestaña, fuera de los paneles y siempre visible."""
        barra = ttk.Frame(parent, style="Gym.TFrame")
        barra.pack(side=tk.BOTTOM, fill="x", padx=8, pady=(2, 6))
        for texto, cmd, fg, bg, act_bg, act_fg in (
            ("💾 GUARDAR", self.guardar, NEGRO, NARANJA, NEON, NEGRO),
            ("✏ EDITAR", self.editar, BLANCO, GRIS, NEON, NEGRO),
            ("🖨 IMPRIMIR", self.imprimir, NEGRO, NEON, NARANJA, BLANCO),
            ("💾 GUARDAR PDF", lambda: self.imprimir(guardar=True),
             NEGRO, NEON, NARANJA, BLANCO),
            ("🧹 LIMPIAR", self.limpiar, NEON, GRIS, NARANJA, BLANCO),
        ):
            tk.Button(
                barra, text=texto, command=cmd, font=("Impact", 12),
                fg=fg, bg=bg, activebackground=act_bg, activeforeground=act_fg,
                relief="flat", padx=18, pady=6, cursor="hand2",
            ).pack(side="left", padx=4)

    # ------------------------------------------------------------------
    def _crear_panel_patologicos(self, paned):
        left = ttk.LabelFrame(
            paned, text="ANTECEDENTES PATOLÓGICOS", padding=5
        )
        paned.add(left, weight=1)

        ttk.Label(
            left,
            text="Enfermedades y antecedentes con patología",
            style="Estado.TLabel", font=("Segoe UI", 8),
        ).pack(anchor=tk.W, padx=4, pady=(0, 4))

        for clave, etiqueta, alto in CAMPOS_PATOLOGICOS:
            self._crear_area_texto(left, clave, etiqueta, alto)

    def _crear_panel_nopatologicos(self, paned):
        right = ttk.LabelFrame(
            paned, text="ANTECEDENTES NO PATOLÓGICOS", padding=5
        )
        paned.add(right, weight=1)

        ttk.Label(
            right,
            text="Hábitos, medicación y función digestiva",
            style="Estado.TLabel", font=("Segoe UI", 8),
        ).pack(anchor=tk.W, padx=4, pady=(0, 4))

        # --- Hábitos ---
        ttk.Label(right, text="HÁBITOS", style="Gym.TLabel").pack(
            anchor=tk.W, padx=4, pady=(4, 2)
        )
        marco_habitos = ttk.Frame(right, style="Gym.TFrame")
        marco_habitos.pack(fill="x", padx=2)
        fila = 0
        for clave, etiqueta in SECCION_NOPATOLOGICOS_HABITOS:
            opciones = HABITOS_OPCIONES[clave]
            ttk.Label(
                marco_habitos, text=ETIQUETA_HABITOS[clave], style="Gym.TLabel"
            ).grid(row=fila, column=0, sticky="e", padx=4, pady=3)
            var = tk.StringVar()
            ttk.Combobox(
                marco_habitos, textvariable=var, values=opciones,
                state="normal", style="Gym.TCombobox", width=22,
            ).grid(row=fila, column=1, sticky="we", padx=4, pady=3)
            self.habitos[clave] = var
            fila += 1
        marco_habitos.columnconfigure(1, weight=1)

        # --- Campos de texto ---
        for clave, etiqueta, alto in CAMPOS_NOPATOLOGICOS_TEXTO:
            self._crear_area_texto(right, clave, etiqueta, alto)

    def _crear_panel_evaluacion(self, paned):
        """Panel de valoración para el ejercicio: selección múltiple
        de condiciones médicas y banderas rojas + historial de
        lesiones."""
        panel = ttk.LabelFrame(
            paned, text="EVALUACIÓN PARA EL EJERCICIO", padding=5
        )
        paned.add(panel, weight=1)
        ttk.Label(
            panel,
            text="Marca las opciones que apliquen al paciente",
            style="Estado.TLabel", font=("Segoe UI", 8),
        ).pack(anchor=tk.W, padx=4, pady=(0, 4))
        for clave, etiqueta in SECCION_EVALUACION_SELECCION:
            ttk.Label(
                panel, text=f"{etiqueta}:", style="Gym.TLabel"
            ).pack(anchor=tk.W, padx=4, pady=(6, 2))
            marco = ttk.Frame(panel, style="Gym.TFrame")
            marco.pack(fill="x", padx=2)
            self.selecciones[clave] = {}
            for i, opcion in enumerate(OPCIONES_SELECCION[clave]):
                var = tk.BooleanVar(value=False)
                tk.Checkbutton(
                    marco, text=opcion, variable=var,
                    bg=GRIS_OSCURO, fg=BLANCO, selectcolor=GRIS,
                    activebackground=GRIS_OSCURO, activeforeground=NEON,
                    font=("Segoe UI", 8),
                ).grid(row=i // 2, column=i % 2, sticky="w", padx=2, pady=1)
                self.selecciones[clave][opcion] = var
        for clave, etiqueta in SECCION_EVALUACION_TEXTO:
            self._crear_area_texto(panel, clave, etiqueta, 5)

    def _crear_panel_estilo(self, paned):
        """Panel de estilo de vida: ocupación, horario, lugar de
        entrenamiento y ejercicios que le gustan o no al paciente."""
        panel = ttk.LabelFrame(
            paned, text="ESTILO DE VIDA", padding=5
        )
        paned.add(panel, weight=1)
        ttk.Label(
            panel,
            text="Contexto para armar el plan de entrenamiento",
            style="Estado.TLabel", font=("Segoe UI", 8),
        ).pack(anchor=tk.W, padx=4, pady=(0, 4))

        # --- Desplegable: lugar de entrenamiento (editable) ---
        for clave, etiqueta in SECCION_ESTILO_SELECCION:
            ttk.Label(
                panel, text=f"{etiqueta}:", style="Gym.TLabel"
            ).pack(anchor=tk.W, padx=4, pady=(4, 2))
            marco = ttk.Frame(panel, style="Gym.TFrame")
            marco.pack(fill="x", padx=2)
            var = tk.StringVar()
            ttk.Combobox(
                marco, textvariable=var,
                values=OPCIONES_ESTILO[clave],
                state="normal", style="Gym.TCombobox", width=24,
            ).pack(fill="x", padx=4)
            self.desplegables[clave] = var

        # --- Campos de texto (con dictado por voz) ---
        ALTOS_ESTILO = {
            "estilo_ocupacion": 3,
            "estilo_horario": 3,
            "estilo_ejercicios_gustan": 4,
            "estilo_ejercicios_no_gustan": 4,
        }
        for clave, etiqueta in SECCION_ESTILO_TEXTO:
            self._crear_area_texto(
                panel, clave, etiqueta, ALTOS_ESTILO.get(clave, 3)
            )

    def _crear_area_texto(self, parent, clave, etiqueta, alto):
        marco = ttk.Frame(parent, style="Gym.TFrame")
        marco.pack(fill="both", expand=True, padx=2, pady=3)
        encabezado = ttk.Frame(marco, style="Gym.TFrame")
        encabezado.pack(fill="x", pady=(0, 2))
        ttk.Label(encabezado, text=f"{etiqueta}:", style="Gym.TLabel").pack(
            side=tk.LEFT
        )
        boton_voz = tk.Button(
            encabezado, text="🎙 DICTAR",
            command=lambda: self._dictar_campo(clave, boton_voz),
            font=("Segoe UI", 7, "bold"), fg=NEGRO, bg=NEON,
            activebackground=NARANJA, relief="flat", padx=5,
            cursor="hand2", borderwidth=0,
        )
        boton_voz.pack(side=tk.RIGHT)
        texto = tk.Text(
            marco, height=alto, wrap=tk.WORD, bg=GRIS_OSCURO, fg=BLANCO,
            insertbackground=NEON, relief="flat", padx=6, pady=4,
            font=("Segoe UI", 9),
        )
        texto.pack(fill="both", expand=True)
        self.textos[clave] = texto

    # ------------------------------------------------------------------
    # Datos
    # ------------------------------------------------------------------
    def _dictar_campo(self, clave, boton):
        """Dicta por voz y añade el texto al área indicada."""
        destino = self.textos[clave]

        def recibir(texto, error):
            boton.configure(text="🎙 DICTAR", state="normal")
            if error:
                messagebox.showwarning("Voz", error)
                return
            if texto:
                actual = destino.get("1.0", tk.END).rstrip()
                destino.insert("end", (" " if actual else "") + texto)

        ok, mensaje = voz.dictar(recibir, parent=destino)
        if not ok:
            messagebox.showwarning("Voz", mensaje)
            return
        boton.configure(text="🎙 ESCUCHANDO...", state="disabled")

    def _leer(self):
        datos = {}
        for clave, texto in self.textos.items():
            datos[clave] = texto.get("1.0", tk.END).strip()
        for clave, var in self.habitos.items():
            datos[clave] = var.get().strip()
        for clave, var in self.desplegables.items():
            datos[clave] = var.get().strip()
        for clave, vars_op in self.selecciones.items():
            datos[clave] = ", ".join(
                opcion for opcion, var in vars_op.items() if var.get()
            )
        return datos

    def _escribir(self, datos):
        for clave, texto in self.textos.items():
            texto.delete("1.0", tk.END)
            valor = datos.get(clave) or ""
            if valor:
                texto.insert("1.0", valor)
        for clave, var in self.habitos.items():
            var.set(datos.get(clave) or "")
        for clave, var in self.desplegables.items():
            var.set(datos.get(clave) or "")
        for clave, vars_op in self.selecciones.items():
            elegidas = [
                v.strip() for v in (datos.get(clave) or "").split(",")
                if v.strip()
            ]
            for opcion, var in vars_op.items():
                var.set(opcion in elegidas)

    # ------------------------------------------------------------------
    # Persistencia
    # ------------------------------------------------------------------
    def _estado(self):
        """Formulario completo como texto comparable (para la foto)."""
        return cambios.estado_texto(self._leer())

    def cambios_pendientes(self):
        """Cambios escritos y sin guardar (para la pregunta al cerrar)."""
        if not cambios.hay_cambios(self._foto, self._estado()):
            return []
        return [cambios.Pendiente(
            "Antecedentes", self.guardar_cambios,
            "formulario con cambios",
            puede=lambda: cambios.motivo_sin_paciente(
                self, self.paciente_id),
        )]

    def guardar_cambios(self):
        """Escribe el formulario en la BD, sin avisos: lo que hace
        GUARDAR. Devuelve (True, confirmación) o (False, motivo)."""
        if self.paciente_id is None:
            return False, cambios.SIN_PACIENTE
        try:
            database.guardar_antecedentes(self.paciente_id, self._leer())
        except Exception as error:
            return False, f"No se pudo guardar:\n{error}"
        self._foto = self._estado()
        return True, (
            "Antecedentes patológicos y no patológicos guardados."
        )

    def guardar(self):
        if self.paciente_id is None:
            messagebox.showwarning(
                "Antecedentes", "Selecciona un paciente antes de guardar."
            )
            return
        ok, texto = self.guardar_cambios()
        if not ok:
            messagebox.showerror("Antecedentes", texto)
            return
        messagebox.showinfo("Antecedentes", texto)

    def editar(self):
        """Trae de la BD los antecedentes guardados del paciente activo
        y los deja en el formulario para modificarlos."""
        if self.paciente_id is None:
            messagebox.showwarning(
                "Antecedentes", "Selecciona un paciente antes de editar."
            )
            return
        registro = database.get_antecedentes(self.paciente_id) or {}
        self._escribir(registro)
        self._foto = self._estado()
        self.lbl_estado.configure(
            text=f"Editando antecedentes del paciente {self.paciente_id}"
        )
        messagebox.showinfo(
            "Antecedentes",
            "Antecedentes guardados del paciente cargados en el formulario: "
            "modifica lo que necesites y pulsa GUARDAR.",
        )

    def cargar(self, paciente_id):
        self.paciente_id = paciente_id
        registro = database.get_antecedentes(paciente_id) or {}
        self._escribir(registro)
        self._foto = self._estado()
        self.lbl_estado.configure(text=f"Antecedentes de paciente {paciente_id}")

    def imprimir(self, guardar=False):
        """Genera el PDF de la historia de antecedentes y lo abre. Con
        guardar=True (botón GUARDAR PDF) se escribe donde elija el
        usuario."""
        if self.paciente_id is None:
            messagebox.showwarning(
                "Antecedentes", "Selecciona un paciente antes de imprimir."
            )
            return

        paciente = database.obtener_paciente(self.paciente_id) or {}
        nombre = paciente.get("nombre") or f"paciente_{self.paciente_id}"
        ruta = destino_reporte(
            antecedentes_print.ruta_temporal_pdf(nombre), guardar
        )
        if not ruta:
            return
        try:
            antecedentes_print.generar_pdf_antecedentes(
                ruta, paciente, self._leer()
            )
        except Exception as error:
            messagebox.showerror(
                "Imprimir", f"No se pudo generar el reporte:\n{error}"
            )
            return

        try:
            antecedentes_print.abrir_para_imprimir(ruta)
        except Exception as error:
            messagebox.showerror(
                "Imprimir",
                f"Se generó el PDF en:\n{ruta}\n\n"
                f"No se pudo abrir automáticamente: {error}",
            )
            return

        messagebox.showinfo(
            "Guardar PDF" if guardar else "Imprimir",
            f"{'PDF guardado' if guardar else 'Reporte generado'}:\n"
            f"{ruta}\n\n"
            "Incluye membrete, datos del paciente y fecha de impresión.",
        )

    def limpiar(self):
        self._escribir({})
        self._foto = self._estado()
        self.lbl_estado.configure(text="Antecedentes: sin paciente seleccionado")

    def desvincular(self):
        self.paciente_id = None
        self.limpiar()
