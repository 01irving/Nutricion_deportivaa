import json
import math
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import database
import smae_loader
import voz
import cambios
from version import VERSION
from r24h_tab import R24hTab
from formulas_tab import FormulasTab
from intercambiables_tab import IntercambiablesTab
from recomendaciones_tab import RecomendacionesTab
from equivalentes_tab import EquivalesTab
from menu_tab import MenusTab
from suplementos_tab import SuplementosTab
from antecedentes_tab import AntecedentesTab
from componentes5_tab import Componentes5Tab
from rutinas_tab import RutinasTab

ETIQUETAS = [
    ("deporte", "Deporte"),
    ("fecha", "Fecha"),
    ("nombre", "Nombre"),
    ("dob", "DOB"),
    ("fecha_nacimiento", "Fecha de nacimiento"),
    ("direccion", "Dirección"),
    ("genero", "Género"),
    ("peso", "Peso (kg)"),
    ("talla", "Talla (cm)"),
    ("telefono", "Teléfono"),
    ("email", "Email"),
    ("facebook", "Facebook"),
    ("gimnasio", "Gimnasio"),
    ("coach", "Coach"),
    ("proposito", "Propósito"),
]

ETIQUETAS_ANTROPOMETRIA = [
    ("fecha", "Fecha"),
    ("peso", "Peso"),
    ("altura", "Altura"),
    ("imc", "IMC"),
    ("grasa", "% Grasa"),
    ("grasa_abdominal_kg", "Grasa abdominal (kg)"),
    ("masa_muscular", "% Masa muscular"),
    ("metabolismo_basal", "Metabolismo basal (kcal)"),
    ("edad_metabolica", "Edad metabólica"),
]

ISAK_ENCABEZADO = [
    ("evaluador", "Nombre del evaluador"),
    ("id_paciente", "ID del paciente"),
    ("hora", "Hora (HH:MM)"),
    ("fecha_eval", "Fecha (dd/mm/aaaa)"),
    ("comentarios", "Comentarios"),
]

ISAK_ESTRUCTURA = [
    (
        "Básicos",
        [
            ("masa_corporal", "Masa Corporal"),
            ("estatura", "Estatura"),
            ("talla_sentado", "Talla sentado"),
            ("envergadura", "Envergadura"),
        ],
    ),
    (
        "Panículos",
        [
            ("triceps", "Tríceps"),
            ("subescapular", "Subescapular"),
            ("biceps", "Bíceps"),
            ("cresta_iliaca", "Cresta Ilíaca"),
            ("supraespinal", "Supraespinal"),
            ("abdominal", "Abdominal"),
            ("muslo_anterior", "Muslo anterior"),
            ("pierna_medial", "Pierna medial"),
        ],
    ),
    (
        "Circunferencias",
        [
            ("cabeza", "Cabeza"),
            ("cuello", "Cuello"),
            ("brazo_relajado", "Brazo relajado"),
            ("brazo_flexionado", "Brazo flex. & en contracción"),
            ("antebrazo", "Antebrazo (máximo)"),
            ("muneca", "Muñeca (estiloideo distal)"),
            ("torax_mesoesternal", "Tórax (mesoesternal)"),
            ("cintura", "Cintura (mínima)"),
            ("caderas", "Caderas (máxima)"),
            ("muslo_1cm_gluteo", "Muslo (1 cm glúteo)"),
            ("muslo_medio", "Muslo medio"),
            ("pierna_maximo", "Pierna (máximo)"),
            ("tobillo", "Tobillo (mínimo)"),
        ],
    ),
    (
        "Longitudes",
        [
            ("acromiale_radiale", "Acromiale-radiale"),
            ("radiale_stylion", "Radiale-stylion"),
            ("midstylion_dactylion", "Midstylion-dactylion"),
            ("altura_ilioespinal", "Altura ilioespinal"),
            ("altura_trocanterea", "Altura trocantérea"),
            ("trochanterion_tibiale", "Trochanterion-tibiale laterale"),
            ("altura_tibial_lateral", "Altura tibial lateral"),
            ("tibiale_medial_sphyrion", "Tibiale mediale-sphyrion tibiale"),
        ],
    ),
    (
        "Diámetros",
        [
            ("biacromial", "Biacromial"),
            ("abdominal_ap_sagital", "Abdominal A-P (sagital)"),
            ("biiliocrestal", "Biiliocrestal"),
            ("longitud_pie", "Longitud de pié"),
            ("torax_transverso", "Tórax transverso"),
            ("torax_ap", "Tórax A-P"),
            ("humero", "Húmero"),
            ("biestiloideo", "Biestiloideo"),
            ("femur", "Fémur"),
        ],
    ),
]


SOMATOTIPO_CAMPOS = [
    ("peso", "Peso (kg)"),
    ("estatura", "Estatura (cm)"),
    ("triceps", "Tríceps (mm)"),
    ("subescapular", "Subescapular (mm)"),
    ("supraespinal", "Supraespinal (mm)"),
    ("pierna_medial", "Pierna medial (mm)"),
    ("humero", "Húmero (cm)"),
    ("femur", "Fémur (cm)"),
    ("brazo_flexionado", "Brazo flex. tensado (cm)"),
    ("pierna_maximo", "Pierna máximo (cm)"),
]

SOMATOTIPO_ISAK = {
    "peso": "masa_corporal",
    "estatura": "estatura",
    "triceps": "triceps",
    "subescapular": "subescapular",
    "supraespinal": "supraespinal",
    "pierna_medial": "pierna_medial",
    "humero": "humero",
    "femur": "femur",
    "brazo_flexionado": "brazo_flexionado",
    "pierna_maximo": "pierna_maximo",
}

ISAK_PLIEGUES = {
    "triceps",
    "subescapular",
    "supraespinal",
    "pierna_medial",
}
ISAK_TOLERANCIA_PLIEGUES = 0.05
ISAK_TOLERANCIA_OTROS = 0.01


NEGRO = "#121212"
GRIS_OSCURO = "#1E1E1E"
GRIS = "#2C2C2C"
NEON = "#C6FF00"
NARANJA = "#FF6D00"
BLANCO = "#F5F5F5"
GRIS_TEXTO = "#B0B0B0"


class NotebookDosFilas(tk.Frame):
    """Contenedor de pestañas con la barra repartida en dos filas.

    ttk.Notebook solo acomoda las pestañas en una fila y con muchas se
    salen de la pantalla; esta clase imita la API que usa la app
    (add, select con y sin argumento y el evento virtual
    <<NotebookTabChanged>>) repartiendo las pestañas en dos filas.
    """

    def __init__(self, master, **kwargs):
        kwargs.setdefault("bg", NEGRO)
        super().__init__(master, **kwargs)
        self._pestanas = []  # [marco, boton, texto]
        self._actual = None

        self._barra = tk.Frame(self, bg=NEGRO)
        self._barra.pack(fill="x")
        self._cuerpo = tk.Frame(self, bg=GRIS_OSCURO)
        self._cuerpo.pack(fill="both", expand=True)
        self._cuerpo.rowconfigure(0, weight=1)
        self._cuerpo.columnconfigure(0, weight=1)

    def add(self, hijo, text="", **_extra):
        boton = tk.Label(
            self._barra,
            text=text,
            bg=GRIS,
            fg=GRIS_TEXTO,
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=6,
            cursor="hand2",
        )
        boton.bind("<Button-1>", lambda _e, m=hijo: self.select(m))
        self._pestanas.append([hijo, boton, text])
        self._recolocar()
        hijo.grid(in_=self._cuerpo, row=0, column=0, sticky="nsew")
        if self._actual is None:
            self.select(hijo)
        else:
            hijo.grid_remove()

    def _recolocar(self):
        """Reparte las pestañas en dos filas lo más parejo posible."""
        total = len(self._pestanas)
        mitad = (total + 1) // 2
        columnas = max(mitad, total - mitad)
        for _marco, boton, _texto in self._pestanas:
            boton.grid_forget()
        for c in range(columnas):
            self._barra.columnconfigure(c, weight=1, uniform="pestanas")
        for i, (_marco, boton, _texto) in enumerate(self._pestanas):
            if i < mitad:
                fila, columna = 0, i
            else:
                # desplaza la segunda fila para que quede centrada
                fila = 1
                columna = i - mitad + (columnas - (total - mitad)) // 2
            # sticky="ew": cada pestaña llena su columna (todas iguales)
            boton.grid(row=fila, column=columna, sticky="ew",
                       padx=2, pady=(2, 1))

    def select(self, hijo=None):
        """Sin argumento devuelve la ruta de la pestaña activa (como
        ttk.Notebook); con argumento (marco o ruta textual) cambia la
        pestaña activa y lanza <<NotebookTabChanged>>.
        """
        if hijo is None:
            return str(self._actual) if self._actual is not None else ""
        destino = None
        for marco, _boton, _texto in self._pestanas:
            if marco is hijo or str(marco) == str(hijo):
                destino = marco
                break
        if destino is None:
            return ""
        if self._actual is not None and self._actual is not destino:
            self._actual.grid_remove()
        self._actual = destino
        for marco, boton, _texto in self._pestanas:
            activo = marco is destino
            boton.configure(
                bg=NEON if activo else GRIS,
                fg=NEGRO if activo else GRIS_TEXTO,
            )
        destino.grid()
        self.event_generate("<<NotebookTabChanged>>")
        return str(destino)


