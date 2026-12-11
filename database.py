import json
import sqlite3
from pathlib import Path

from antecedentes_defs import ANTECEDENTES_CAMPOS
from rutas import base_dir
DB_PATH = Path(base_dir()) / "Nutrición_deportiva.db"
MET_CSV_PATH = Path(base_dir()) / "mets.csv"

CAMPOS = [
    "deporte",
    "fecha",
    "nombre",
    "dob",
    "fecha_nacimiento",
    "direccion",
    "genero",
    "peso",
    "talla",
    "telefono",
    "email",
    "facebook",
    "gimnasio",
    "coach",
    "proposito",
]

CAMPOS_ANTROPOMETRIA = [
    "fecha",
    "peso",
    "altura",
    "imc",
    "grasa",
    "grasa_abdominal_kg",
    "masa_muscular",
    "metabolismo_basal",
    "edad_metabolica",
]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_config(clave, predeterminado=""):
    """Lee un valor de la tabla configuracion (membrete, logo, etc.)."""
    with get_connection() as conn:
        fila = conn.execute(
            "SELECT valor FROM configuracion WHERE clave = ?", (clave,)
        ).fetchone()
    return fila[0] if fila else predeterminado


def set_config(clave, valor):
    """Guarda un valor de configuración (texto o bytes para el logo)."""
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO configuracion (clave, valor) VALUES (?, ?)
            ON CONFLICT(clave) DO UPDATE SET valor = excluded.valor
            """,
            (clave, valor),
        )


def init_db():
    with get_connection() as conn:
        columnas = ",\n    ".join(f"{c} TEXT" for c in CAMPOS)
        conn.execute(
            f"""
            CREATE TABLE IF NOT EXISTS pacientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT UNIQUE,
                {columnas},
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        existentes = [
            r[1] for r in conn.execute("PRAGMA table_info(pacientes)").fetchall()
        ]
        if "codigo" not in existentes:
            conn.execute("ALTER TABLE pacientes ADD COLUMN codigo TEXT")
        for columna in CAMPOS:
            if columna not in existentes:
                conn.execute(f"ALTER TABLE pacientes ADD COLUMN {columna} TEXT")

        conn.execute(
            "UPDATE pacientes "
            "SET codigo = 'PAC-' || printf('%04d', id) "
            "WHERE codigo IS NULL OR codigo = ''"
        )

        # Personalización (membrete: nombre, dirección, redes, logo...)
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS configuracion (
                clave TEXT PRIMARY KEY,
                valor
            )
            """
        )

        columnas_antro = ",\n    ".join(
            f"{c} TEXT" for c in CAMPOS_ANTROPOMETRIA
        )
        conn.execute(
            f"""
            CREATE TABLE IF NOT EXISTS antropometria (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                {columnas_antro},
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        # Migración de antropometría en bases creadas con versiones
        # anteriores: quitar las columnas de campos retirados ("Sum 7-8
        # pliegues", Método, Clasificación peso, Problemas y soluciones)
        # y agregar las columnas de campos nuevos.
        retiradas_antro = (
            "sum_pliegues",
            "metodo",
            "clasificacion_peso",
            "problemas_soluciones",
        )
        existentes_antro = [
            r[1]
            for r in conn.execute("PRAGMA table_info(antropometria)").fetchall()
        ]
        for columna in retiradas_antro:
            if columna in existentes_antro:
                try:
                    conn.execute(
                        f"ALTER TABLE antropometria DROP COLUMN {columna}"
                    )
                except sqlite3.Error:
                    # SQLite antiguo sin DROP COLUMN: la columna queda sin uso
                    pass
        for columna in CAMPOS_ANTROPOMETRIA:
            if columna not in existentes_antro:
                conn.execute(
                    f"ALTER TABLE antropometria ADD COLUMN {columna} TEXT"
                )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS perfil_isak (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                datos TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS smae_alimentos (
                id_alimento INTEGER PRIMARY KEY AUTOINCREMENT,
                grupo TEXT,
                alimento TEXT,
                cantidad_sugerida REAL,
                unidad TEXT,
                peso_bruto_g REAL,
                peso_neto_g REAL,
                energia_kcal REAL,
                proteina_g REAL,
                lipidos_g REAL,
                hc_g REAL,
                fibra_g REAL,
                vitamina_a_ug REAL,
                vitamina_c_mg REAL,
                acido_folico_ug REAL,
                hierro_mg REAL,
                potasio_mg REAL,
                calcio_mg REAL,
                sodio_mg REAL,
                azucar_g REAL,
                indice_glucemico REAL,
                carga_glucemica REAL
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS r24h (
                id_registro INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                tiempo_comida TEXT,
                id_alimento INTEGER,
                alimento TEXT,
                grupo TEXT,
                cantidad_equivalentes REAL,
                energia_kcal REAL,
                proteina_g REAL,
                lipidos_g REAL,
                hc_g REAL,
                fibra_g REAL,
                vitamina_a_ug REAL,
                vitamina_c_mg REAL,
                acido_folico_ug REAL,
                hierro_mg REAL,
                potasio_mg REAL,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS formulas (
                id_calculo INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                peso REAL,
                edad REAL,
                sexo TEXT,
                formula TEXT,
                pal REAL,
                horas_no_ejercicio REAL,
                categoria TEXT,
                actividad TEXT,
                mets REAL,
                horas_ejercicio REAL,
                bmr REAL,
                rango_edad TEXT,
                gee REAL,
                eee REAL,
                tee REAL,
                ea REAL,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        # Migración: bases creadas antes de la fórmula seleccionable
        columnas_formulas = [
            r[1] for r in conn.execute("PRAGMA table_info(formulas)").fetchall()
        ]
        if "formula" not in columnas_formulas:
            conn.execute("ALTER TABLE formulas ADD COLUMN formula TEXT")

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS uno_rm (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                fecha TEXT,
                ejercicio TEXT,
                metodo TEXT,
                peso REAL,
                rpe INTEGER,
                repeticiones INTEGER,
                resultado REAL,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS equivalentes (
                id_distribucion INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                tee REAL,
                peso REAL,
                pct_carb REAL,
                pct_prot REAL,
                pct_grasa REAL,
                total_kcal REAL,
                total_prot REAL,
                total_lip REAL,
                total_hc REAL,
                detalle TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS menus (
                id_menu INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER UNIQUE REFERENCES pacientes(id),
                detalle TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime')),
                actualizado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS platillos (
                id_platillo INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT,
                tiempo_comida TEXT,
                ingredientes TEXT,
                totales TEXT,
                imagen_nombre TEXT,
                imagen_blob BLOB,
                creado_en TEXT DEFAULT (datetime('now', 'localtime')),
                actualizado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        columnas_platillos = [
            r[1] for r in conn.execute("PRAGMA table_info(platillos)").fetchall()
        ]
        if "modo_preparacion" not in columnas_platillos:
            conn.execute("ALTER TABLE platillos ADD COLUMN modo_preparacion TEXT")

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS menus_guardados (
                id_menu_guardado INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE,
                kcal INTEGER,
                detalle TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS suplementos (
                id_suplemento INTEGER PRIMARY KEY AUTOINCREMENT,
                categoria TEXT,
                grupo TEXT,
                nombre TEXT,
                posologia TEXT,
                para_que_sirve TEXT,
                cuidados TEXT
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS suplementos_paciente (
                id_seleccion INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                id_suplemento INTEGER REFERENCES suplementos(id_suplemento),
                nombre TEXT,
                categoria TEXT,
                posologia TEXT,
                momento TEXT,
                dosis TEXT,
                notas TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS antecedentes (
                id_antecedentes INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER UNIQUE REFERENCES pacientes(id),
                pat_familiares TEXT,
                pat_personales TEXT,
                pat_alergia_alimentaria TEXT,
                pat_quirurgicos TEXT,
                nopat_tabaco TEXT,
                nopat_alcohol TEXT,
                nopat_drogas TEXT,
                nopat_cafe TEXT,
                nopat_medicamentos TEXT,
                nopat_actividad_fisica TEXT,
                nopat_problemas_intestinales TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime')),
                actualizado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        columnas_antecedentes = [
            r[1]
            for r in conn.execute("PRAGMA table_info(antecedentes)").fetchall()
        ]
        for columna in ANTECEDENTES_CAMPOS:
            if columna not in columnas_antecedentes:
                conn.execute(f"ALTER TABLE antecedentes ADD COLUMN {columna} TEXT")

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS estiramientos (
                id_estiramiento INTEGER PRIMARY KEY AUTOINCREMENT,
                grupo TEXT,
                numero INTEGER,
                nombre TEXT,
                descripcion TEXT,
                musculos TEXT,
                variantes TEXT,
                observaciones TEXT,
                atencion TEXT,
                rotulos TEXT,
                pagina_original INTEGER,
                imagen TEXT
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS estiramientos_paciente (
                id_seleccion INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                id_estiramiento INTEGER REFERENCES estiramientos(id_estiramiento),
                grupo TEXT,
                nombre TEXT,
                momento TEXT,
                duracion TEXT,
                notas TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        # Calentamiento elegido por el paciente (misma lógica que la
        # selección de estiramientos); el catálogo vive en
        # calentamiento_powerlifting.json
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS calentamiento_seleccion (
                id_seleccion INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                num TEXT,
                nombre TEXT,
                zona TEXT,
                equipo TEXT,
                imagen TEXT,
                duracion TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rutinas_ejercicios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                grupo TEXT,
                num TEXT,
                nombre TEXT,
                equipo TEXT,
                imagen_nombre TEXT,
                imagen_blob BLOB,
                descripcion TEXT
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rutinas_paciente (
                id_rutina INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                dia TEXT DEFAULT 'Lunes',
                grupo TEXT,
                num TEXT,
                nombre TEXT,
                equipo TEXT,
                series TEXT,
                repeticiones TEXT,
                descanso_rep TEXT,
                descanso_series TEXT,
                peso TEXT,
                orden INTEGER,
                descanso INTEGER DEFAULT 0,
                notas TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        # rutinas semanales: migra tablas anteriores sin las columnas
        # dia (Lunes..Domingo) y descanso (fila de día de descanso)
        columnas_rutinas = [
            r[1]
            for r in conn.execute("PRAGMA table_info(rutinas_paciente)").fetchall()
        ]
        if "dia" not in columnas_rutinas:
            conn.execute(
                "ALTER TABLE rutinas_paciente ADD COLUMN dia TEXT DEFAULT 'Lunes'"
            )
        if "descanso" not in columnas_rutinas:
            conn.execute(
                "ALTER TABLE rutinas_paciente ADD COLUMN descanso INTEGER DEFAULT 0"
            )
        # nombre de la rutina semanal aplicada (p. ej. "Split 4 días..."):
        # es el nivel raíz del árbol de la rutina del paciente
        if "nombre_semana" not in columnas_rutinas:
            conn.execute(
                "ALTER TABLE rutinas_paciente ADD COLUMN nombre_semana TEXT DEFAULT ''"
            )

        # historial de rutinas semanales guardadas del paciente: cada
        # GUARDAR/APLICAR deja una entrada con la fecha y el detalle
        # completo de la semana (JSON) para volver a cargarla
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rutinas_paciente_historial (
                id_historial INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER REFERENCES pacientes(id),
                nombre_semana TEXT,
                fecha TEXT DEFAULT (datetime('now', 'localtime')),
                detalle TEXT
            )
            """
        )

        # ciclos de entrenamiento (mesociclos y macrociclos): cada ciclo
        # guarda el detalle completo en JSON (bloques de 4 semanas con
        # progresion de carga y deloading en la semana 4); paciente_id
        # NULL = ciclo de la biblioteca del entrenador, comun a todos
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rutinas_ciclos (
                id_ciclo INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE,
                paciente_id INTEGER REFERENCES pacientes(id),
                detalle TEXT,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )

        # rutinas guardadas con nombre (biblioteca del entrenador, común a
        # todos los pacientes): semanal=0 rutina simple (lista de ejercicios
        # con prescripción), semanal=1 rutina semanal (la semana completa,
        # con dia/notas como en rutinas_paciente)
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rutinas_guardadas (
                id_rutina_guardada INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE,
                semanal INTEGER DEFAULT 0,
                creado_en TEXT DEFAULT (datetime('now', 'localtime'))
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS rutinas_guardadas_ejercicios (
                id_detalle INTEGER PRIMARY KEY AUTOINCREMENT,
                rutina_guardada_id INTEGER
                    REFERENCES rutinas_guardadas(id_rutina_guardada),
                dia TEXT,
                orden INTEGER,
                descanso INTEGER DEFAULT 0,
                grupo TEXT,
                num TEXT,
                nombre TEXT,
                equipo TEXT,
                series TEXT,
                repeticiones TEXT,
                descanso_rep TEXT,
                descanso_series TEXT,
                peso TEXT,
                notas TEXT
            )
            """
        )

        try:
            from suplementos_data import cargar_catalogo_suplementos

            cargar_catalogo_suplementos(conn)
        except Exception:
            pass

        try:
            from estiramientos_data import cargar_catalogo_estiramientos

            cargar_catalogo_estiramientos(conn)
        except Exception:
            pass

        try:
            from rutinas_data import cargar_catalogo_rutinas

            cargar_catalogo_rutinas(conn)
        except Exception:
            pass



def generar_codigo(id_paciente):
    return f"PAC-{id_paciente:04d}"


def guardar_paciente(datos: dict):
    with get_connection() as conn:
        cur = conn.execute(
            f"INSERT INTO pacientes ({', '.join(CAMPOS)}) "
            f"VALUES ({', '.join(':' + c for c in CAMPOS)})",
            {c: datos.get(c, "") for c in CAMPOS},
        )
        nuevo_id = cur.lastrowid
        conn.execute(
            "UPDATE pacientes SET codigo = ? WHERE id = ?",
            (generar_codigo(nuevo_id), nuevo_id),
        )
        return nuevo_id


def actualizar_paciente(id_paciente, datos: dict):
    asignaciones = ", ".join(f"{c} = :{c}" for c in CAMPOS)
    with get_connection() as conn:
        conn.execute(
            f"UPDATE pacientes SET {asignaciones} WHERE id = :id_paciente",
            {**{c: datos.get(c, "") for c in CAMPOS}, "id_paciente": id_paciente},
        )


def obtener_paciente(id_paciente):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        fila = conn.execute(
            "SELECT * FROM pacientes WHERE id = ?", (id_paciente,)
        ).fetchone()
        return dict(fila) if fila else None


def guardar_antropometria(datos: dict, paciente_id=None):
    with get_connection() as conn:
        cur = conn.execute(
            f"INSERT INTO antropometria (paciente_id, {', '.join(CAMPOS_ANTROPOMETRIA)}) "
            f"VALUES (:paciente_id, {', '.join(':' + c for c in CAMPOS_ANTROPOMETRIA)})",
            {
                "paciente_id": paciente_id,
                **{c: datos.get(c, "") for c in CAMPOS_ANTROPOMETRIA},
            },
        )
        return cur.lastrowid


def obtener_pacientes():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute("SELECT * FROM pacientes ORDER BY id DESC")
        return [dict(fila) for fila in cur.fetchall()]


def obtener_antropometria():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute("SELECT * FROM antropometria ORDER BY id DESC")
        return cur.fetchall()


def guardar_perfil_isak(paciente_id, datos: dict):
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO perfil_isak (paciente_id, datos) VALUES (?, ?)",
            (paciente_id, json.dumps(datos, ensure_ascii=False)),
        )
        return cur.lastrowid


def obtener_perfil_isak(paciente_id=None):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        if paciente_id is None:
            cur = conn.execute(
                "SELECT * FROM perfil_isak ORDER BY id DESC"
            )
        else:
            cur = conn.execute(
                "SELECT * FROM perfil_isak WHERE paciente_id = ? ORDER BY id DESC",
                (paciente_id,),
            )
        return cur.fetchall()


def recrear_smae_alimentos():
    with get_connection() as conn:
        conn.execute("DELETE FROM smae_alimentos")
        conn.execute(
            "DELETE FROM sqlite_sequence WHERE name = 'smae_alimentos'"
        )


def contar_smae_alimentos():
    with get_connection() as conn:
        return conn.execute(
            "SELECT COUNT(*) FROM smae_alimentos"
        ).fetchone()[0]


def get_smae_grupos():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT grupo, COUNT(*) AS total FROM smae_alimentos "
            "GROUP BY grupo ORDER BY MIN(id_alimento)"
        )
        return [dict(f) for f in cur.fetchall()]


def get_smae_alimentos_por_grupo(grupo):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT * FROM smae_alimentos WHERE grupo = ? ORDER BY alimento",
            (grupo,),
        )
        return [dict(f) for f in cur.fetchall()]


def get_smae_alimento(id_alimento):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        fila = conn.execute(
            "SELECT * FROM smae_alimentos WHERE id_alimento = ?",
            (id_alimento,),
        ).fetchone()
        return dict(fila) if fila else None


def get_smae_buscar(texto):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT * FROM smae_alimentos WHERE alimento LIKE ? "
            "ORDER BY grupo, alimento",
            (f"%{texto}%",),
        )
        return [dict(f) for f in cur.fetchall()]


def insert_r24h(data):
    campos = [
        "paciente_id",
        "tiempo_comida",
        "id_alimento",
        "alimento",
        "grupo",
        "cantidad_equivalentes",
        "energia_kcal",
        "proteina_g",
        "lipidos_g",
        "hc_g",
        "fibra_g",
        "vitamina_a_ug",
        "vitamina_c_mg",
        "acido_folico_ug",
        "hierro_mg",
        "potasio_mg",
    ]
    with get_connection() as conn:
        cur = conn.execute(
            f"INSERT INTO r24h ({', '.join(campos)}) "
            f"VALUES ({', '.join(':' + c for c in campos)})",
            {c: data.get(c, 0) for c in campos},
        )
        return cur.lastrowid


def get_r24h(paciente_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT * FROM r24h WHERE paciente_id = ? ORDER BY id_registro",
            (paciente_id,),
        )
        return [dict(f) for f in cur.fetchall()]


def get_r24h_por_comida(paciente_id, tiempo_comida):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT * FROM r24h WHERE paciente_id = ? AND tiempo_comida = ? "
            "ORDER BY id_registro",
            (paciente_id, tiempo_comida),
        )
        return [dict(f) for f in cur.fetchall()]


def delete_r24h(id_registro):
    with get_connection() as conn:
        conn.execute("DELETE FROM r24h WHERE id_registro = ?", (id_registro,))


def delete_r24h_paciente(paciente_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM r24h WHERE paciente_id = ?", (paciente_id,))


FORMULAS_CAMPOS = [
    "paciente_id",
    "peso",
    "edad",
    "sexo",
    "formula",
    "pal",
    "horas_no_ejercicio",
    "categoria",
    "actividad",
    "mets",
    "horas_ejercicio",
    "bmr",
    "rango_edad",
    "gee",
    "eee",
    "tee",
    "ea",
]


def insert_formulas(data):
    with get_connection() as conn:
        cur = conn.execute(
            f"INSERT INTO formulas ({', '.join(FORMULAS_CAMPOS)}) "
            f"VALUES ({', '.join(':' + c for c in FORMULAS_CAMPOS)})",
            {c: data.get(c) for c in FORMULAS_CAMPOS},
        )
        return cur.lastrowid


def get_formulas(paciente_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT * FROM formulas WHERE paciente_id = ? "
            "ORDER BY id_calculo DESC",
            (paciente_id,),
        )
        return [dict(f) for f in cur.fetchall()]


UNO_RM_CAMPOS = [
    "paciente_id",
    "fecha",
    "ejercicio",
    "metodo",
    "peso",
    "rpe",
    "repeticiones",
    "resultado",
]


def insert_uno_rm(data):
    with get_connection() as conn:
        cur = conn.execute(
            f"INSERT INTO uno_rm ({', '.join(UNO_RM_CAMPOS)}) "
            f"VALUES ({', '.join(':' + c for c in UNO_RM_CAMPOS)})",
            {c: data.get(c) for c in UNO_RM_CAMPOS},
        )
        return cur.lastrowid


def get_uno_rm(paciente_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT * FROM uno_rm WHERE paciente_id = ? ORDER BY id DESC",
            (paciente_id,),
        )
        return [dict(f) for f in cur.fetchall()]


def delete_uno_rm(registro_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM uno_rm WHERE id = ?", (registro_id,))


def delete_formulas_paciente(paciente_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM formulas WHERE paciente_id = ?", (paciente_id,))


EQUIVALENTES_CAMPOS = [
    "paciente_id",
    "tee",
    "peso",
    "pct_carb",
    "pct_prot",
    "pct_grasa",
    "total_kcal",
    "total_prot",
    "total_lip",
    "total_hc",
    "detalle",
]


def insert_equivalentes(data):
    with get_connection() as conn:
        cur = conn.execute(
            f"INSERT INTO equivalentes ({', '.join(EQUIVALENTES_CAMPOS)}) "
            f"VALUES ({', '.join(':' + c for c in EQUIVALENTES_CAMPOS)})",
            {c: data.get(c) for c in EQUIVALENTES_CAMPOS},
        )
        return cur.lastrowid


def get_equivalentes(paciente_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.execute(
            "SELECT * FROM equivalentes WHERE paciente_id = ? "
            "ORDER BY id_distribucion DESC",
            (paciente_id,),
        )
        return [dict(f) for f in cur.fetchall()]


def delete_equivalentes_paciente(paciente_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM equivalentes WHERE paciente_id = ?", (paciente_id,)
        )


def guardar_menu(paciente_id, detalle):
    """Upsert del menú (JSON) de un paciente."""
    with get_connection() as conn:
        existe = conn.execute(
            "SELECT id_menu FROM menus WHERE paciente_id = ?", (paciente_id,)
        ).fetchone()
        if existe:
            conn.execute(
                "UPDATE menus SET detalle = ?, "
                "actualizado_en = datetime('now', 'localtime') "
                "WHERE paciente_id = ?",
                (detalle, paciente_id),
            )
        else:
            conn.execute(
                "INSERT INTO menus (paciente_id, detalle) VALUES (?, ?)",
                (paciente_id, detalle),
            )


def get_menu(paciente_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        fila = conn.execute(
            "SELECT * FROM menus WHERE paciente_id = ?", (paciente_id,)
        ).fetchone()
        return dict(fila) if fila else None


def delete_menu_paciente(paciente_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM menus WHERE paciente_id = ?", (paciente_id,))


# ----------------------------------------------------------------------
# Menús guardados (plantillas por kcal)
# ----------------------------------------------------------------------
def guardar_menu_guardado(nombre, kcal, detalle):
    """Upsert de una plantilla de menú semanal por nombre."""
    with get_connection() as conn:
        fila = conn.execute(
            "SELECT id_menu_guardado FROM menus_guardados WHERE nombre = ?",
            (nombre,),
        ).fetchone()
        if fila:
            conn.execute(
                "UPDATE menus_guardados SET kcal = ?, detalle = ?, "
                "creado_en = datetime('now', 'localtime') "
                "WHERE id_menu_guardado = ?",
                (kcal, detalle, fila[0]),
            )
            return fila[0]
        cur = conn.execute(
            "INSERT INTO menus_guardados (nombre, kcal, detalle) VALUES (?, ?, ?)",
            (nombre, kcal, detalle),
        )
        return cur.lastrowid


def get_menus_guardados():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        filas = conn.execute(
            "SELECT * FROM menus_guardados ORDER BY kcal, nombre"
        ).fetchall()
        return [dict(f) for f in filas]


def delete_menu_guardado(id_menu_guardado):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM menus_guardados WHERE id_menu_guardado = ?",
            (id_menu_guardado,),
        )


# ----------------------------------------------------------------------
# Catálogo de platillos
# ----------------------------------------------------------------------
def guardar_platillo(datos):
    """Upsert de un platillo del catálogo por (nombre, tiempo_comida).

    ingredientes y totales van como JSON; la imagen como blob (opcional:
    si no se pasa una nueva, conserva la guardada).
    """
    with get_connection() as conn:
        fila = conn.execute(
            "SELECT id_platillo FROM platillos "
            "WHERE nombre = ? AND tiempo_comida = ?",
            (datos.get("nombre"), datos.get("tiempo_comida")),
        ).fetchone()
        if fila:
            conn.execute(
                "UPDATE platillos SET ingredientes = ?, totales = ?, "
                "modo_preparacion = ?, "
                "imagen_nombre = COALESCE(?, imagen_nombre), "
                "imagen_blob = COALESCE(?, imagen_blob), "
                "actualizado_en = datetime('now', 'localtime') "
                "WHERE id_platillo = ?",
                (
                    datos.get("ingredientes"),
                    datos.get("totales"),
                    datos.get("modo_preparacion"),
                    datos.get("imagen_nombre"),
                    datos.get("imagen_blob"),
                    fila[0],
                ),
            )
            return fila[0]
        cur = conn.execute(
            "INSERT INTO platillos (nombre, tiempo_comida, ingredientes, "
            "totales, modo_preparacion, imagen_nombre, imagen_blob) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                datos.get("nombre"),
                datos.get("tiempo_comida"),
                datos.get("ingredientes"),
                datos.get("totales"),
                datos.get("modo_preparacion"),
                datos.get("imagen_nombre"),
                datos.get("imagen_blob"),
            ),
        )
        return cur.lastrowid


def actualizar_platillo(id_platillo, datos):
    """Actualiza un platillo del catálogo por id (edición completa desde
    el catálogo: nombre, tiempo, ingredientes, totales, modo e imagen)."""
    with get_connection() as conn:
        conn.execute(
            "UPDATE platillos SET nombre = ?, tiempo_comida = ?, "
            "ingredientes = ?, totales = ?, modo_preparacion = ?, "
            "imagen_nombre = ?, imagen_blob = ?, "
            "actualizado_en = datetime('now', 'localtime') "
            "WHERE id_platillo = ?",
            (
                datos.get("nombre"),
                datos.get("tiempo_comida"),
                datos.get("ingredientes"),
                datos.get("totales"),
                datos.get("modo_preparacion"),
                datos.get("imagen_nombre"),
                datos.get("imagen_blob"),
                id_platillo,
            ),
        )


def get_platillos_resumen():
    """Nombre, tiempo e ingredientes de todo el catálogo (sin imagen), para
    el autocompletado del campo Platillo."""
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        filas = conn.execute(
            "SELECT id_platillo, nombre, tiempo_comida, ingredientes "
            "FROM platillos ORDER BY nombre"
        ).fetchall()
    return [dict(f) for f in filas]


def get_platillos(tiempo_comida=None):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        if tiempo_comida:
            filas = conn.execute(
                "SELECT * FROM platillos WHERE tiempo_comida = ? ORDER BY nombre",
                (tiempo_comida,),
            ).fetchall()
        else:
            filas = conn.execute(
                "SELECT * FROM platillos ORDER BY tiempo_comida, nombre"
            ).fetchall()
    return [dict(f) for f in filas]


def get_platillo(id_platillo):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        fila = conn.execute(
            "SELECT * FROM platillos WHERE id_platillo = ?", (id_platillo,)
        ).fetchone()
    return dict(fila) if fila else None


def delete_platillo(id_platillo):
    with get_connection() as conn:
        conn.execute("DELETE FROM platillos WHERE id_platillo = ?", (id_platillo,))


def cargar_mets():
    """Lee mets.csv (Compendio 2011) y devuelve lista de dicts."""
    import csv

    if not MET_CSV_PATH.exists():
        return []
    with MET_CSV_PATH.open("r", encoding="utf-8") as f:
        return [
            {
                "codigo": fila["codigo"],
                "mets": float(fila["mets"]),
                "categoria": fila["categoria"],
                "actividad": fila["actividad"],
            }
            for fila in csv.DictReader(f)
        ]


def get_mets_categorias():
    categorias = []
    for m in cargar_mets():
        if m["categoria"] not in categorias:
            categorias.append(m["categoria"])
    return sorted(categorias)


def get_mets_por_categoria(categoria):
    return [m for m in cargar_mets() if m["categoria"] == categoria]


# ----------------------------------------------------------------------
# Suplementos
# ----------------------------------------------------------------------
def get_suplementos_categorias():
    with get_connection() as conn:
        filas = conn.execute(
            "SELECT DISTINCT categoria FROM suplementos ORDER BY categoria"
        ).fetchall()
    return [f[0] for f in filas]


def get_suplementos_grupos():
    with get_connection() as conn:
        filas = conn.execute(
            "SELECT DISTINCT grupo FROM suplementos ORDER BY grupo"
        ).fetchall()
    return [f[0] for f in filas]


def get_suplementos(categoria=None, grupo=None):
    sql = "SELECT * FROM suplementos WHERE 1=1"
    params = []
    if categoria:
        sql += " AND categoria = ?"
        params.append(categoria)
    if grupo:
        sql += " AND grupo = ?"
        params.append(grupo)
    sql += " ORDER BY categoria, nombre"
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        filas = conn.execute(sql, params).fetchall()
    return [dict(f) for f in filas]


def get_suplemento(id_suplemento):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        fila = conn.execute(
            "SELECT * FROM suplementos WHERE id_suplemento = ?",
            (id_suplemento,),
        ).fetchone()
    return dict(fila) if fila else None


def insert_suplemento_paciente(data):
    campos = [
        "paciente_id",
        "id_suplemento",
        "nombre",
        "categoria",
        "posologia",
        "momento",
        "dosis",
        "notas",
    ]
    with get_connection() as conn:
        cur = conn.execute(
            f"INSERT INTO suplementos_paciente ({', '.join(campos)}) "
            f"VALUES ({', '.join(':' + c for c in campos)})",
            {c: data.get(c) for c in campos},
        )
        return cur.lastrowid


def get_suplementos_paciente(paciente_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        filas = conn.execute(
            "SELECT * FROM suplementos_paciente WHERE paciente_id = ? "
            "ORDER BY id_seleccion",
            (paciente_id,),
        ).fetchall()
    return [dict(f) for f in filas]


def delete_suplemento_paciente(id_seleccion):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM suplementos_paciente WHERE id_seleccion = ?",
            (id_seleccion,),
        )


def delete_suplementos_paciente(paciente_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM suplementos_paciente WHERE paciente_id = ?",
            (paciente_id,),
        )


def contar_suplementos():
    with get_connection() as conn:
        return conn.execute("SELECT COUNT(*) FROM suplementos").fetchone()[0]


# ----------------------------------------------------------------------
# Rutinas (catálogo de ejercicios)
# ----------------------------------------------------------------------
def get_rutinas_ejercicios(grupo="hombros"):
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        filas = conn.execute(
            "SELECT * FROM rutinas_ejercicios WHERE grupo = ? ORDER BY num",
            (grupo,),
        ).fetchall()
    finally:
        conn.close()
    return [dict(f) for f in filas]


def get_rutina_ejercicio(grupo, num):
    """Ficha del catálogo (imagen y descripción) de un ejercicio."""
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        fila = conn.execute(
            "SELECT * FROM rutinas_ejercicios WHERE grupo = ? AND num = ?",
            (grupo, str(num)),
        ).fetchone()
    finally:
        conn.close()
    return dict(fila) if fila else None


def contar_rutinas_ejercicios(grupo="hombros"):
    conn = get_connection()
    try:
        return conn.execute(
            "SELECT COUNT(*) FROM rutinas_ejercicios WHERE grupo = ?", (grupo,)
        ).fetchone()[0]
    finally:
        conn.close()


def get_rutinas_grupos():
    """Grupos musculares cargados en el catalogo, con su numero de ejercicios."""
    conn = get_connection()
    try:
        filas = conn.execute(
            "SELECT grupo, COUNT(*) FROM rutinas_ejercicios GROUP BY grupo"
        ).fetchall()
    finally:
        conn.close()
    return [{"grupo": grupo, "total": total} for grupo, total in filas]


def get_rutinas_paciente(paciente_id, grupo=None):
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        sql = "SELECT * FROM rutinas_paciente WHERE paciente_id = ?"
        parametros = [paciente_id]
        if grupo:
            sql += " AND grupo = ?"
            parametros.append(grupo)
        sql += (
            " ORDER BY CASE dia WHEN 'Lunes' THEN 1 WHEN 'Martes' THEN 2"
            " WHEN 'Miércoles' THEN 3 WHEN 'Jueves' THEN 4 WHEN 'Viernes' THEN 5"
            " WHEN 'Sábado' THEN 6 WHEN 'Domingo' THEN 7 ELSE 8 END,"
            " orden, id_rutina"
        )
        filas = conn.execute(sql, parametros).fetchall()
    finally:
        conn.close()
    return [dict(f) for f in filas]


def contar_rutinas_paciente(paciente_id):
    conn = get_connection()
    try:
        return conn.execute(
            "SELECT COUNT(*) FROM rutinas_paciente WHERE paciente_id = ?",
            (paciente_id,),
        ).fetchone()[0]
    finally:
        conn.close()


def insert_rutina_paciente(datos):
    conn = get_connection()
    try:
        # el orden es por día: cada día numera sus ejercicios 1..n
        orden = conn.execute(
            "SELECT COALESCE(MAX(orden), 0) + 1 FROM rutinas_paciente "
            "WHERE paciente_id = ? AND dia = ?",
            (datos["paciente_id"], datos.get("dia") or "Lunes"),
        ).fetchone()[0]
        cur = conn.execute(
            "INSERT INTO rutinas_paciente (paciente_id, dia, grupo, num, nombre, "
            "equipo, series, repeticiones, descanso_rep, descanso_series, peso, "
            "orden, descanso, notas) "
            "VALUES (:paciente_id, :dia, :grupo, :num, :nombre, :equipo, :series, "
            ":repeticiones, :descanso_rep, :descanso_series, :peso, :orden, "
            ":descanso, :notas)",
            {
                "paciente_id": datos["paciente_id"],
                "dia": datos.get("dia") or "Lunes",
                "grupo": datos.get("grupo"),
                "num": datos.get("num"),
                "nombre": datos.get("nombre"),
                "equipo": datos.get("equipo"),
                "series": datos.get("series"),
                "repeticiones": datos.get("repeticiones"),
                "descanso_rep": datos.get("descanso_rep"),
                "descanso_series": datos.get("descanso_series"),
                "peso": datos.get("peso"),
                "orden": orden,
                "descanso": 1 if datos.get("descanso") else 0,
                "notas": datos.get("notas"),
            },
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def marcar_descanso(paciente_id, dia):
    """Deja el día como descanso: borra sus ejercicios e inserta la fila
    única de descanso."""
    conn = get_connection()
    try:
        conn.execute(
            "DELETE FROM rutinas_paciente WHERE paciente_id = ? AND dia = ?",
            (paciente_id, dia),
        )
        conn.execute(
            "INSERT INTO rutinas_paciente (paciente_id, dia, nombre, descanso, orden, notas) "
            "VALUES (?, ?, 'Descanso', 1, 1, '')",
            (paciente_id, dia),
        )
        conn.commit()
    finally:
        conn.close()


def quitar_descanso(paciente_id, dia):
    """Elimina la marca de descanso del día (si existe)."""
    conn = get_connection()
    try:
        conn.execute(
            "DELETE FROM rutinas_paciente "
            "WHERE paciente_id = ? AND dia = ? AND descanso = 1",
            (paciente_id, dia),
        )
        conn.commit()
    finally:
        conn.close()


def delete_rutina_dia(paciente_id, dia):
    """Borra todos los ejercicios de un día de la rutina del paciente
    (para reemplazarlos al cambiar la sesión del día)."""
    conn = get_connection()
    try:
        conn.execute(
            "DELETE FROM rutinas_paciente WHERE paciente_id = ? AND dia = ?",
            (paciente_id, dia),
        )
        conn.commit()
    finally:
        conn.close()


def marcar_semana_aplicada(paciente_id, nombre_semana):
    """Etiqueta todas las filas de la rutina del paciente con el nombre
    de la rutina semanal aplicada: es el nivel raíz del árbol de la
    semana que se muestra en la sub-pestaña Rutina."""
    conn = get_connection()
    try:
        conn.execute(
            "UPDATE rutinas_paciente SET nombre_semana = ? WHERE paciente_id = ?",
            (nombre_semana or "", paciente_id),
        )
        conn.commit()
    finally:
        conn.close()


def delete_rutina_paciente(id_rutina):
    conn = get_connection()
    try:
        conn.execute("DELETE FROM rutinas_paciente WHERE id_rutina = ?", (id_rutina,))
        conn.commit()
    finally:
        conn.close()


def actualizar_rutina_paciente(id_rutina, paciente_id, datos):
    """Actualiza la prescripción de un ejercicio de la rutina (series,
    repeticiones, descansos y peso) conservando su día y su orden. El
    doble filtro (id_rutina + paciente_id) garantiza que la edición solo
    toque la rutina propia del paciente activo y jamás la de otros."""
    conn = get_connection()
    try:
        conn.execute(
            "UPDATE rutinas_paciente SET series = :series, "
            "repeticiones = :repeticiones, descanso_rep = :descanso_rep, "
            "descanso_series = :descanso_series, peso = :peso "
            "WHERE id_rutina = :id_rutina AND paciente_id = :paciente_id",
            {
                "id_rutina": id_rutina,
                "paciente_id": paciente_id,
                "series": datos.get("series"),
                "repeticiones": datos.get("repeticiones"),
                "descanso_rep": datos.get("descanso_rep"),
                "descanso_series": datos.get("descanso_series"),
                "peso": datos.get("peso"),
            },
        )
        conn.commit()
    finally:
        conn.close()


def delete_rutinas_paciente(paciente_id):
    conn = get_connection()
    try:
        conn.execute("DELETE FROM rutinas_paciente WHERE paciente_id = ?", (paciente_id,))
        conn.commit()
    finally:
        conn.close()


# ----------------------------------------------------------------------
# Rutinas guardadas con nombre (biblioteca del entrenador). semanal=0
# guarda una rutina simple (lista de ejercicios con su prescripción,
# sin días); semanal=1 guarda la semana completa (dia/orden/descanso/
# notas de sesión, igual que rutinas_paciente). El guardado es upsert
# por nombre: guardar de nuevo el mismo nombre reemplaza su contenido.
# ----------------------------------------------------------------------

ORDEN_DIAS_SQL = (
    "CASE dia WHEN 'Lunes' THEN 1 WHEN 'Martes' THEN 2"
    " WHEN 'Miércoles' THEN 3 WHEN 'Jueves' THEN 4 WHEN 'Viernes' THEN 5"
    " WHEN 'Sábado' THEN 6 WHEN 'Domingo' THEN 7 ELSE 8 END"
)


def guardar_rutina_historial(paciente_id, nombre_semana, detalle):
    """Deja en el historial una copia de la rutina semanal guardada
    del paciente (detalle = JSON con los 7 días)."""
    conn = get_connection()
    try:
        cur = conn.execute(
            "INSERT INTO rutinas_paciente_historial "
            "(paciente_id, nombre_semana, detalle) VALUES (?, ?, ?)",
            (paciente_id, nombre_semana, detalle),
        )
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


def get_rutinas_historial(paciente_id):
    """Rutinas semanales guardadas del paciente, la más reciente
    primero, con el número de ejercicios y días del detalle."""
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        filas = conn.execute(
            "SELECT id_historial, nombre_semana, fecha, detalle "
            "FROM rutinas_paciente_historial WHERE paciente_id = ? "
            "ORDER BY id_historial DESC",
            (paciente_id,),
        ).fetchall()
        salida = []
        for f in filas:
            try:
                dias = json.loads(f["detalle"] or "[]")
            except (json.JSONDecodeError, TypeError):
                dias = []
            salida.append({
                "id_historial": f["id_historial"],
                "nombre_semana": f["nombre_semana"],
                "fecha": f["fecha"],
                "ejercicios": sum(
                    len(d.get("ejercicios") or []) for d in dias
                ),
                "dias": sum(1 for d in dias if d.get("sesion")),
            })
        return salida
    finally:
        conn.close()


def get_rutina_historial(id_historial):
    """Una entrada del historial con su detalle ya parseado."""
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        f = conn.execute(
            "SELECT * FROM rutinas_paciente_historial WHERE id_historial = ?",
            (id_historial,),
        ).fetchone()
        if not f:
            return None
        try:
            dias = json.loads(f["detalle"] or "[]")
        except (json.JSONDecodeError, TypeError):
            dias = []
        return {
            "id_historial": f["id_historial"],
            "paciente_id": f["paciente_id"],
            "nombre_semana": f["nombre_semana"],
            "fecha": f["fecha"],
            "dias": dias,
        }
    finally:
        conn.close()


def delete_rutina_historial(id_historial):
    """Elimina del historial una rutina semanal guardada del paciente
    (la rutina activa en rutinas_paciente no se toca)."""
    conn = get_connection()
    try:
        conn.execute(
            "DELETE FROM rutinas_paciente_historial WHERE id_historial = ?",
            (id_historial,),
        )
        conn.commit()
    finally:
        conn.close()


def guardar_rutina_guardada(nombre, semanal, ejercicios):
    """Guarda una rutina con nombre (upsert por nombre). ejercicios es una
    lista de dicts con las columnas de rutinas_guardadas_ejercicios. En
    semanales el orden se numera por día (cada día 1..n) si no viene."""
    nombre = (nombre or "").strip()
    conn = get_connection()
    try:
        fila = conn.execute(
            "SELECT id_rutina_guardada FROM rutinas_guardadas WHERE nombre = ?",
            (nombre,),
        ).fetchone()
        if fila:
            id_guardada = fila[0]
            conn.execute(
                "DELETE FROM rutinas_guardadas_ejercicios WHERE rutina_guardada_id = ?",
                (id_guardada,),
            )
            conn.execute(
                "UPDATE rutinas_guardadas SET semanal = ? WHERE id_rutina_guardada = ?",
                (1 if semanal else 0, id_guardada),
            )
        else:
            cur = conn.execute(
                "INSERT INTO rutinas_guardadas (nombre, semanal) VALUES (?, ?)",
                (nombre, 1 if semanal else 0),
            )
            id_guardada = cur.lastrowid
        contador_por_dia = {}
        for posicion, datos in enumerate(ejercicios, start=1):
            dia = datos.get("dia") if semanal else None
            if semanal and "orden" not in datos:
                contador_por_dia[dia] = contador_por_dia.get(dia, 0) + 1
            conn.execute(
                "INSERT INTO rutinas_guardadas_ejercicios "
                "(rutina_guardada_id, dia, orden, descanso, grupo, num, nombre, "
                "equipo, series, repeticiones, descanso_rep, descanso_series, "
                "peso, notas) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    id_guardada,
                    dia,
                    datos.get("orden")
                    if "orden" in datos
                    else contador_por_dia.get(dia, posicion),
                    1 if datos.get("descanso") else 0,
                    datos.get("grupo"),
                    datos.get("num"),
                    datos.get("nombre"),
                    datos.get("equipo"),
                    datos.get("series"),
                    datos.get("repeticiones"),
                    datos.get("descanso_rep"),
                    datos.get("descanso_series"),
                    datos.get("peso"),
                    datos.get("notas"),
                ),
            )
        conn.commit()
        return id_guardada
    finally:
        conn.close()


def get_rutinas_guardadas(semanal=None):
    """Cabeceras de las rutinas guardadas con conteos (nº de ejercicios y,
    en semanales, nº de días con ejercicios). semanal filtra por tipo."""
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        sql = (
            "SELECT g.*, "
            "(SELECT COUNT(*) FROM rutinas_guardadas_ejercicios e "
            " WHERE e.rutina_guardada_id = g.id_rutina_guardada"
            "   AND NOT e.descanso) AS ejercicios, "
            "(SELECT COUNT(DISTINCT e.dia) FROM rutinas_guardadas_ejercicios e "
            " WHERE e.rutina_guardada_id = g.id_rutina_guardada"
            "   AND NOT e.descanso) AS dias "
            "FROM rutinas_guardadas g"
        )
        parametros = []
        if semanal is not None:
            sql += " WHERE g.semanal = ?"
            parametros.append(1 if semanal else 0)
        sql += " ORDER BY g.nombre"
        filas = conn.execute(sql, parametros).fetchall()
    finally:
        conn.close()
    return [dict(f) for f in filas]


def get_rutina_guardada(id_rutina_guardada):
    """Una rutina guardada: cabecera + sus ejercicios. Los semanales se
    ordenan por día de la semana (Lunes→Domingo, descansos incluidos) y
    orden; las simples por orden de captura."""
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        cabecera = conn.execute(
            "SELECT * FROM rutinas_guardadas WHERE id_rutina_guardada = ?",
            (id_rutina_guardada,),
        ).fetchone()
        if cabecera is None:
            return None
        ejercicios = conn.execute(
            "SELECT * FROM rutinas_guardadas_ejercicios "
            "WHERE rutina_guardada_id = ? "
            "ORDER BY " + ORDEN_DIAS_SQL + ", orden, id_detalle",
            (id_rutina_guardada,),
        ).fetchall()
    finally:
        conn.close()
    rutina = dict(cabecera)
    rutina["ejercicios"] = [dict(f) for f in ejercicios]
    return rutina


def delete_rutina_guardada(id_rutina_guardada):
    """Borra una rutina guardada y su detalle."""
    conn = get_connection()
    try:
        conn.execute(
            "DELETE FROM rutinas_guardadas_ejercicios WHERE rutina_guardada_id = ?",
            (id_rutina_guardada,),
        )
        conn.execute(
            "DELETE FROM rutinas_guardadas WHERE id_rutina_guardada = ?",
            (id_rutina_guardada,),
        )
        conn.commit()
    finally:
        conn.close()


# ----------------------------------------------------------------------
# Estiramientos (catálogo + selección por paciente)
# ----------------------------------------------------------------------
def get_estiramientos_grupos():
    with get_connection() as conn:
        filas = conn.execute(
            "SELECT grupo, MIN(numero) as m FROM estiramientos "
            "GROUP BY grupo ORDER BY m"
        ).fetchall()
    return [f[0] for f in filas]


def get_estiramientos(grupo=None):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        if grupo:
            filas = conn.execute(
                "SELECT * FROM estiramientos WHERE grupo = ? ORDER BY numero",
                (grupo,),
            ).fetchall()
        else:
            filas = conn.execute(
                "SELECT * FROM estiramientos ORDER BY numero"
            ).fetchall()
    return [dict(f) for f in filas]


def get_estiramiento(id_estiramiento):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        fila = conn.execute(
            "SELECT * FROM estiramientos WHERE id_estiramiento = ?",
            (id_estiramiento,),
        ).fetchone()
    return dict(fila) if fila else None


def insert_estiramiento_paciente(data):
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO estiramientos_paciente "
            "(paciente_id, id_estiramiento, grupo, nombre, momento, duracion, "
            "notas) VALUES (:paciente_id, :id_estiramiento, :grupo, :nombre, "
            ":momento, :duracion, :notas)",
            data,
        )
        return cur.lastrowid


def get_estiramientos_paciente(paciente_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        filas = conn.execute(
            "SELECT e.*, s.id_seleccion, s.momento, s.duracion, s.notas "
            "FROM estiramientos_paciente s "
            "LEFT JOIN estiramientos e "
            "ON e.id_estiramiento = s.id_estiramiento "
            "WHERE s.paciente_id = ? ORDER BY s.id_seleccion",
            (paciente_id,),
        ).fetchall()
    return [dict(f) for f in filas]


def delete_estiramiento_paciente(id_seleccion):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM estiramientos_paciente WHERE id_seleccion = ?",
            (id_seleccion,),
        )


def delete_estiramientos_paciente(paciente_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM estiramientos_paciente WHERE paciente_id = ?",
            (paciente_id,),
        )


def _asegurar_tabla_calentamiento(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS calentamiento_paciente ("
        "paciente_id INTEGER, num TEXT, orden INTEGER, duracion TEXT, "
        "PRIMARY KEY (paciente_id, num))"
    )


def get_calentamiento_paciente(paciente_id):
    """MODELO VIEJO: orden y duración ajustados para el catálogo completo.
    Solo se usa para convertir a un paciente a la selección (ver
    migrar_calentamiento_paciente)."""
    with get_connection() as conn:
        _asegurar_tabla_calentamiento(conn)
        conn.row_factory = sqlite3.Row
        filas = conn.execute(
            "SELECT num, orden, duracion FROM calentamiento_paciente "
            "WHERE paciente_id = ?",
            (paciente_id,),
        ).fetchall()
    return {
        str(f["num"]): {"orden": f["orden"], "duracion": f["duracion"]}
        for f in filas
    }


def guardar_calentamiento_item(paciente_id, num, orden, duracion):
    """MODELO VIEJO: guarda un ajuste de la tabla calentamiento_paciente."""
    with get_connection() as conn:
        _asegurar_tabla_calentamiento(conn)
        conn.execute(
            "INSERT INTO calentamiento_paciente (paciente_id, num, orden, duracion) "
            "VALUES (?, ?, ?, ?) "
            "ON CONFLICT(paciente_id, num) DO UPDATE SET "
            "orden = excluded.orden, duracion = excluded.duracion",
            (paciente_id, str(num), int(orden), duracion),
        )


# ----------------------------------------------------------------------
# Calentamiento: selección del paciente (como estiramientos_paciente)
# ----------------------------------------------------------------------
def _asegurar_tabla_calentamiento_seleccion(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS calentamiento_seleccion ("
        "id_seleccion INTEGER PRIMARY KEY AUTOINCREMENT, "
        "paciente_id INTEGER REFERENCES pacientes(id), "
        "num TEXT, nombre TEXT, zona TEXT, equipo TEXT, imagen TEXT, "
        "duracion TEXT, "
        "creado_en TEXT DEFAULT (datetime('now', 'localtime')))"
    )


def insert_calentamiento_seleccion(data):
    """Añade un ejercicio al calentamiento del paciente. `data` lleva
    paciente_id, num, nombre, zona, equipo, imagen y duracion (los datos
    del ejercicio se copian del catálogo, como en los estiramientos)."""
    with get_connection() as conn:
        _asegurar_tabla_calentamiento_seleccion(conn)
        cur = conn.execute(
            "INSERT INTO calentamiento_seleccion "
            "(paciente_id, num, nombre, zona, equipo, imagen, duracion) "
            "VALUES (:paciente_id, :num, :nombre, :zona, :equipo, :imagen, "
            ":duracion)",
            data,
        )
        return cur.lastrowid


def get_calentamiento_seleccion(paciente_id):
    """Ejercicios del calentamiento del paciente, en el orden en que se
    añadieron."""
    with get_connection() as conn:
        _asegurar_tabla_calentamiento_seleccion(conn)
        conn.row_factory = sqlite3.Row
        filas = conn.execute(
            "SELECT * FROM calentamiento_seleccion WHERE paciente_id = ? "
            "ORDER BY id_seleccion",
            (paciente_id,),
        ).fetchall()
    return [dict(f) for f in filas]


def delete_calentamiento_seleccion(id_seleccion):
    with get_connection() as conn:
        _asegurar_tabla_calentamiento_seleccion(conn)
        conn.execute(
            "DELETE FROM calentamiento_seleccion WHERE id_seleccion = ?",
            (id_seleccion,),
        )


def delete_calentamiento_seleccion_paciente(paciente_id):
    with get_connection() as conn:
        _asegurar_tabla_calentamiento_seleccion(conn)
        conn.execute(
            "DELETE FROM calentamiento_seleccion WHERE paciente_id = ?",
            (paciente_id,),
        )


def migrar_calentamiento_paciente(paciente_id, catalogo):
    """Convierte a la selección a un paciente que todavía solo tiene el
    orden o la duración ajustados en la tabla vieja. Antes su calentamiento
    impreso era el catálogo COMPLETO con esos ajustes: la selección queda
    igual —todas las fichas de `catalogo`, en su orden efectivo y con su
    duración— y los ajustes viejos se borran para no convertirlos dos veces
    (si el paciente vacía su selección no vuelven a aparecer). Devuelve la
    selección ya convertida, o [] si el paciente no tenía ajustes."""
    with get_connection() as conn:
        _asegurar_tabla_calentamiento(conn)
        _asegurar_tabla_calentamiento_seleccion(conn)
        filas = conn.execute(
            "SELECT num, orden, duracion FROM calentamiento_paciente "
            "WHERE paciente_id = ?",
            (paciente_id,),
        ).fetchall()
        if not filas:
            return []
        ajustes = {str(f[0]): (f[1], f[2]) for f in filas}
        plan = []
        for ficha in catalogo:
            num = str(ficha.get("num"))
            if num in ajustes:
                orden, duracion = ajustes[num]
                plan.append((
                    int(orden or 0), num,
                    duracion or ficha.get("duracion", ""), ficha,
                ))
            else:
                plan.append((
                    int(ficha.get("orden", 0) or 0), num,
                    ficha.get("duracion", ""), ficha,
                ))
        plan.sort(key=lambda p: (p[0], p[1]))
        for _orden, num, duracion, ficha in plan:
            conn.execute(
                "INSERT INTO calentamiento_seleccion "
                "(paciente_id, num, nombre, zona, equipo, imagen, duracion) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    paciente_id, num, ficha.get("nombre"), ficha.get("zona"),
                    ficha.get("equipo"), ficha.get("imagen"), duracion,
                ),
            )
        conn.execute(
            "DELETE FROM calentamiento_paciente WHERE paciente_id = ?",
            (paciente_id,),
        )
    return get_calentamiento_seleccion(paciente_id)


def contar_estiramientos():
    with get_connection() as conn:
        return conn.execute("SELECT COUNT(*) FROM estiramientos").fetchone()[0]


# ----------------------------------------------------------------------
# Antecedentes (patológicos y no patológicos)
# ----------------------------------------------------------------------
# ANTECEDENTES_CAMPOS se define en antecedentes_defs.py (fuente unica
# compartida con la pestana Antecedentes y el reporte imprimible).


def guardar_antecedentes(paciente_id, datos: dict):
    """Upsert de los antecedentes patológicos y no patológicos de un paciente."""
    with get_connection() as conn:
        existe = conn.execute(
            "SELECT id_antecedentes FROM antecedentes WHERE paciente_id = ?",
            (paciente_id,),
        ).fetchone()
        valores = {c: datos.get(c, "") for c in ANTECEDENTES_CAMPOS}
        if existe:
            asignaciones = ", ".join(f"{c} = :{c}" for c in ANTECEDENTES_CAMPOS)
            conn.execute(
                f"UPDATE antecedentes SET {asignaciones}, "
                "actualizado_en = datetime('now', 'localtime') "
                "WHERE paciente_id = :paciente_id",
                {**valores, "paciente_id": paciente_id},
            )
        else:
            columnas = ", ".join(["paciente_id"] + ANTECEDENTES_CAMPOS)
            marcas = ", ".join([":paciente_id"] + [f":{c}" for c in ANTECEDENTES_CAMPOS])
            conn.execute(
                f"INSERT INTO antecedentes ({columnas}) VALUES ({marcas})",
                {**valores, "paciente_id": paciente_id},
            )


def get_antecedentes(paciente_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        fila = conn.execute(
            "SELECT * FROM antecedentes WHERE paciente_id = ?", (paciente_id,)
        ).fetchone()
    return dict(fila) if fila else None


def delete_antecedentes_paciente(paciente_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM antecedentes WHERE paciente_id = ?", (paciente_id,)
        )


def guardar_rutina_ciclo(nombre, detalle, paciente_id=None):
    """Guarda un ciclo (mesociclo o macrociclo) con nombre (upsert por
    nombre). detalle = JSON con bloques de 4 semanas y notas. Si el ciclo
    se genera para un paciente se guarda con su paciente_id (la biblioteca
    del entrenador usa paciente_id NULL); al re-guardar se conserva el
    paciente_id que ya tuviera si no se pasa uno nuevo."""
    nombre = (nombre or "").strip()
    conn = get_connection()
    try:
        fila = conn.execute(
            "SELECT id_ciclo, paciente_id FROM rutinas_ciclos WHERE nombre = ?",
            (nombre,),
        ).fetchone()
        if fila:
            conn.execute(
                "UPDATE rutinas_ciclos SET detalle = ?, paciente_id = ? "
                "WHERE id_ciclo = ?",
                (
                    json.dumps(detalle, ensure_ascii=False),
                    paciente_id if paciente_id else fila[1],
                    fila[0],
                ),
            )
            id_ciclo = fila[0]
        else:
            cur = conn.execute(
                "INSERT INTO rutinas_ciclos (nombre, paciente_id, detalle) "
                "VALUES (?, ?, ?)",
                (
                    nombre,
                    paciente_id,
                    json.dumps(detalle, ensure_ascii=False),
                ),
            )
            id_ciclo = cur.lastrowid
        conn.commit()
        return id_ciclo
    finally:
        conn.close()


def get_rutinas_ciclos(paciente_id=None):
    """Lista de ciclos guardados: los de la biblioteca (paciente_id NULL)
    y, si se pasa paciente_id, también los suyos. Con resumen del detalle
    (bloques y semanas) para el selector."""
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        if paciente_id:
            filas = conn.execute(
                "SELECT * FROM rutinas_ciclos "
                "WHERE paciente_id IS NULL OR paciente_id = ? "
                "ORDER BY nombre",
                (paciente_id,),
            ).fetchall()
        else:
            filas = conn.execute(
                "SELECT * FROM rutinas_ciclos WHERE paciente_id IS NULL "
                "ORDER BY nombre"
            ).fetchall()
    finally:
        conn.close()
    salida = []
    for f in filas:
        try:
            detalle = json.loads(f["detalle"] or "{}")
        except (json.JSONDecodeError, TypeError):
            detalle = {}
        bloques = detalle.get("bloques") or []
        salida.append({
            "id_ciclo": f["id_ciclo"],
            "nombre": f["nombre"],
            "paciente_id": f["paciente_id"],
            "creado_en": f["creado_en"],
            "base": detalle.get("base", ""),
            "objetivo": detalle.get("objetivo", ""),
            "bloques": len(bloques),
            "semanas": sum(len(b.get("semanas") or []) for b in bloques),
        })
    return salida


def get_rutina_ciclo(id_ciclo):
    """Un ciclo con su detalle ya parseado (bloques, semanas y notas)."""
    conn = get_connection()
    try:
        conn.row_factory = sqlite3.Row
        f = conn.execute(
            "SELECT * FROM rutinas_ciclos WHERE id_ciclo = ?", (id_ciclo,)
        ).fetchone()
        if not f:
            return None
    finally:
        conn.close()
    try:
        detalle = json.loads(f["detalle"] or "{}")
    except (json.JSONDecodeError, TypeError):
        detalle = {}
    return {
        "id_ciclo": f["id_ciclo"],
        "nombre": f["nombre"],
        "paciente_id": f["paciente_id"],
        "creado_en": f["creado_en"],
        "detalle": detalle,
    }


def delete_rutina_ciclo(id_ciclo):
    conn = get_connection()
    try:
        conn.execute(
            "DELETE FROM rutinas_ciclos WHERE id_ciclo = ?", (id_ciclo,)
        )
        conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
    print(f"Base de datos creada: {DB_PATH}")
