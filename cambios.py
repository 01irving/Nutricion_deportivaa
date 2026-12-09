# -*- coding: utf-8 -*-
"""Cambios sin guardar y la pregunta al cerrar la aplicación.

Las pestañas que guardan con un botón pueden tener trabajo en pantalla que
todavía no llegó a la base de datos. Para no perderlo al cerrar, cada una
toma una FOTO de su estado al cargar, al guardar y al limpiar, y en
cualquier otro momento se compara el estado actual con esa foto
(estado_texto + hay_cambios). No hace falta marcar «sucio» campo por
campo: cualquier edición queda detectada por donde entre, y el único error
posible es preguntar de más — nunca cerrar sin avisar de un cambio.

Al pulsar la ✕ de la ventana la app reúne los cambios pendientes de todas
las pestañas (cada una expone cambios_pendientes()) y pregunta:

  • SÍ guarda la lista entera sin avisos y cierra;
  • NO cierra sin guardar (los cambios se pierden);
  • cerrar la pregunta con Escape o su ✕ vuelve a la app sin cerrar.

Si algo no se puede guardar automáticamente (p. ej. falta el nombre de
un paciente nuevo), SÍ guarda lo que se pueda y la app sigue abierta
para que lo demás se resuelva a mano: nada se pierde sin avisar.
"""
import json
import tkinter as tk

NEGRO = "#121212"
GRIS_OSCURO = "#1E1E1E"
GRIS = "#2C2C2C"
NEON = "#C6FF00"
NARANJA = "#FF6D00"
BLANCO = "#F5F5F5"
GRIS_TEXTO = "#B0B0B0"

SIN_PACIENTE = "no hay un paciente seleccionado"


def estado_texto(estado):
    """Estado de una pestaña como texto comparable. Es una COPIA
    inmutable: la foto del estado guardado nunca cambia con las ediciones
    posteriores (una referencia al dict o a la lista vivos se editaría
    junto con la pestaña y nunca habría diferencias)."""
    return json.dumps(
        estado, ensure_ascii=False, sort_keys=True, default=str
    )


def hay_cambios(foto, estado):
    """True si `estado` difiere de la `foto` (los dos, textos de
    estado_texto). Sin foto todavía no hay con qué comparar."""
    return foto is not None and estado != foto


def motivo_sin_paciente(tab, paciente_id):
    """'' si un cambio de `tab` puede guardarse para `paciente_id`; si no
    hay paciente, el motivo. Sin paciente se le pregunta a la app: puede
    haber una ficha de paciente NUEVO a punto de guardarse, y entonces el
    cambio se guarda bajo ese paciente (la ficha va primero en la lista)."""
    if paciente_id is not None:
        return ""
    consultar = getattr(getattr(tab, "app", None), "motivo_sin_paciente",
                        None)
    if callable(consultar):
        return consultar(None)
    return SIN_PACIENTE


def detalle_con_paciente(tab, detalle, paciente_id):
    """Nombre del cambio en la lista, nombrando al paciente cuando no es
    el que está activo (se escribió con otro paciente puesto)."""
    nombrar = getattr(getattr(tab, "app", None), "detalle_con_paciente",
                      None)
    if paciente_id is None or not callable(nombrar):
        return detalle
    return nombrar(detalle, paciente_id)


class Pendiente:
    """Un cambio sin guardar: de qué pestaña es, cómo se guarda sin avisos
    y qué le falta para poder guardarse (si falta algo)."""

    def __init__(self, seccion, guardar, detalle="", puede=None,
                 bloqueo=""):
        self.seccion = seccion      # pestaña, como se ve en la app
        self.detalle = detalle      # qué se guarda (texto de la lista)
        self._guardar = guardar     # () -> (True, texto) | (False, motivo)
        self._puede = puede         # () -> '' si se puede; si no, el motivo
        self._bloqueo = bloqueo     # motivo fijo, cuando no hay guardado

    def bloqueo(self):
        """'' si se puede guardar al cerrar; si no, el motivo. Se consulta
        otra vez al guardar: lo que faltaba puede haberse resuelto con un
        cambio anterior de la misma lista (el paciente nuevo)."""
        if self._bloqueo:
            return self._bloqueo
        if not callable(self._guardar):
            return "no se puede guardar desde aquí"
        if self._puede is None:
            return ""
        try:
            return self._puede() or ""
        except Exception as error:
            return f"no se pudo revisar: {error}"

    def guardar(self):
        """Guarda sin avisos. Devuelve (True, texto) o (False, motivo)."""
        try:
            return self._guardar()
        except Exception as error:
            return False, f"no se pudo guardar: {error}"


def guardar_todo(pendientes):
    """Guarda sin avisos cada cambio pendiente, en el orden de la lista.
    Devuelve los que NO se guardaron («pestaña: motivo»); lista vacía
    significa que todo quedó guardado."""
    sin_guardar = []
    for pendiente in pendientes:
        motivo = pendiente.bloqueo()
        if motivo:
            sin_guardar.append(f"{pendiente.seccion}: {motivo}")
            continue
        ok, texto = pendiente.guardar()
        if not ok:
            sin_guardar.append(f"{pendiente.seccion}: {texto}")
    return sin_guardar