class DialogoAccion(tk.Toplevel):
    def __init__(self, parent, paciente):
        super().__init__(parent)
        self.title("Paciente seleccionado")
        self.configure(bg=NEGRO)
        self.geometry("380x180")
        self.transient(parent)
        self.grab_set()

        self.accion = None

        etiqueta = (
            f"{paciente.get('codigo') or ''} — {paciente.get('nombre') or ''}"
        )
        ttk.Label(
            self, text=etiqueta, style="Estado.TLabel"
        ).pack(anchor="w", padx=16, pady=(16, 4))
        ttk.Label(
            self,
            text="¿Qué deseas hacer con este paciente?",
            style="Gym.TLabel",
        ).pack(anchor="w", padx=16, pady=(0, 12))

        barra = ttk.Frame(self, style="Gym.TFrame")
        barra.pack(fill="x", padx=16)

        def boton(texto, accion, primario):
            return tk.Button(
                barra,
                text=texto,
                command=lambda: self._elegir(accion),
                font=("Impact", 12),
                fg=NEGRO if primario else NEON,
                bg=NEON if primario else GRIS,
                activebackground=NARANJA,
                activeforeground=BLANCO,
                relief="flat",
                padx=14,
                pady=6,
                cursor="hand2",
            )

        boton("EDICIÓN", "edicion", True).pack(side="left")
        boton("SEGUIMIENTO", "seguimiento", False).pack(side="left", padx=8)
        boton("CANCELAR", None, False).pack(side="left")

    def _elegir(self, accion):
        self.accion = accion
        self.destroy()


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Nutrición Deportiva")
        ancho_ventana = 960
        alto_trabajo = self.winfo_screenheight()
        try:  # alto util de Windows, descontando la barra de tareas
            import ctypes
            from ctypes import wintypes

            area = wintypes.RECT()
            if ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(area), 0):
                alto_trabajo = area.bottom - area.top
        except Exception:
            pass
        alto_ventana = min(800, alto_trabajo - 46)
        x = max(0, (self.winfo_screenwidth() - ancho_ventana) // 2)
        y = 20 if alto_ventana >= 800 else 0
        self.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")
        self.minsize(880, 600)
        self.configure(bg=NEGRO)

        self.configurar_tema()

        database.init_db()
        self._actualizar_titulo()
        self._cargar_smae()

        self.id_paciente = None
        self.id_paciente_antro = None

        self._logo_membrete = None
        self._crear_membrete()

        self.notebook = NotebookDosFilas(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=(6, 8))

        self.entries = {}
        self.entries_antro = {}

        marco_paciente = self.crear_formulario(
            self.notebook,
            "  💪 Paciente  ",
            ETIQUETAS,
            [
                ("NUEVO PACIENTE", self.nuevo_paciente),
                ("GUARDAR PACIENTE", self.guardar),
                ("🎙 DICTAR", self._dictar_foco),
            ],
            self.entries,
        )

        self.lbl_estado = ttk.Label(
            marco_paciente,
            text="Nuevo paciente (sin guardar)",
            style="Estado.TLabel",
        )
        self.lbl_estado.grid(
            row=3, column=0, columnspan=2, sticky="w", padx=8, pady=(0, 6)
        )

        ttk.Label(
            marco_paciente,
            text="PACIENTES GUARDADOS",
            style="Estado.TLabel",
        ).grid(row=4, column=0, columnspan=2, sticky="w", padx=8, pady=(6, 2))

        contenedor_tabla = ttk.Frame(marco_paciente, style="Gym.TFrame")
        contenedor_tabla.grid(
            row=5, column=0, columnspan=2, sticky="nsew", padx=8, pady=(0, 6)
        )
        self.tabla_pacientes = ttk.Treeview(
            contenedor_tabla,
            columns=("codigo", "nombre", "deporte", "gimnasio", "fecha"),
            show="headings",
            style="Gym.Treeview",
            height=5,
        )
        for col, encabezado, ancho in (
            ("codigo", "Código", 90),
            ("nombre", "Nombre", 200),
            ("deporte", "Deporte", 140),
            ("gimnasio", "Gimnasio", 140),
            ("fecha", "Fecha", 100),
        ):
            self.tabla_pacientes.heading(col, text=encabezado)
            self.tabla_pacientes.column(col, width=ancho, anchor="w")

        scroll_pac = ttk.Scrollbar(
            contenedor_tabla,
            orient="vertical",
            command=self.tabla_pacientes.yview,
        )
        self.tabla_pacientes.configure(yscrollcommand=scroll_pac.set)
        self.tabla_pacientes.pack(side="left", fill="both", expand=True)
        scroll_pac.pack(side="right", fill="y")
        self.tabla_pacientes.bind(
            "<Double-1>", self._seleccionar_de_tabla
        )

        tk.Button(
            marco_paciente,
            text="ABRIR SELECCIONADO",
            command=self._seleccionar_de_tabla,
            font=("Impact", 12),
            fg=NEON,
            bg=GRIS,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=16,
            pady=4,
            cursor="hand2",
        ).grid(row=6, column=0, columnspan=2, sticky="w", padx=8, pady=(0, 6))

        marco_paciente.rowconfigure(5, weight=1)
        self.refrescar_tabla_pacientes()
        # foto de la ficha vacía: lo que se aparte de aquí son datos del
        # paciente sin guardar (ver _cambios_pendientes)
        self._foto_ficha = self._estado_ficha()

        # La pestaña Antecedentes va inmediatamente después de Paciente.
        self.tab_antecedentes = AntecedentesTab(self)
        self.tab_antecedentes.create(self.notebook)

        marco_antro = self.crear_formulario(
            self.notebook,
            "  📏 Antropometría  ",
            ETIQUETAS_ANTROPOMETRIA,
            [("GUARDAR IMPEDANCIA", self.guardar_impedancia)],
            self.entries_antro,
        )
        self.marco_antro = marco_antro

        self.lbl_antro = ttk.Label(
            marco_antro,
            text="Seguimiento: sin paciente seleccionado",
            style="Estado.TLabel",
        )
        self.lbl_antro.grid(
            row=3, column=0, columnspan=2, sticky="w", padx=8, pady=(0, 6)
        )

        self.entries_isak = {}
        self._crear_panel_isak(marco_antro)
        # Lo que se escribe en la impedancia o en el perfil ISAK es del
        # paciente que está activo en ese momento: se apunta al escribir
        # para que, si luego se cambia de paciente sin guardar, no se le
        # guarde a otro.
        self._dueno_impedancia = None
        self._dueno_isak = None
        self._entradas_impedancia = set(self.entries_antro.values())
        self._entradas_isak = {
            entry for clave, entry in self.entries_isak.items()
            if clave != "id_paciente"
        }
        for entry in self._entradas_impedancia | self._entradas_isak:
            entry.bind(
                "<KeyRelease>",
                lambda _e, w=entry: self._apuntar_dueno(w),
                add="+",
            )

        self._crear_tab_somatotipo()

        self.tab_componentes = Componentes5Tab(self)
        self.tab_componentes.create(self.notebook)

        self.tab_r24h = R24hTab(self)
        self.tab_r24h.create(self.notebook)

        self.tab_formulas = FormulasTab(self)
        self.tab_formulas.create(self.notebook)

        self.tab_equivalentes = EquivalesTab(self)
        self.tab_equivalentes.create(self.notebook)

        self.tab_menus = MenusTab(self)
        self.tab_menus.create(self.notebook)

        self.tab_intercamb = IntercambiablesTab(self)
        self.tab_intercamb.create(self.notebook)
        self.tab_recom = RecomendacionesTab(self)
        self.tab_recom.create(self.notebook)

        self.tab_rutinas = RutinasTab(self)
        self.tab_rutinas.create(self.notebook)

        self.tab_suplementos = SuplementosTab(self)
        self.tab_suplementos.create(self.notebook)

        self.notebook.bind("<<NotebookTabChanged>>", self._on_tab_changed)

        self._configurar_autocompletado()

        # la ✕ de la ventana pregunta antes de perder cambios sin guardar
        self.protocol("WM_DELETE_WINDOW", self._al_cerrar)

    # ------------------------------------------------------------------
    # Cierre con cambios sin guardar
    # ------------------------------------------------------------------
    def _al_cerrar(self):
        """Botón ✕ de la ventana. Sin cambios pendientes cierra; con ellos
        pregunta: SÍ guarda la lista entera y cierra, NO cierra sin
        guardar. Si algo no se pudo guardar la app sigue abierta."""
        try:
            pendientes = self._cambios_pendientes()
            if not pendientes:
                self.destroy()
                return
            respuesta = cambios.preguntar(self, pendientes)
            if respuesta is None:
                return
            if respuesta == "descartar":
                self.destroy()
                return
            sin_guardar = cambios.guardar_todo(pendientes)
            if sin_guardar:
                messagebox.showwarning(
                    "Cambios sin guardar",
                    "La aplicación NO se cerró. Falta por guardar:\n\n"
                    "• " + "\n• ".join(sin_guardar)
                    + "\n\nResuélvelo en esa pestaña y vuelve a cerrar, o "
                      "responde NO en la pregunta para salir sin guardar.",
                    parent=self,
                )
                return
            self.destroy()
        except Exception as error:
            # ni la revisión ni la pregunta pueden dejar la app sin poder
            # cerrarse: se avisa y el usuario decide
            if messagebox.askyesno(
                "Cambios sin guardar",
                "No se pudo terminar de revisar los cambios:\n"
                f"{error}\n\n¿Cerrar la aplicación de todas formas?",
                parent=self,
            ):
                self.destroy()

    def _cambios_pendientes(self):
        """Cambios sin guardar de todas las pestañas: los formularios de
        esta ventana (ficha, impedancia, ISAK) y después cada pestaña que
        guarde con botón. La ficha va primero: si es un paciente nuevo,
        los demás cambios sin paciente se guardan bajo él."""
        pendientes = self._cambios_formularios()
        for tab in (
            self.tab_antecedentes,
            self.tab_equivalentes,
            self.tab_menus,
            self.tab_suplementos,
            self.tab_rutinas,
        ):
            metodo = getattr(tab, "cambios_pendientes", None)
            if not callable(metodo):
                continue
            try:
                pendientes.extend(metodo() or [])
            except Exception as error:
                # sin poder revisar la pestaña no se cierra en silencio:
                # se avisa y el autor decide (NO en la pregunta cierra)
                pendientes.append(cambios.Pendiente(
                    type(tab).__name__, None, "no se pudo revisar la pestaña",
                    bloqueo=f"error al revisarla: {error}",
                ))
        return pendientes

    def _cambios_formularios(self):
        """Cambios sin guardar de la ficha del paciente, de la impedancia y
        del perfil ISAK (los tres formularios viven en esta ventana)."""
        pendientes = []
        estado = self._estado_ficha()
        if estado != self._foto_ficha:
            detalle = (
                "ficha de paciente nuevo" if self.id_paciente is None
                else f"datos de la ficha de {estado['nombre']}"
            )
            if self.id_paciente is None and estado["nombre"]:
                detalle += f" «{estado['nombre']}»"
            pendientes.append(cambios.Pendiente(
                "Paciente", lambda: self._guardar_ficha(al_cerrar=True),
                detalle, puede=self._puede_guardar_ficha,
            ))
        if any(self._leer(self.entries_antro).values()):
            pendientes.append(cambios.Pendiente(
                "Antropometría",
                lambda: self._guardar_impedancia(self._paciente_impedancia()),
                self.detalle_con_paciente(
                    "impedancia sin guardar", self._paciente_impedancia()),
                puede=self._puede_guardar_impedancia,
            ))
        if any(self._get_isak().values()):
            pendientes.append(cambios.Pendiente(
                "Antropometría",
                lambda: self._guardar_isak(self._paciente_isak()),
                self.detalle_con_paciente(
                    "perfil ISAK sin guardar", self._paciente_isak()),
                puede=self._puede_guardar_isak,
            ))
        return pendientes

    def detalle_con_paciente(self, detalle, paciente_id):
        """El texto del cambio, nombrando al paciente si no es el activo
        (las pestañas llegan aquí por cambios.detalle_con_paciente)."""
        if paciente_id != self.id_paciente_antro:
            try:
                paciente = database.obtener_paciente(paciente_id) or {}
            except Exception:
                paciente = {}
            nombre = paciente.get("nombre") or ""
            if paciente.get("codigo") or nombre:
                return (f"{detalle} (paciente "
                        f"{paciente.get('codigo') or ''} — {nombre})")
        return detalle

    def motivo_sin_paciente(self, _paciente_id):
        """'' si un cambio de una pestaña que no tiene paciente puede
        guardarse igual; si no, el motivo. Solo puede cuando en la ficha
        hay un paciente NUEVO a punto de guardarse: la ficha va primero y
        el cambio queda bajo ese paciente."""
        if (
            self.id_paciente is None
            and self.entries["nombre"].get().strip()
            and self._estado_ficha() != self._foto_ficha
        ):
            return ""
        return cambios.SIN_PACIENTE

    def _estado_ficha(self):
        return self._leer(self.entries)

    def _ficha_sin_cambios_de_nombre(self):
        """Toma la foto de la ficha si lo único que se apartó del último
        cargado o guardado es el NOMBRE. El campo Nombre sirve también
        para BUSCAR un paciente (al escribir salen las sugerencias), y al
        abrir uno existente en SEGUIMIENTO la app no recarga la ficha y
        escribe ahí su nombre: eso no es un paciente nuevo sin guardar.
        Si algo más cambió, el cambio sigue pendiente."""
        foto = self._foto_ficha
        if foto is None:
            return
        actual = self._estado_ficha()
        if all(actual[clave] == foto.get(clave)
               for clave in actual if clave != "nombre"):
            self._foto_ficha = actual

    def _puede_guardar_ficha(self):
        if self.entries["nombre"].get().strip():
            return ""
        return "falta el nombre del paciente"

    def _paciente_impedancia(self):
        return self._dueno_impedancia or self.id_paciente_antro

    def _paciente_isak(self):
        return self._dueno_isak or self.id_paciente_antro

    def _get_isak(self):
        """Valores del perfil ISAK, sin el código (lo escribe la app)."""
        return {
            clave: entry.get().strip()
            for clave, entry in self.entries_isak.items()
            if clave != "id_paciente"
        }

    def _puede_guardar_impedancia(self):
        if cambios.motivo_sin_paciente(self, self._paciente_impedancia()):
            return cambios.SIN_PACIENTE
        if not self.entries_antro["fecha"].get().strip():
            return "falta la fecha de la impedancia"
        return ""

    def _puede_guardar_isak(self):
        return cambios.motivo_sin_paciente(self, self._paciente_isak())

    def _apuntar_dueno(self, widget):
        """Al escribir en la impedancia o el perfil ISAK: el paciente
        activo en ese momento es el dueño de lo escrito."""
        if widget in self._entradas_impedancia:
            self._dueno_impedancia = self.id_paciente_antro
        elif widget in self._entradas_isak:
            self._dueno_isak = self.id_paciente_antro

    def _on_tab_changed(self, event=None):
        seleccionado = self.notebook.select()
        if seleccionado == str(self.tab_equivalentes.marco_canvas):
            self.tab_equivalentes.tomar_de_formulas(silencioso=True)
        if seleccionado == str(self.tab_formulas._pestana):
            self.tab_formulas.refrescar()
        if seleccionado == str(self.tab_intercamb._pestana):
            self.tab_intercamb.refrescar()
        if seleccionado == str(self.tab_recom._pestana):
            self.tab_recom.refrescar()
        if seleccionado == str(self.tab_menus.marco):
            self.tab_menus.sincronizar_distribucion()
        if seleccionado == str(self.tab_suplementos.marco):
            self.tab_suplementos.refrescar_estado()
        if seleccionado == str(self.tab_componentes.marco):
            self.tab_componentes.refrescar_estado()
        if hasattr(self, "tab_rutinas") and hasattr(self.tab_rutinas, "refrescar_estado"):
            self.tab_rutinas.refrescar_estado()

    def _cargar_smae(self):
        if database.contar_smae_alimentos() > 0:
            return
        try:
            smae_loader.importar_smae()
        except Exception as error:
            messagebox.showwarning(
                "SMAE",
                "No se pudo importar SMAE-5.xlsx:\n" f"{error}",
            )

    def crear_formulario(
        self, notebook, titulo_tab, campos, botones, destino
    ):
        marco_tab = ttk.Frame(notebook, style="Gym.TFrame")
        notebook.add(marco_tab, text=titulo_tab)

        titulo = tk.Label(
            marco_tab,
            text="NUTRICIÓN DEPORTIVA",
            font=("Impact", 15),
            fg=NEON,
            bg=GRIS_OSCURO,
        )
        titulo.grid(row=0, column=0, columnspan=2, sticky="we", pady=(2, 6))
        marco_tab.columnconfigure(0, weight=1, uniform="col")
        marco_tab.columnconfigure(1, weight=1, uniform="col")

        mitad = (len(campos) + 1) // 2
        grupos = [campos[:mitad], campos[mitad:]]

        for c, grupo in enumerate(grupos):
            marco = ttk.Frame(marco_tab, style="Gym.TFrame")
            marco.grid(row=1, column=c, sticky="nw", padx=(4, 0), pady=4)
            for fila, (clave, etiqueta) in enumerate(grupo):
                ttk.Label(
                    marco, text=f"{etiqueta}:", style="Gym.TLabel"
                ).grid(row=fila, column=0, sticky="e", padx=(4, 4), pady=3)
                entry = ttk.Entry(marco, width=28, style="Gym.TEntry")
                entry.grid(row=fila, column=1, sticky="w", padx=(0, 8), pady=3)
                destino[clave] = entry

        barra = ttk.Frame(marco_tab, style="Gym.TFrame")
        barra.grid(row=2, column=0, columnspan=2, sticky="w", padx=4, pady=8)

        for i, (texto, comando) in enumerate(botones):
            primario = i == 0
            tk.Button(
                barra,
                text=texto,
                command=comando,
                font=("Impact", 12),
                fg=NEGRO if primario else NEON,
                bg=NEON if primario else GRIS,
                activebackground=NARANJA,
                activeforeground=BLANCO,
                relief="flat",
                padx=16,
                pady=6,
                cursor="hand2",
            ).pack(side="left", padx=(0, 8))

        return marco_tab

    def _actualizar_titulo(self):
        """Título de la ventana con la versión y el nombre del profesional."""
        try:
            from impresion_utils import datos_profesional

            nombre = str(datos_profesional().get("nombre", "")).strip()
        except Exception:
            nombre = ""
        base = f"Nutrición Deportiva v{VERSION}"
        try:
            import licencia

            if licencia.en_prueba():
                restantes = licencia.dias_restantes_prueba()
                base += f" — PRUEBA ({restantes} día{'s' if restantes != 1 else ''})"
        except Exception:
            pass
        self.title(f"{base} — {nombre}" if nombre else base)

    def _crear_membrete(self):
        """Encabezado de la ventana: el mismo membrete de las impresiones."""
        try:
            from impresion_utils import datos_profesional, logo_bytes

            datos = datos_profesional()
            logo = logo_bytes()
        except Exception:
            from impresion_utils import DATOS_PREDETERMINADOS

            datos = dict(DATOS_PREDETERMINADOS)
            logo = None

        # Reconstruible: al personalizar se destruye y se vuelve a crear
        if getattr(self, "_marco_membrete", None) is not None:
            self._marco_membrete.destroy()

        marco = tk.Frame(self, bg=GRIS_OSCURO)
        marco.pack(fill="x", padx=10, pady=(4, 0))
        self._marco_membrete = marco

        if logo:
            try:
                import io

                from PIL import Image, ImageTk

                with Image.open(io.BytesIO(logo)) as imagen:
                    original = imagen.convert("RGBA")
                alto = 32
                ancho = max(1, int(original.width * alto / original.height))
                copia = original.resize((ancho, alto), Image.LANCZOS)
                self._logo_membrete = ImageTk.PhotoImage(copia)
                tk.Label(
                    marco, image=self._logo_membrete, bg=GRIS_OSCURO, bd=0
                ).pack(side="left", padx=(8, 10), pady=3)
            except Exception:
                self._logo_membrete = None

        tk.Label(
            marco,
            text=datos.get("nombre", ""),
            font=("Impact", 13),
            fg=BLANCO,
            bg=GRIS_OSCURO,
        ).pack(side="left", pady=3)

        contacto = "  ·  ".join(
            str(datos[clave])
            for clave in ("direccion", "telefono", "redes_sociales")
            if datos.get(clave)
        )
        tk.Label(
            marco,
            text=contacto,
            font=("Segoe UI", 8),
            fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
        ).pack(side="left", padx=10, pady=3)

        # minimizar la pantalla desde la propia interfaz (el autor lo
        # pide junto a PERSONALIZAR en el membrete)
        tk.Button(
            marco,
            text="— MINIMIZAR",
            command=self.iconify,
            font=("Segoe UI", 9, "bold"),
            fg=NEON,
            bg=GRIS,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=10,
            pady=2,
            cursor="hand2",
        ).pack(side="right", padx=(0, 6), pady=3)

        tk.Button(
            marco,
            text="⚙ PERSONALIZAR",
            command=self.abrir_personalizacion,
            font=("Segoe UI", 9, "bold"),
            fg=NEGRO,
            bg=NEON,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=10,
            pady=2,
            cursor="hand2",
        ).pack(side="right", padx=(0, 10), pady=3)

        tk.Label(
            marco,
            text="NUTRICIÓN DEPORTIVA",
            font=("Impact", 11),
            fg=NEON,
            bg=GRIS_OSCURO,
        ).pack(side="right", padx=10, pady=3)

        if getattr(self, "_linea_naranja", None) is not None:
            self._linea_naranja.destroy()
        self._linea_naranja = tk.Frame(self, bg=NARANJA, height=2)
        self._linea_naranja.pack(fill="x", padx=10, pady=(2, 0))

    def abrir_personalizacion(self):
        """Diálogo para personalizar nombre, dirección, redes y logo."""
        from impresion_utils import (
            datos_profesional,
            guardar_datos_profesional,
            guardar_logo,
            imagen_a_png,
            logo_bytes,
            quitar_logo,
        )

        datos = datos_profesional()
        dialogo = tk.Toplevel(self)
        dialogo.title("Personalización")
        dialogo.configure(bg=GRIS_OSCURO)
        dialogo.transient(self)
        dialogo.grab_set()
        dialogo.resizable(False, False)

        marco = tk.Frame(dialogo, bg=GRIS_OSCURO, padx=16, pady=14)
        marco.pack(fill="both", expand=True)

        tk.Label(
            marco, text="PERSONALIZACIÓN", font=("Impact", 14),
            fg=NEON, bg=GRIS_OSCURO,
        ).pack(anchor="w", pady=(0, 2))
        tk.Label(
            marco, text=f"Versión {VERSION}", font=("Segoe UI", 8),
            fg=GRIS_TEXTO, bg=GRIS_OSCURO,
        ).pack(anchor="w", pady=(0, 8))

        tk.Label(
            marco,
            text="Estos datos aparecen en el encabezado de la app y en los "
                 "PDF que imprimas. Se guardan en la base de datos.",
            font=("Segoe UI", 8),
            fg=GRIS_TEXTO,
            bg=GRIS_OSCURO,
            wraplength=460,
            justify="left",
        ).pack(anchor="w", pady=(0, 10))

        entradas = {}
        for clave, etiqueta in (
            ("nombre", "Nombre (profesional / negocio)"),
            ("direccion", "Dirección"),
            ("telefono", "Teléfono"),
            ("redes_sociales", "Redes sociales"),
        ):
            fila = tk.Frame(marco, bg=GRIS_OSCURO)
            fila.pack(fill="x", pady=3)
            tk.Label(
                fila, text=etiqueta + ":", width=28, anchor="e",
                fg=BLANCO, bg=GRIS_OSCURO, font=("Segoe UI", 9, "bold"),
            ).pack(side="left")
            entrada = tk.Entry(
                fila, width=44, bg=GRIS, fg=BLANCO,
                insertbackground=NEON, relief="flat",
            )
            entrada.pack(side="left", padx=(8, 0), ipady=3)
            entrada.insert(0, datos.get(clave, ""))
            entradas[clave] = entrada

        # --------------------------- logo ---------------------------
        pendiente = {"nuevo": None, "quitar": False}
        fila_logo = tk.Frame(marco, bg=GRIS_OSCURO)
        fila_logo.pack(fill="x", pady=(12, 2))
        tk.Label(
            fila_logo, text="Logo:", width=28, anchor="e",
            fg=BLANCO, bg=GRIS_OSCURO, font=("Segoe UI", 9, "bold"),
        ).pack(side="left")
        preview = tk.Label(fila_logo, bg=GRIS_OSCURO, fg=GRIS_TEXTO,
                           text="(sin logo)")
        preview.pack(side="left", padx=8)

        def mostrar_preview(png_bytes):
            from PIL import Image, ImageTk
            import io

            try:
                with Image.open(io.BytesIO(png_bytes)) as imagen:
                    copia = imagen.convert("RGBA")
                copia.thumbnail((110, 42))
                foto = ImageTk.PhotoImage(copia)
                preview.configure(image=foto, text="")
                preview.image = foto  # conservar referencia
            except Exception:
                pass

        actual = logo_bytes()
        if actual:
            mostrar_preview(actual)

        botones_logo = tk.Frame(marco, bg=GRIS_OSCURO)
        botones_logo.pack(fill="x")

        def elegir_logo():
            ruta = filedialog.askopenfilename(
                title="Elegir logo",
                filetypes=[
                    ("Imágenes", "*.png *.jpg *.jpeg *.gif *.bmp"),
                    ("Todos los archivos", "*.*"),
                ],
            )
            if not ruta:
                return
            try:
                pendiente["nuevo"] = imagen_a_png(ruta)
                pendiente["quitar"] = False
                mostrar_preview(pendiente["nuevo"])
            except Exception as error:
                messagebox.showerror(
                    "Logo", f"No se pudo abrir la imagen:\n{error}",
                    parent=dialogo,
                )

        def quitar():
            pendiente["nuevo"] = None
            pendiente["quitar"] = True
            preview.configure(image="", text="(sin logo)")

        for texto, comando in (("Elegir imagen…", elegir_logo),
                               ("Quitar logo", quitar)):
            tk.Button(
                botones_logo, text=texto, command=comando,
                font=("Segoe UI", 9, "bold"), fg=NEON, bg=GRIS,
                activebackground=NARANJA, activeforeground=BLANCO,
                relief="flat", padx=12, pady=3, cursor="hand2",
            ).pack(side="left", padx=(8, 0), pady=4)

        # -------------------- contraseña de acceso -------------------
        fila_acceso = tk.Frame(marco, bg=GRIS_OSCURO)
        fila_acceso.pack(fill="x", pady=(10, 0))
        tk.Label(
            fila_acceso, text="Contraseña de acceso:", width=28, anchor="e",
            fg=BLANCO, bg=GRIS_OSCURO, font=("Segoe UI", 9, "bold"),
        ).pack(side="left")

        def cambiar_contrasena():
            import acceso

            acceso.dialogo_cambiar(dialogo)

        tk.Button(
            fila_acceso, text="Cambiar…", command=cambiar_contrasena,
            font=("Segoe UI", 9, "bold"), fg=NEON, bg=GRIS,
            activebackground=NARANJA, activeforeground=BLANCO,
            relief="flat", padx=12, pady=3, cursor="hand2",
        ).pack(side="left", padx=(8, 0))

        # ------------------------- guardar --------------------------
        def guardar():
            guardar_datos_profesional(
                {clave: entrada.get() for clave, entrada in entradas.items()}
            )
            if pendiente["nuevo"] is not None:
                guardar_logo(pendiente["nuevo"])
            elif pendiente["quitar"]:
                quitar_logo()
            self._actualizar_titulo()
            self._crear_membrete()
            dialogo.destroy()

        barra = tk.Frame(marco, bg=GRIS_OSCURO)
        barra.pack(fill="x", pady=(14, 0))

        def boton(texto, comando, primario):
            tk.Button(
                barra, text=texto, command=comando,
                font=("Impact", 12),
                fg=NEGRO if primario else NEON,
                bg=NEON if primario else GRIS,
                activebackground=NARANJA,
                activeforeground=BLANCO,
                relief="flat", padx=16, pady=6, cursor="hand2",
            ).pack(side="left", padx=(0, 8))

        boton("GUARDAR", guardar, True)
        boton("CANCELAR", dialogo.destroy, False)

        dialogo.bind("<Return>", lambda _e: guardar())
        dialogo.bind("<Escape>", lambda _e: dialogo.destroy())

    def configurar_tema(self):
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(".", background=GRIS_OSCURO, foreground=BLANCO)
        style.configure("Gym.TFrame", background=GRIS_OSCURO)
        style.configure(
            "Gym.TLabel",
            background=GRIS_OSCURO,
            foreground=BLANCO,
            font=("Segoe UI", 10, "bold"),
        )
        style.configure(
            "Estado.TLabel",
            background=GRIS_OSCURO,
            foreground=NEON,
            font=("Segoe UI", 10, "bold"),
        )
        style.configure(
            "Gym.TEntry",
            fieldbackground=GRIS,
            foreground=BLANCO,
            insertcolor=NEON,
            padding=4,
        )
        style.map(
            "Gym.TEntry",
            fieldbackground=[("focus", "#3A3A3A")],
            bordercolor=[("focus", NEON)],
        )
        style.configure(
            "Gym.TCombobox",
            fieldbackground=GRIS,
            background=GRIS,
            foreground=BLANCO,
            arrowcolor=NEON,
            padding=4,
        )
        style.map(
            "Gym.TCombobox",
            fieldbackground=[("readonly", GRIS), ("focus", "#3A3A3A")],
            foreground=[("readonly", BLANCO)],
            background=[("readonly", GRIS)],
            arrowcolor=[("readonly", NEON)],
        )

        # Lista desplegable (popdown) de los combobox: fondo negro, letra blanca
        self.option_add("*TCombobox*Listbox.background", NEGRO)
        self.option_add("*TCombobox*Listbox.foreground", BLANCO)
        self.option_add("*TCombobox*Listbox.selectBackground", NARANJA)
        self.option_add("*TCombobox*Listbox.selectForeground", NEGRO)
        style.configure(
            "Gym.TSpinbox",
            fieldbackground=GRIS,
            background=GRIS,
            foreground=BLANCO,
            arrowcolor=NEON,
            insertcolor=NEON,
            padding=4,
        )
        style.map(
            "Gym.TSpinbox",
            fieldbackground=[("focus", "#3A3A3A")],
            background=[("active", NARANJA)],
            bordercolor=[("focus", NEON)],
        )
        style.configure(
            "TNotebook",
            background=NEGRO,
            borderwidth=0,
        )
        style.configure(
            "TNotebook.Tab",
            background=GRIS,
            foreground=GRIS_TEXTO,
            padding=(16, 8),
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", NEON)],
            foreground=[("selected", NEGRO)],
        )
        style.configure(
            "Gym.Treeview",
            background=GRIS,
            fieldbackground=GRIS,
            foreground=BLANCO,
            rowheight=24,
            font=("Segoe UI", 10),
        )
        # variante compacta para la rutina del paciente: filas de 19px
        # para ver más ejercicios de la semana en el mismo alto
        style.layout("Gym.Treeview.Compacta", style.layout("Gym.Treeview"))
        style.configure(
            "Gym.Treeview.Compacta",
            background=GRIS,
            fieldbackground=GRIS,
            foreground=BLANCO,
            rowheight=19,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Gym.Treeview.Compacta.Heading",
            background=NEON,
            foreground=NEGRO,
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Gym.Treeview.Compacta",
            background=[("selected", NARANJA)],
            foreground=[("selected", BLANCO)],
        )
        style.configure(
            "Eq.Treeview",
            background=GRIS,
            fieldbackground=GRIS,
            foreground=BLANCO,
            rowheight=30,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Eq.Treeview.Heading",
            background=NEON,
            foreground=NEGRO,
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Eq.Treeview",
            background=[("selected", NARANJA)],
            foreground=[("selected", BLANCO)],
        )
        style.configure(
            "Gym.Treeview.Heading",
            background=NEON,
            foreground=NEGRO,
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Gym.Treeview",
            background=[("selected", NARANJA)],
            foreground=[("selected", BLANCO)],
        )

    def _dictar_foco(self):
        """Dicta por voz al campo enfocado del formulario."""
        widget = self.focus_get()
        if isinstance(widget, ttk.Entry):
            es_entry = True
        elif isinstance(widget, tk.Text):
            es_entry = False
        else:
            messagebox.showinfo(
                "Voz",
                "Haz clic en el campo donde quieres dictar "
                "y vuelve a intentarlo.",
            )
            return

        def recibir(texto, error):
            if error:
                messagebox.showwarning("Voz", error)
                return
            if not texto:
                return
            if es_entry:
                actual = widget.get().strip()
                widget.delete(0, tk.END)
                widget.insert(0, (actual + " " + texto).strip())
            else:
                actual = widget.get("1.0", tk.END).rstrip()
                widget.insert("end", (" " if actual else "") + texto)
            self._apuntar_dueno(widget)

        voz.dictar(recibir, parent=self)

    def _leer(self, destino):
        return {clave: entry.get().strip() for clave, entry in destino.items()}

    def _limpiar(self, destino):
        for entry in destino.values():
            entry.delete(0, "end")

    def nuevo_paciente(self):
        self._limpiar(self.entries)
        self.id_paciente = None
        self.id_paciente_antro = None
        self._reset_tabs()
        self.lbl_antro.configure(text="Antropometría: sin paciente")
        self.lbl_soma.configure(text="Somatotipo: sin paciente")
        self.lbl_estado.configure(text="Nuevo paciente (sin guardar)")
        self.entries["nombre"].focus_set()
        self._foto_ficha = self._estado_ficha()

    def _reset_tabs(self):
        """Limpia el estado ligado al paciente en todas las pestañas."""
        for tab in (
            getattr(self, "tab_r24h", None),
            getattr(self, "tab_formulas", None),
            getattr(self, "tab_equivalentes", None),
            getattr(self, "tab_menus", None),
            getattr(self, "tab_suplementos", None),
            getattr(self, "tab_antecedentes", None),
            getattr(self, "tab_componentes", None),
        ):
            if tab is None:
                continue
            metodo = getattr(tab, "desvincular", None) or getattr(
                tab, "limpiar", None
            )
            if callable(metodo):
                try:
                    metodo()
                except Exception:
                    pass

    def refrescar_tabla_pacientes(self):
        for fila in self.tabla_pacientes.get_children():
            self.tabla_pacientes.delete(fila)
        for paciente in database.obtener_pacientes():
            self.tabla_pacientes.insert(
                "",
                "end",
                iid=str(paciente["id"]),
                values=(
                    paciente.get("codigo") or "",
                    paciente.get("nombre") or "",
                    paciente.get("deporte") or "",
                    paciente.get("gimnasio") or "",
                    paciente.get("fecha") or "",
                ),
            )

    def _seleccionar_de_tabla(self, event=None):
        seleccion = self.tabla_pacientes.selection()
        if not seleccion:
            messagebox.showinfo(
                "Selección", "Selecciona un paciente de la lista."
            )
            return
        self._seleccionar_paciente(int(seleccion[0]))

    def _configurar_autocompletado(self):
        self._sugerencias = []
        self.lista_popup = tk.Listbox(
            self,
            bg=GRIS,
            fg=BLANCO,
            selectbackground=NARANJA,
            selectforeground=BLANCO,
            activestyle="none",
            highlightthickness=1,
            highlightbackground=NEON,
            font=("Segoe UI", 10),
            takefocus=0,
            borderwidth=0,
        )
        self.lista_popup.bind("<Button-1>", self._clic_sugerencia)
        self.lista_popup.bind("<Return>", self._clic_sugerencia)

        entry = self.entries["nombre"]
        entry.bind("<KeyRelease>", self._al_escribir)
        entry.bind("<Down>", self._bajar_a_lista)
        entry.bind("<Escape>", lambda _e: self._ocultar_popup())
        entry.bind("<FocusOut>", lambda _e: self.after(150, self._ocultar_si_fuera))

    def _al_escribir(self, event=None):
        if event is not None and event.keysym in (
            "Down",
            "Up",
            "Return",
            "Escape",
            "Tab",
            "Left",
            "Right",
        ):
            return
        texto = self.entries["nombre"].get().strip().lower()
        if not texto:
            self._ocultar_popup()
            return
        pacientes = database.obtener_pacientes()
        coincidencias = [
            p
            for p in pacientes
            if texto in (p.get("nombre") or "").lower()
            or texto in (p.get("codigo") or "").lower()
        ][:8]
        self._sugerencias = coincidencias
        if not coincidencias:
            self._ocultar_popup()
            return
        self.lista_popup.delete(0, "end")
        for p in coincidencias:
            self.lista_popup.insert(
                "end", f"{p.get('codigo') or ''}   {p.get('nombre') or ''}"
            )
        self._mostrar_popup()

    def _mostrar_popup(self):
        entry = self.entries["nombre"]
        self.update_idletasks()
        x = entry.winfo_rootx() - self.winfo_rootx()
        y = entry.winfo_rooty() - self.winfo_rooty() + entry.winfo_height()
        alto = min(len(self._sugerencias) * 22 + 4, 190)
        self.lista_popup.place(
            x=x, y=y, width=max(entry.winfo_width(), 220), height=alto
        )
        self.lista_popup.lift()

    def _ocultar_popup(self):
        self.lista_popup.place_forget()

    def _ocultar_si_fuera(self):
        if self.focus_get() is not self.lista_popup:
            self._ocultar_popup()

    def _bajar_a_lista(self, event=None):
        if self.lista_popup.winfo_ismapped() and self.lista_popup.size():
            self.lista_popup.focus_set()
            self.lista_popup.selection_clear(0, "end")
            self.lista_popup.selection_set(0)
            self.lista_popup.activate(0)

    def _clic_sugerencia(self, event=None):
        if not self._sugerencias:
            return
        if event is not None and hasattr(event, "y"):
            indice = self.lista_popup.nearest(event.y)
        else:
            seleccion = self.lista_popup.curselection()
            if not seleccion:
                return
            indice = seleccion[0]
        paciente = self._sugerencias[indice]
        self._ocultar_popup()
        id_antes = self.id_paciente
        self.entries["nombre"].delete(0, "end")
        self.entries["nombre"].insert(0, paciente.get("nombre") or "")
        self._seleccionar_paciente(paciente["id"])
        if self.id_paciente == id_antes:
            # SEGUIMIENTO o pregunta cancelada: la ficha no se recargó y
            # el nombre lo escribió la sugerencia, no el usuario
            self._ficha_sin_cambios_de_nombre()

    def _seleccionar_paciente(self, id_paciente):
        paciente = database.obtener_paciente(id_paciente)
        if not paciente:
            return
        dialogo = DialogoAccion(self, paciente)
        self.wait_window(dialogo)
        if dialogo.accion == "edicion":
            self._cargar_para_edicion(paciente)
        elif dialogo.accion == "seguimiento":
            self._iniciar_seguimiento(paciente)

    def _cargar_para_edicion(self, paciente):
        for clave, entry in self.entries.items():
            entry.delete(0, "end")
            entry.insert(0, paciente.get(clave, "") or "")
        self.id_paciente = paciente["id"]
        self.lbl_estado.configure(
            text=f"Editando {paciente.get('codigo') or ''} — "
            f"{paciente.get('nombre', '')}"
        )
        self._asignar_paciente_activo(paciente, "edicion")
        self.limpiar_somatotipo()
        if self.cargar_somatotipo_isak(silencioso=True):
            self.calcular_somatotipo(silencioso=True)
        self._foto_ficha = self._estado_ficha()

    def _asignar_paciente_activo(self, paciente, modo, recargar=True):
        """Deja a `paciente` activo en todas las pestañas. Con
        recargar=False solo lo enlaza (etiquetas, código ISAK y el
        paciente_id de las pestañas que no tenían ninguno) sin volver a
        cargar sus formularios: se usa al guardar la ficha cuando se
        cierra la app, que esos formularios pueden tener cambios
        pendientes justo después."""
        self.id_paciente_antro = paciente["id"]
        prefijo = "Editando" if modo == "edicion" else "Seguimiento de"
        etiqueta = (
            f"{prefijo} {paciente.get('codigo') or ''} — "
            f"{paciente.get('nombre', '')}"
        )
        self.lbl_antro.configure(text=etiqueta)
        self.lbl_soma.configure(text=etiqueta)
        entry_id = self.entries_isak.get("id_paciente")
        if entry_id is not None:
            entry_id.state(["!readonly"])
            entry_id.delete(0, "end")
            entry_id.insert(0, paciente.get("codigo") or "")
            entry_id.state(["readonly"])
        if not recargar:
            for tab in (
                self.tab_antecedentes, self.tab_menus, self.tab_suplementos,
            ):
                if getattr(tab, "paciente_id", None) is None:
                    tab.paciente_id = paciente["id"]
            return etiqueta
        self.tab_r24h.cargar(paciente["id"], paciente)
        self.tab_equivalentes.cargar(paciente["id"])
        self.tab_menus.cargar(paciente["id"])
        self.tab_suplementos.cargar(paciente["id"])
        self.tab_rutinas.cargar(paciente["id"])
        self.tab_antecedentes.cargar(paciente["id"])
        self.tab_componentes.cargar(paciente["id"])
        self.tab_formulas.cargar(paciente["id"])
        self.tab_intercamb.cargar(paciente["id"])
        self.tab_recom.cargar(paciente["id"])
        return etiqueta

    def _iniciar_seguimiento(self, paciente):
        self._asignar_paciente_activo(paciente, "seguimiento")
        self._ficha_sin_cambios_de_nombre()
        self.notebook.select(self.marco_antro)
        self.entries_antro["fecha"].focus_set()
        self.limpiar_somatotipo()
        if self.cargar_somatotipo_isak(silencioso=True):
            self.calcular_somatotipo(silencioso=True)

    def guardar(self):
        if not self.entries["nombre"].get().strip():
            messagebox.showwarning("Validación", "El nombre es obligatorio.")
            return
        ok, texto = self._guardar_ficha()
        if not ok:
            messagebox.showerror("Error", texto)
            return
        messagebox.showinfo("Guardado", texto)

    def _guardar_ficha(self, al_cerrar=False):
        """Escribe la ficha del paciente en la BD, sin avisos: lo que hace
        GUARDAR PACIENTE. Devuelve (True, confirmación) o (False, motivo).
        Con al_cerrar=True (cierre de la app) un paciente nuevo queda
        activo sin recargar las pestañas: sus cambios pendientes se
        guardan justo después bajo él."""
        datos = self._leer(self.entries)
        if not datos["nombre"]:
            return False, "falta el nombre del paciente"
        try:
            nuevo = self.id_paciente is None
            if nuevo:
                self.id_paciente = database.guardar_paciente(datos)
                registro = database.obtener_paciente(self.id_paciente)
                accion = (
                    f"Paciente '{datos['nombre']}' guardado con código "
                    f"{registro['codigo']}."
                )
            else:
                database.actualizar_paciente(self.id_paciente, datos)
                registro = database.obtener_paciente(self.id_paciente)
                accion = (
                    f"Paciente {registro['codigo']} actualizado "
                    f"('{datos['nombre']}')."
                )
        except Exception as exc:
            return False, f"No se pudo guardar:\n{exc}"
        self.lbl_estado.configure(
            text=f"Editando {registro['codigo']} — {datos['nombre']}"
        )
        self.refrescar_tabla_pacientes()
        if nuevo:
            if al_cerrar:
                self._asignar_paciente_activo(
                    registro, "edicion", recargar=False
                )
            else:
                # El paciente recién creado queda activo en todas las pestañas
                self._asignar_paciente_activo(registro, "edicion")
        self._foto_ficha = self._estado_ficha()
        return True, accion

    def guardar_impedancia(self):
        if not self.entries_antro["fecha"].get().strip():
            messagebox.showwarning("Validación", "La fecha es obligatoria.")
            return
        if self.id_paciente_antro is None:
            messagebox.showwarning(
                "Seguimiento",
                "Selecciona un paciente (campo Nombre) para el seguimiento.",
            )
            return
        ok, texto = self._guardar_impedancia(self.id_paciente_antro)
        if not ok:
            messagebox.showerror("Error", texto)
            return
        messagebox.showinfo("Guardado", texto)

    def _guardar_impedancia(self, paciente_id):
        """Escribe la impedancia en la BD, sin avisos, y limpia el
        formulario: lo que hace GUARDAR IMPEDANCIA. Devuelve (True,
        confirmación) o (False, motivo)."""
        try:
            id_registro = database.guardar_antropometria(
                self._leer(self.entries_antro), paciente_id=paciente_id
            )
        except Exception as exc:
            return False, f"No se pudo guardar:\n{exc}"
        self._limpiar(self.entries_antro)
        self._dueno_impedancia = None
        return True, f"Impedancia guardada (ID {id_registro})."

    def _crear_panel_isak(self, marco_antro):
        contenedor = ttk.Frame(marco_antro, style="Gym.TFrame")
        contenedor.grid(
            row=4, column=0, columnspan=2, sticky="nsew", padx=8, pady=(4, 4)
        )
        marco_antro.rowconfigure(4, weight=1)

        ttk.Label(
            contenedor,
            text="PERFIL COMPLETO ISAK",
            style="Estado.TLabel",
        ).pack(anchor="w", pady=(2, 4))

        canvas = tk.Canvas(
            contenedor, bg=GRIS_OSCURO, highlightthickness=0, height=260
        )
        scroll = ttk.Scrollbar(
            contenedor, orient="vertical", command=canvas.yview
        )
        canvas.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        interior = ttk.Frame(canvas, style="Gym.TFrame")
        canvas.create_window((0, 0), window=interior, anchor="nw")
        interior.bind(
            "<Configure>",
            lambda _e: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        canvas.bind(
            "<MouseWheel>",
            lambda e: canvas.yview_scroll(int(-e.delta / 120), "units"),
        )

        ttk.Label(
            interior, text="Medición", style="Gym.TLabel"
        ).grid(row=0, column=2, padx=(4, 4))
        for i in range(1, 4):
            ttk.Label(
                interior, text=str(i), style="Gym.TLabel"
            ).grid(row=0, column=2 + i, padx=2)

        fila = [1]

        ttk.Label(
            interior, text="Datos de la evaluación", style="Estado.TLabel"
        ).grid(row=fila[0], column=0, columnspan=5, sticky="w", pady=(2, 2))
        fila[0] += 1
        for clave, etiqueta in ISAK_ENCABEZADO:
            r = fila[0]
            fila[0] += 1
            ttk.Label(
                interior, text=f"{etiqueta}:", style="Gym.TLabel"
            ).grid(row=r, column=0, columnspan=2, sticky="w", padx=(4, 8), pady=3)
            entry = ttk.Entry(interior, width=28, style="Gym.TEntry")
            if clave == "id_paciente":
                entry.state(["readonly"])
            entry.grid(
                row=r, column=2, columnspan=3, sticky="w", padx=2, pady=3
            )
            self.entries_isak[clave] = entry

        numero = 0
        for seccion, items in ISAK_ESTRUCTURA:
            ttk.Label(
                interior, text=seccion, style="Estado.TLabel"
            ).grid(row=fila[0], column=0, columnspan=5, sticky="w", pady=(6, 2))
            fila[0] += 1
            for clave, etiqueta in items:
                numero += 1
                r = fila[0]
                fila[0] += 1
                ttk.Label(
                    interior,
                    text=f"{numero}. {etiqueta}",
                    style="Gym.TLabel",
                ).grid(
                    row=r, column=0, columnspan=2, sticky="w", padx=(4, 8), pady=3
                )
                for i in range(1, 4):
                    entry = ttk.Entry(
                        interior, width=8, style="Gym.TEntry"
                    )
                    entry.grid(row=r, column=2 + i, padx=2, pady=3)
                    self.entries_isak[f"{clave}_{i}"] = entry

        tk.Button(
            marco_antro,
            text="GUARDAR PERFIL ISAK",
            command=self.guardar_isak,
            font=("Impact", 12),
            fg=NEON,
            bg=GRIS,
            activebackground=NARANJA,
            activeforeground=BLANCO,
            relief="flat",
            padx=16,
            pady=6,
            cursor="hand2",
        ).grid(row=5, column=0, columnspan=2, sticky="w", padx=8, pady=(0, 10))

    def guardar_isak(self):
        if self.id_paciente_antro is None:
            messagebox.showwarning(
                "Seguimiento",
                "Selecciona un paciente (campo Nombre) para el seguimiento.",
            )
            return
        ok, texto = self._guardar_isak(self.id_paciente_antro)
        if not ok:
            messagebox.showerror("Error", texto)
            return
        messagebox.showinfo("Guardado", texto)

    def _guardar_isak(self, paciente_id):
        """Escribe el perfil ISAK en la BD, sin avisos, limpia el
        formulario y refresca el somatotipo: lo que hace GUARDAR PERFIL
        ISAK. Devuelve (True, confirmación) o (False, motivo)."""
        datos = {
            clave: entry.get().strip()
            for clave, entry in self.entries_isak.items()
        }
        try:
            id_registro = database.guardar_perfil_isak(paciente_id, datos)
        except Exception as exc:
            return False, f"No se pudo guardar:\n{exc}"
        for clave, entry in self.entries_isak.items():
            if clave == "id_paciente":
                continue
            entry.delete(0, "end")
        self._dueno_isak = None
        # el somatotipo es del paciente activo: solo se refresca si el
        # perfil guardado es de él (pudo escribirse con otro paciente)
        if paciente_id == self.id_paciente_antro:
            if self.cargar_somatotipo_isak(silencioso=True):
                self.calcular_somatotipo(silencioso=True)
        return True, f"Perfil ISAK guardado (ID {id_registro})."

    def _crear_tab_somatotipo(self):
        marco = ttk.Frame(self.notebook, style="Gym.TFrame")
        self.notebook.add(marco, text="  🔺 Somatotipo  ")
        self.marco_somatotipo = marco

        titulo = tk.Label(
            marco,
            text="SOMATOTIPO HEATH-CARTER",
            font=("Impact", 20),
            fg=NEON,
            bg=GRIS_OSCURO,
        )
        titulo.grid(row=0, column=0, columnspan=2, sticky="we", pady=(4, 4))

        self.lbl_soma = ttk.Label(
            marco,
            text="Seguimiento: sin paciente seleccionado",
            style="Estado.TLabel",
        )
        self.lbl_soma.grid(
            row=1, column=0, columnspan=2, sticky="w", padx=8, pady=(0, 2)
        )

        panel_izq = ttk.Frame(marco, style="Gym.TFrame")
        panel_izq.grid(row=2, column=0, sticky="nw", padx=(8, 4), pady=4)

        ttk.Label(
            panel_izq,
            text="MEDIDAS (regla ISAK: 1 = tal cual | 2 = promedio | 3 = mediana)",
            style="Estado.TLabel",
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 4))

        self.entries_soma = {}
        mitad = (len(SOMATOTIPO_CAMPOS) + 1) // 2
        grupos = [SOMATOTIPO_CAMPOS[:mitad], SOMATOTIPO_CAMPOS[mitad:]]
        for c, grupo in enumerate(grupos):
            marco_grupo = ttk.Frame(panel_izq, style="Gym.TFrame")
            marco_grupo.grid(row=1, column=c, sticky="nw", padx=(0, 12))
            for f, (clave, etiqueta) in enumerate(grupo):
                ttk.Label(
                    marco_grupo, text=f"{etiqueta}:", style="Gym.TLabel"
                ).grid(row=f, column=0, sticky="e", padx=(4, 4), pady=5)
                entry = ttk.Entry(marco_grupo, width=13, style="Gym.TEntry")
                entry.grid(row=f, column=1, sticky="w", padx=(0, 4), pady=5)
                self.entries_soma[clave] = entry

        barra = ttk.Frame(panel_izq, style="Gym.TFrame")
        barra.grid(row=2, column=0, columnspan=2, sticky="w", pady=(12, 0))

        botones = [
            ("CARGAR ISAK", self.cargar_somatotipo_isak, False),
            ("CARGAR PESO/TALLA (ANTRO)", self.cargar_somatotipo_antro, False),
            ("CALCULAR", self.calcular_somatotipo, True),
            ("LIMPIAR", self.limpiar_somatotipo, False),
        ]
        for i, (texto, comando, primario) in enumerate(botones):
            tk.Button(
                barra,
                text=texto,
                command=comando,
                font=("Impact", 12),
                fg=NEGRO if primario else NEON,
                bg=NEON if primario else GRIS,
                activebackground=NARANJA,
                activeforeground=BLANCO,
                relief="flat",
                padx=12,
                pady=6,
                cursor="hand2",
            ).grid(row=i // 2, column=i % 2, sticky="we", padx=(0, 6), pady=3)

        panel_der = ttk.Frame(marco, style="Gym.TFrame")
        panel_der.grid(row=2, column=1, sticky="nsew", padx=(4, 8), pady=4)
        marco.columnconfigure(1, weight=1)
        marco.rowconfigure(2, weight=1)

        ttk.Label(panel_der, text="RESULTADOS", style="Estado.TLabel").pack(
            anchor="w"
        )
        self.lbl_resultados_soma = tk.Label(
            panel_der,
            text="Captura las medidas y pulsa CALCULAR.",
            bg=GRIS_OSCURO,
            fg=BLANCO,
            justify="left",
            anchor="w",
            font=("Consolas", 11),
            padx=8,
            pady=6,
        )
        self.lbl_resultados_soma.pack(fill="x")

        self.canvas_soma = tk.Canvas(
            panel_der, bg=NEGRO, highlightthickness=0, width=500, height=440
        )
        self.canvas_soma.pack(pady=(4, 0))

        ttk.Label(
            panel_der,
            text="X = Ectomorfo - Endomorfo    |    "
            "Y = 2 x Mesomorfo - (Endomorfo + Ectomorfo)",
            style="Gym.TLabel",
        ).pack(anchor="w", pady=(4, 0))

        self._dibujar_somatochart()

    @staticmethod
    def _valor_isak(valores):
        if not valores:
            return None
        if len(valores) == 1:
            return valores[0]
        if len(valores) == 2:
            return (valores[0] + valores[1]) / 2.0
        ordenados = sorted(valores)
        return ordenados[1]

    @staticmethod
    @staticmethod
    def _valor_isak(valores):
        if not valores:
            return None
        if len(valores) == 1:
            return valores[0]
        if len(valores) == 2:
            return (valores[0] + valores[1]) / 2.0
        ordenados = sorted(valores)
        return ordenados[1]

    def _nivel(valor):
        if valor < 2.75:
            return "bajo"
        if valor < 5.25:
            return "moderado"
        if valor < 7.25:
            return "alto"
        return "muy alto"

    @staticmethod
    def _clasificar_somatotipo(endo, meso, ecto):
        valores = [("Endomorfo", endo), ("Mesomorfo", meso), ("Ectomorfo", ecto)]
        orden = sorted(valores, key=lambda par: -par[1])
        if orden[0][1] - orden[2][1] <= 1.0:
            return "Central (equilibrado)"
        if orden[0][1] - orden[1][1] > 0.5:
            return f"{orden[0][0]} dominante"
        return f"Transición {orden[0][0].lower()}/{orden[1][0].lower()}"

    def cargar_somatotipo_isak(self, silencioso=False):
        if self.id_paciente_antro is None:
            if not silencioso:
                messagebox.showwarning(
                    "Seguimiento",
                    "Selecciona un paciente (campo Nombre) para el seguimiento.",
                )
            return False
        registros = database.obtener_perfil_isak(self.id_paciente_antro)
        if not registros:
            if silencioso:
                self.lbl_resultados_soma.configure(
                    text="Sin perfil ISAK guardado. Captura y guarda el "
                    "perfil en la pestaña Antropometría."
                )
                self._dibujar_somatochart()
            else:
                messagebox.showinfo(
                    "Somatotipo", "Este paciente no tiene perfil ISAK guardado."
                )
            return False
        datos = json.loads(registros[0]["datos"])
        etiquetas = dict(SOMATOTIPO_CAMPOS)
        faltantes = []
        avisos = []
        for clave, origen in SOMATOTIPO_ISAK.items():
            valores = []
            for i in (1, 2, 3):
                texto = (
                    str(datos.get(f"{origen}_{i}") or "")
                    .strip()
                    .replace(",", ".")
                )
                if texto:
                    try:
                        valores.append(float(texto))
                    except ValueError:
                        pass
            if not valores:
                faltantes.append(etiquetas[clave])
                continue
            final = self._valor_isak(valores)
            entry = self.entries_soma[clave]
            entry.delete(0, "end")
            entry.insert(0, f"{final:.6g}")
            if len(valores) == 2:
                tolerancia = (
                    ISAK_TOLERANCIA_PLIEGUES
                    if clave in ISAK_PLIEGUES
                    else ISAK_TOLERANCIA_OTROS
                )
                media = (valores[0] + valores[1]) / 2.0
                if media > 0 and abs(valores[0] - valores[1]) / media > tolerancia:
                    avisos.append(
                        f"{etiquetas[clave]}: {valores[0]:g} / {valores[1]:g} "
                        f"(dif. {100 * abs(valores[0] - valores[1]) / media:.1f}% "
                        f"> {tolerancia * 100:g}%)"
                    )
        if faltantes and not silencioso:
            messagebox.showinfo(
                "Somatotipo",
                "Sin dato en el perfil ISAK: " + ", ".join(faltantes),
            )
        if avisos and not silencioso:
            messagebox.showinfo(
                "ISAK - tolerancia",
                "Medidas 2da toma fuera de tolerancia "
                "(tomar 3ra medida):\n" + "\n".join(avisos),
            )
        return True

    def cargar_somatotipo_antro(self):
        if self.id_paciente_antro is None:
            messagebox.showwarning(
                "Seguimiento",
                "Selecciona un paciente (campo Nombre) para el seguimiento.",
            )
            return
        filas = database.obtener_antropometria()
        fila = next(
            (f for f in filas if f["paciente_id"] == self.id_paciente_antro),
            None,
        )
        if fila is None:
            messagebox.showinfo(
                "Somatotipo", "Este paciente no tiene antropometría guardada."
            )
            return
        rellenos = 0
        for clave, columna in (("peso", "peso"), ("estatura", "altura")):
            texto = str(fila[columna] or "").strip().replace(",", ".")
            if not texto:
                continue
            try:
                valor = float(texto)
            except ValueError:
                continue
            entry = self.entries_soma[clave]
            entry.delete(0, "end")
            entry.insert(0, f"{valor:g}")
            rellenos += 1
        if not rellenos:
            messagebox.showinfo(
                "Somatotipo",
                "El registro de antropometría no tiene peso ni estatura.",
            )

    def limpiar_somatotipo(self):
        for entry in self.entries_soma.values():
            entry.delete(0, "end")
        self.lbl_resultados_soma.configure(
            text="Captura las medidas y pulsa CALCULAR."
        )
        self._dibujar_somatochart()

    def calcular_somatotipo(self, silencioso=False):
        etiquetas = dict(SOMATOTIPO_CAMPOS)
        datos = {}
        faltantes = []
        invalidos = []
        for clave, entry in self.entries_soma.items():
            texto = entry.get().strip().replace(",", ".")
            if not texto:
                faltantes.append(etiquetas[clave])
                continue
            try:
                datos[clave] = float(texto)
            except ValueError:
                invalidos.append(etiquetas[clave])
        if faltantes or invalidos:
            if silencioso:
                avisos = []
                if faltantes:
                    avisos.append("faltan " + ", ".join(faltantes))
                if invalidos:
                    avisos.append("no numéricos " + ", ".join(invalidos))
                self.lbl_resultados_soma.configure(
                    text="Datos incompletos: " + "; ".join(avisos) + "."
                )
                self._dibujar_somatochart()
                return False
            if faltantes:
                messagebox.showwarning(
                    "Validación", "Falta el dato: " + ", ".join(faltantes) + "."
                )
            else:
                messagebox.showwarning(
                    "Validación",
                    "Valor no numérico en: " + ", ".join(invalidos) + ".",
                )
            return False
        if datos["peso"] <= 0 or datos["estatura"] <= 0:
            if silencioso:
                self.lbl_resultados_soma.configure(
                    text="Datos incompletos: peso y estatura deben ser "
                    "mayores que cero."
                )
                self._dibujar_somatochart()
                return False
            messagebox.showwarning(
                "Validación", "Peso y estatura deben ser mayores que cero."
            )
            return False

        sum3 = datos["triceps"] + datos["subescapular"] + datos["supraespinal"]
        xc = sum3 * (170.18 / datos["estatura"])
        endo = -0.7182 + 0.1451 * xc - 0.00068 * xc ** 2 + 0.0000014 * xc ** 3
        cag = datos["brazo_flexionado"] - datos["triceps"] / 10.0
        ccg = datos["pierna_maximo"] - datos["pierna_medial"] / 10.0
        meso = (
            0.858 * datos["humero"]
            + 0.601 * datos["femur"]
            + 0.188 * cag
            + 0.161 * ccg
            - 0.131 * datos["estatura"]
            + 4.5
        )
        hwr = datos["estatura"] / (datos["peso"] ** (1.0 / 3.0))
        if hwr >= 40.75:
            ecto = 0.732 * hwr - 28.58
            rama = "HWR >= 40.75"
        elif hwr > 38.25:
            ecto = 0.463 * hwr - 17.63
            rama = "38.25 < HWR < 40.75"
        else:
            ecto = 0.1
            rama = "HWR <= 38.25"

        e = max(round(endo, 1), 0.1)
        m = max(round(meso, 1), 0.1)
        c = max(round(ecto, 1), 0.1)
        x = round(c - e, 1)
        y = round(2 * m - (e + c), 1)

        texto = (
            f"Somatotipo: {e:.1f} - {m:.1f} - {c:.1f}\n"
            f"Endomorfo {e:.1f} ({self._nivel(e)})  |  "
            f"Mesomorfo {m:.1f} ({self._nivel(m)})  |  "
            f"Ectomorfo {c:.1f} ({self._nivel(c)})\n"
            f"Coordenadas:  X = {x:.1f}   Y = {y:.1f}\n"
            f"HWR = {hwr:.2f} ({rama})\n"
            f"Suma 3 pliegues = {sum3:.1f} mm  ->  corregida = {xc:.1f}\n"
            f"Brazo corregido = {cag:.1f} cm  |  "
            f"Pierna corregida = {ccg:.1f} cm\n"
            f"Clasificación: {self._clasificar_somatotipo(e, m, c)}"
        )
        self.lbl_resultados_soma.configure(text=texto)
        self._dibujar_somatochart((e, m, c, x, y))
        return True

    def _dibujar_somatochart(self, punto=None):
        canvas = self.canvas_soma
        canvas.delete("all")
        ancho = int(canvas.cget("width"))
        alto = int(canvas.cget("height"))

        x_min, x_max = -8.0, 8.0
        y_min, y_max = -8.0, 14.0
        escala_y = min(
            ancho / ((x_max - x_min) * math.sqrt(3)),
            alto / (y_max - y_min),
        )
        escala_x = escala_y * math.sqrt(3)
        margen_x = (ancho - (x_max - x_min) * escala_x) / 2
        margen_y = (alto - (y_max - y_min) * escala_y) / 2

        def px(valor):
            return margen_x + (valor - x_min) * escala_x

        def py(valor):
            return margen_y + (y_max - valor) * escala_y

        rejilla = "#262626"
        for v in range(-8, 15, 2):
            canvas.create_line(px(v), py(y_min), px(v), py(y_max), fill=rejilla)
            canvas.create_line(px(x_min), py(v), px(x_max), py(v), fill=rejilla)

        canvas.create_line(
            px(x_min), py(0), px(x_max), py(0), fill=GRIS_TEXTO, width=1
        )
        canvas.create_line(
            px(0), py(y_min), px(0), py(y_max), fill=GRIS_TEXTO, width=1
        )
        for v in range(-6, 7, 2):
            canvas.create_text(
                px(v),
                py(0) + 10,
                text=str(v),
                fill=GRIS_TEXTO,
                font=("Segoe UI", 8),
            )
        for v in range(-6, 13, 2):
            canvas.create_text(
                px(0) - 8,
                py(v),
                text=str(v),
                fill=GRIS_TEXTO,
                font=("Segoe UI", 8),
                anchor="e",
            )

        v_endo = (px(-6), py(-6))
        v_ecto = (px(6), py(-6))
        v_meso = (px(0), py(12))
        lado = math.hypot(v_ecto[0] - v_endo[0], v_ecto[1] - v_endo[1])

        def angulo(cx, cy, xy):
            return math.degrees(math.atan2(cy - xy[1], xy[0] - cx)) % 360

        def arco(centro, a, b):
            cx, cy = centro
            ra = angulo(cx, cy, a)
            rb = angulo(cx, cy, b)
            bx = (a[0] - cx) + (b[0] - cx)
            by = (a[1] - cy) + (b[1] - cy)
            norm = math.hypot(bx, by) or 1.0
            medio = (cx + bx / norm * lado, cy + by / norm * lado)
            rm = angulo(cx, cy, medio)
            recorrido = (rb - ra) % 360
            if (rm - ra) % 360 <= recorrido:
                extent = recorrido
            else:
                extent = -((ra - rb) % 360)
            canvas.create_arc(
                cx - lado,
                cy - lado,
                cx + lado,
                cy + lado,
                start=ra,
                extent=extent,
                style=tk.ARC,
                outline=NEON,
                width=2,
            )

        arco(v_meso, v_endo, v_ecto)
        arco(v_endo, v_meso, v_ecto)
        arco(v_ecto, v_endo, v_meso)

        canvas.create_text(
            px(-6),
            py(-6) + 18,
            text="ENDOMORPHY",
            fill=GRIS_TEXTO,
            font=("Segoe UI", 9, "bold"),
        )
        canvas.create_text(
            px(6),
            py(-6) + 18,
            text="ECTOMORPHY",
            fill=GRIS_TEXTO,
            font=("Segoe UI", 9, "bold"),
        )
        canvas.create_text(
            px(0),
            py(12) - 16,
            text="MESOMORPHY",
            fill=GRIS_TEXTO,
            font=("Segoe UI", 9, "bold"),
        )
        canvas.create_text(
            px(0),
            py(0) - 10,
            text="CENTRO 4-4-4",
            fill="#5A5A5A",
            font=("Segoe UI", 8),
        )

        if punto is not None:
            e, m, c, x, y = punto
            cxp, cyp = px(x), py(y)
            radio = 7
            canvas.create_oval(
                cxp - radio,
                cyp - radio,
                cxp + radio,
                cyp + radio,
                fill=NARANJA,
                outline=BLANCO,
                width=2,
            )
            if cxp + radio + 90 <= ancho:
                tx, anchor = cxp + radio + 5, "w"
            elif cxp - radio - 90 >= 0:
                tx, anchor = cxp - radio - 5, "e"
            else:
                tx, anchor = cxp, "center"
            dy = -8 if anchor != "center" else -radio - 26
            canvas.create_text(
                tx,
                cyp + dy,
                text=f"{e:.1f}-{m:.1f}-{c:.1f}",
                fill=NEON,
                font=("Segoe UI", 11, "bold"),
                anchor=anchor,
            )
            canvas.create_text(
                tx,
                cyp + dy + 16,
                text=f"X {x:.1f}  Y {y:.1f}",
                fill=BLANCO,
                font=("Segoe UI", 9),
                anchor=anchor,
            )


if __name__ == "__main__":
    # Puertas de entrada: activación por equipo y contraseña de acceso.
    database.init_db()
    import acceso
    import licencia

    if licencia.pedir_activacion() and acceso.pedir_acceso():
        App().mainloop()