def preguntar(parent, pendientes):
    """Pregunta al cerrar con cambios sin guardar. Devuelve 'guardar',
    'descartar' o None (se cerró la pregunta: volver a la app)."""
    bloqueados = [p.bloqueo() for p in pendientes]
    pueden = sum(1 for motivo in bloqueados if not motivo)
    resultado = [None]

    dialogo = tk.Toplevel(parent)
    dialogo.title("Cambios sin guardar")
    dialogo.configure(bg=NEGRO)
    dialogo.transient(parent)
    dialogo.resizable(False, False)

    marco = tk.Frame(dialogo, bg=NEGRO, padx=24, pady=18)
    marco.pack(fill="both", expand=True)

    def salir(respuesta):
        resultado[0] = respuesta
        dialogo.destroy()

    dialogo.protocol("WM_DELETE_WINDOW", lambda: salir(None))

    tk.Label(
        marco, text="CAMBIOS SIN GUARDAR", font=("Impact", 17),
        fg=NARANJA, bg=NEGRO,
    ).pack(anchor="w")
    tk.Label(
        marco,
        text="Antes de cerrar: estos cambios todavía no están guardados.",
        font=("Segoe UI", 10), fg=BLANCO, bg=NEGRO,
    ).pack(anchor="w", pady=(2, 10))

    lista = tk.Frame(marco, bg=GRIS_OSCURO, padx=14, pady=10)
    lista.pack(fill="x")
    ultimo = len(pendientes) - 1
    for i, (pendiente, motivo) in enumerate(zip(pendientes, bloqueados)):
        texto = f"•  {pendiente.seccion}"
        if pendiente.detalle:
            texto += f" · {pendiente.detalle}"
        tk.Label(
            lista, text=texto, font=("Segoe UI", 10, "bold"),
            fg=BLANCO if not motivo else GRIS_TEXTO, bg=GRIS_OSCURO,
            anchor="w", justify="left", wraplength=430,
        ).pack(fill="x", pady=(0, 2 if motivo or i < ultimo else 0))
        if motivo:
            tk.Label(
                lista,
                text=f"⚠  No se puede guardar todavía: {motivo}",
                font=("Segoe UI", 9), fg=NARANJA, bg=GRIS_OSCURO,
                anchor="w", justify="left", wraplength=430,
            ).pack(fill="x", pady=(0, 7 if i < ultimo else 0))

    if pueden == len(pendientes):
        nota = ("SÍ los guarda todos y cierra.  NO cierra sin guardar y "
                "estos cambios se pierden.")
    elif pueden:
        nota = ("SÍ guarda los que se puedan, pero la aplicación NO se "
                "cerrará mientras quede algo marcado con ⚠ (para que no "
                "pierdas nada).  NO cierra sin guardar y se pierden todos.")
    else:
        nota = ("Ninguno se puede guardar todavía. Para no perderlos "
                "vuelve a la aplicación (Escape), resuélvelo y guarda "
                "desde su pestaña.  NO cierra sin guardar y se pierden.")
    tk.Label(
        marco, text=nota, font=("Segoe UI", 9), fg=GRIS_TEXTO, bg=NEGRO,
        anchor="w", justify="left", wraplength=460,
    ).pack(anchor="w", pady=(10, 16))

    barra = tk.Frame(marco, bg=NEGRO)
    barra.pack(fill="x")

    def boton(texto, comando, primario, estado=tk.NORMAL):
        # Enter responde al botón que tenga el foco (no a la ventana), así
        # la tecla hace siempre lo mismo que el botón iluminado
        boton = tk.Button(
            barra, text=texto, command=comando, state=estado,
            font=("Impact", 12),
            fg=NEGRO if primario else NEON,
            bg=NARANJA if primario else GRIS,
            activebackground=NEON if primario else NARANJA,
            activeforeground=NEGRO if primario else BLANCO,
            disabledforeground=GRIS_TEXTO,
            relief="flat", padx=18, pady=7, cursor="hand2",
        )
        if estado != tk.DISABLED:
            boton.bind("<Return>", lambda _e: comando())
        return boton

    guardar = boton(
        "SÍ, GUARDAR", lambda: salir("guardar"), True,
        tk.NORMAL if pueden else tk.DISABLED,
    )
    guardar.pack(side="left")
    descartar = boton("NO, SALIR SIN GUARDAR", lambda: salir("descartar"),
                      False)
    descartar.pack(side="left", padx=(10, 0))

    dialogo.bind("<Escape>", lambda _e: salir(None))

    # centrada sobre la ventana principal, sin salirse de la pantalla
    dialogo.update_idletasks()
    try:
        px, py = parent.winfo_rootx(), parent.winfo_rooty()
        pw, ph = parent.winfo_width(), parent.winfo_height()
    except Exception:
        px = py = pw = ph = 0
    ancho, alto = dialogo.winfo_reqwidth(), dialogo.winfo_reqheight()
    x = px + max(0, (pw - ancho) // 2)
    y = py + max(0, (ph - alto) // 2)
    x = min(x, max(0, dialogo.winfo_screenwidth() - ancho - 20))
    y = min(y, max(0, dialogo.winfo_screenheight() - alto - 60))
    dialogo.geometry(f"+{x}+{y}")

    dialogo.grab_set()
    (guardar if pueden else descartar).focus_set()
    parent.wait_window(dialogo)
    return resultado[0]
