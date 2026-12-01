# Importamos date y datetime para calcular rachas diarias y serializar fechas.
from datetime import date, datetime
# Importamos pymysql y DictCursor para recibir filas como diccionarios.
import pymysql
from pymysql.cursors import DictCursor
# Importamos la configuración de conexión y temas del ajolote.
from config import Config


def obtener_conexion():
    # Configuramos los parámetros de conexión hacia MySQL.
    params = {
        "host": Config.DB_HOST,
        "port": Config.DB_PORT,
        "user": Config.DB_USER,
        "password": Config.DB_PASSWORD,
        "database": Config.DB_NAME,
        "charset": "utf8mb4",
        "cursorclass": DictCursor,
        "autocommit": False,
    }
    # Si la base de datos en la nube exige SSL, activamos TLS.
    if Config.DB_SSL:
        params["ssl"] = {}
    return pymysql.connect(**params)


def registrar_o_actualizar_usuario(nombre: str, moneda: str = "$", pin: str = ""):
    # Eliminamos espacios innecesarios al inicio y final del nombre.
    nombre_limpio = nombre.strip()
    pin_limpio = str(pin).strip()
    
    # Validación básica del PIN
    if not pin_limpio:
        raise ValueError("El PIN es obligatorio.")
        
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            # Buscamos si ya existe un usuario con ese nombre.
            cur.execute(
                "SELECT id_usuario, pin FROM usuarios WHERE LOWER(nombre) = LOWER(%s) LIMIT 1",
                (nombre_limpio,),
            )
            existente = cur.fetchone()

            if existente:
                # NUEVO: Si el usuario ya existe, verificamos que el PIN coincida.
                pin_guardado = existente.get("pin")
                if pin_guardado and str(pin_guardado) != pin_limpio:
                    raise ValueError("PIN incorrecto. Intenta de nuevo.")
                
                # Si el usuario existía pero no tenía PIN (migración), se lo asignamos.
                if not pin_guardado:
                    cur.execute("UPDATE usuarios SET pin = %s WHERE id_usuario = %s", (pin_limpio, existente["id_usuario"]))

                # Actualizamos su último acceso.
                id_usuario = existente["id_usuario"]
                cur.execute(
                    "UPDATE usuarios SET nombre = %s, moneda = %s, ultimo_acceso = NOW() WHERE id_usuario = %s",
                    (nombre_limpio, moneda, id_usuario),
                )
            else:
                # Si es nuevo, lo insertamos en la tabla usuarios CON EL PIN.
                cur.execute(
                    "INSERT INTO usuarios (nombre, moneda, pin) VALUES (%s, %s, %s)",
                    (nombre_limpio, moneda, pin_limpio),
                )
                id_usuario = cur.lastrowid

                # Creamos su mascota ajolote en Rosa Clásico por defecto.
                tema = Config.TEMAS_AJOLOTE["rosa_clasico"]
                cur.execute(
                    """
                    INSERT INTO mascotas (
                        id_usuario, nombre_mascota, tema_color,
                        color_cuerpo, color_branquias, color_mejillas,
                        estado_animo, nivel, experiencia
                    ) VALUES (%s, 'Axo', 'rosa_clasico', %s, %s, %s, 'feliz', 1, 0)
                    """,
                    (
                        id_usuario,
                        tema["color_cuerpo"],
                        tema["color_branquias"],
                        tema["color_mejillas"],
                    ),
                )

                # Creamos una meta activa inicial para que pueda empezar de inmediato.
                cur.execute(
                    """
                    INSERT INTO metas (id_usuario, titulo, monto_objetivo, monto_actual, icono, estado)
                    VALUES (%s, 'Viaje a la Playa', 4500.00, 0.00, '🏖️', 'activa')
                    """,
                    (id_usuario,),
                )

                # Creamos su registro de rachas en 0 días.
                cur.execute(
                    """
                    INSERT INTO rachas (id_usuario, racha_actual, mejor_racha, ultima_fecha_ahorro)
                    VALUES (%s, 0, 0, NULL)
                    """,
                    (id_usuario,),
                )

        conn.commit()
        return obtener_estado_completo(id_usuario)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def actualizar_tema_mascota(id_usuario: int, tema_color: str, nombre_mascota: str | None = None):
    # Verificamos que el tema solicitado exista en Config.TEMAS_AJOLOTE.
    if tema_color not in Config.TEMAS_AJOLOTE:
        raise ValueError("Tema de color de ajolote no válido.")
    tema = Config.TEMAS_AJOLOTE[tema_color]
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            if nombre_mascota and nombre_mascota.strip():
                cur.execute(
                    """
                    UPDATE mascotas
                    SET nombre_mascota = %s,
                        tema_color = %s,
                        color_cuerpo = %s,
                        color_branquias = %s,
                        color_mejillas = %s
                    WHERE id_usuario = %s
                    """,
                    (
                        nombre_mascota.strip(),
                        tema_color,
                        tema["color_cuerpo"],
                        tema["color_branquias"],
                        tema["color_mejillas"],
                        id_usuario,
                    ),
                )
            else:
                cur.execute(
                    """
                    UPDATE mascotas
                    SET tema_color = %s,
                        color_cuerpo = %s,
                        color_branquias = %s,
                        color_mejillas = %s
                    WHERE id_usuario = %s
                    """,
                    (
                        tema_color,
                        tema["color_cuerpo"],
                        tema["color_branquias"],
                        tema["color_mejillas"],
                        id_usuario,
                    ),
                )
        conn.commit()
        return obtener_estado_completo(id_usuario)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def actualizar_meta_activa(id_usuario: int, titulo: str, monto_objetivo: float, icono: str = "🎯"):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id_meta FROM metas WHERE id_usuario = %s AND estado = 'activa' ORDER BY id_meta DESC LIMIT 1",
                (id_usuario,),
            )
            meta = cur.fetchone()
            if meta:
                cur.execute(
                    """
                    UPDATE metas
                    SET titulo = %s, monto_objetivo = %s, icono = %s
                    WHERE id_meta = %s
                    """,
                    (titulo.strip(), float(monto_objetivo), icono, meta["id_meta"]),
                )
            else:
                cur.execute(
                    """
                    INSERT INTO metas (id_usuario, titulo, monto_objetivo, monto_actual, icono, estado)
                    VALUES (%s, %s, %s, 0.00, %s, 'activa')
                    """,
                    (id_usuario, titulo.strip(), float(monto_objetivo), icono),
                )
        conn.commit()
        recalcular_progreso_meta_y_logros(id_usuario)
        return obtener_estado_completo(id_usuario)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def _actualizar_racha_en_cursor(cur, id_usuario: int):
    # Calculamos la racha diaria de ahorro del usuario.
    hoy = date.today()
    cur.execute(
        "SELECT racha_actual, mejor_racha, ultima_fecha_ahorro FROM rachas WHERE id_usuario = %s",
        (id_usuario,),
    )
    racha = cur.fetchone()
    if not racha:
        cur.execute(
            "INSERT INTO rachas (id_usuario, racha_actual, mejor_racha, ultima_fecha_ahorro) VALUES (%s, 1, 1, %s)",
            (id_usuario, hoy),
        )
        return

    ultima = racha["ultima_fecha_ahorro"]
    actual = int(racha["racha_actual"] or 0)
    mejor = int(racha["mejor_racha"] or 0)

    if isinstance(ultima, datetime):
        ultima = ultima.date()
    elif isinstance(ultima, str) and ultima:
        ultima = date.fromisoformat(ultima[:10])

    if ultima is None:
        nueva_racha = 1
    elif ultima == hoy:
        nueva_racha = max(actual, 1)
    elif (hoy - ultima).days == 1:
        nueva_racha = actual + 1
    else:
        nueva_racha = 1

    nuevo_mejor = max(mejor, nueva_racha)
    cur.execute(
        """
        UPDATE rachas
        SET racha_actual = %s, mejor_racha = %s, ultima_fecha_ahorro = %s
        WHERE id_usuario = %s
        """,
        (nueva_racha, nuevo_mejor, hoy, id_usuario),
    )


def recalcular_progreso_meta_y_logros(id_usuario: int):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            # Recalculamos el monto_actual sumando ahorros confirmados de la meta activa.
            cur.execute(
                "SELECT id_meta FROM metas WHERE id_usuario = %s AND estado = 'activa' ORDER BY id_meta DESC LIMIT 1",
                (id_usuario,),
            )
            meta = cur.fetchone()
            if meta:
                cur.execute(
                    """
                    SELECT COALESCE(SUM(monto), 0) AS total_ahorrado
                    FROM ahorros_hormiga
                    WHERE id_usuario = %s AND id_meta = %s AND confirmado = 1
                    """,
                    (id_usuario, meta["id_meta"]),
                )
                total_meta = float(cur.fetchone()["total_ahorrado"] or 0.0)
                cur.execute(
                    "UPDATE metas SET monto_actual = %s WHERE id_meta = %s",
                    (total_meta, meta["id_meta"]),
                )

            # Calculamos nivel y experiencia del ajolote según ahorros confirmados.
            cur.execute(
                "SELECT COUNT(*) AS total_items FROM ahorros_hormiga WHERE id_usuario = %s AND confirmado = 1",
                (id_usuario,),
            )
            total_items = int(cur.fetchone()["total_items"] or 0)
            nivel = max(1, (total_items // 3) + 1)
            experiencia = total_items * 30

            cur.execute(
                """
                UPDATE mascotas
                SET nivel = %s, experiencia = %s, estado_animo = 'celebrando'
                WHERE id_usuario = %s
                """,
                (nivel, experiencia, id_usuario),
            )

            # Desbloqueamos automáticamente los logros correspondientes.
            cur.execute("SELECT id_logro, ahorros_requeridos FROM logros")
            for logro in cur.fetchall():
                if total_items >= int(logro["ahorros_requeridos"]):
                    cur.execute(
                        "INSERT IGNORE INTO usuario_logros (id_usuario, id_logro) VALUES (%s, %s)",
                        (id_usuario, logro["id_logro"]),
                    )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def listar_ahorros(id_usuario: int):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    a.id_ahorro,
                    a.id_usuario,
                    a.id_meta,
                    a.id_categoria,
                    a.concepto,
                    a.monto,
                    a.confirmado,
                    a.fecha_registro,
                    COALESCE(c.nombre, 'Antojo') AS categoria_nombre,
                    COALESCE(c.emoji, '✨') AS categoria_emoji
                FROM ahorros_hormiga a
                LEFT JOIN categorias_antojo c ON a.id_categoria = c.id_categoria
                WHERE a.id_usuario = %s
                ORDER BY a.fecha_registro DESC, a.id_ahorro DESC
                """,
                (id_usuario,),
            )
            filas = cur.fetchall()
            for f in filas:
                f["monto"] = float(f["monto"])
                f["confirmado"] = bool(f["confirmado"])
                if isinstance(f["fecha_registro"], datetime):
                    f["fecha_registro"] = f["fecha_registro"].isoformat()
            return filas
    finally:
        conn.close()


def crear_ahorro(id_usuario: int, concepto: str, monto: float, id_categoria: int | None = None, confirmado: bool = True):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id_meta FROM metas WHERE id_usuario = %s AND estado = 'activa' ORDER BY id_meta DESC LIMIT 1",
                (id_usuario,),
            )
            meta = cur.fetchone()
            if not meta:
                raise ValueError("El usuario no tiene una meta activa.")

            # Asociamos categoría automáticamente si no se especificó id_categoria.
            cat_id = id_categoria
            if cat_id is None:
                cur.execute(
                    "SELECT id_categoria FROM categorias_antojo WHERE LOWER(%s) LIKE CONCAT('%%', LOWER(nombre), '%%') LIMIT 1",
                    (concepto,),
                )
                cat_row = cur.fetchone()
                if cat_row:
                    cat_id = cat_row["id_categoria"]

            cur.execute(
                """
                INSERT INTO ahorros_hormiga (id_usuario, id_meta, id_categoria, concepto, monto, confirmado)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (id_usuario, meta["id_meta"], cat_id, concepto.strip(), float(monto), 1 if confirmado else 0),
            )
            nuevo_id = cur.lastrowid

            if confirmado:
                _actualizar_racha_en_cursor(cur, id_usuario)

        conn.commit()
        recalcular_progreso_meta_y_logros(id_usuario)
        return nuevo_id
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def actualizar_ahorro(id_ahorro: int, datos: dict):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM ahorros_hormiga WHERE id_ahorro = %s", (id_ahorro,))
            actual = cur.fetchone()
            if not actual:
                return None

            concepto = str(datos.get("concepto", actual["concepto"])).strip()
            monto = float(datos.get("monto", actual["monto"]))
            confirmado = 1 if datos.get("confirmado", bool(actual["confirmado"])) else 0
            id_categoria = datos.get("id_categoria", actual["id_categoria"])

            cur.execute(
                """
                UPDATE ahorros_hormiga
                SET concepto = %s, monto = %s, confirmado = %s, id_categoria = %s
                WHERE id_ahorro = %s
                """,
                (concepto, monto, confirmado, id_categoria, id_ahorro),
            )
            id_usuario = actual["id_usuario"]

        conn.commit()
        recalcular_progreso_meta_y_logros(id_usuario)
        return id_usuario
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def eliminar_ahorro(id_ahorro: int):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id_usuario FROM ahorros_hormiga WHERE id_ahorro = %s", (id_ahorro,))
            fila = cur.fetchone()
            if not fila:
                return None
            id_usuario = fila["id_usuario"]
            cur.execute("DELETE FROM ahorros_hormiga WHERE id_ahorro = %s", (id_ahorro,))
        conn.commit()
        recalcular_progreso_meta_y_logros(id_usuario)
        return id_usuario
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def obtener_estado_completo(id_usuario: int):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id_usuario, nombre, moneda, fecha_registro, ultimo_acceso FROM usuarios WHERE id_usuario = %s",
                (id_usuario,),
            )
            usuario = cur.fetchone()
            if not usuario:
                return None
            for campo in ("fecha_registro", "ultimo_acceso"):
                if isinstance(usuario[campo], datetime):
                    usuario[campo] = usuario[campo].isoformat()

            cur.execute("SELECT * FROM mascotas WHERE id_usuario = %s LIMIT 1", (id_usuario,))
            mascota = cur.fetchone()
            if mascota and isinstance(mascota.get("actualizado_en"), datetime):
                mascota["actualizado_en"] = mascota["actualizado_en"].isoformat()

            cur.execute(
                "SELECT * FROM metas WHERE id_usuario = %s AND estado = 'activa' ORDER BY id_meta DESC LIMIT 1",
                (id_usuario,),
            )
            meta = cur.fetchone()
            if meta:
                meta["monto_objetivo"] = float(meta["monto_objetivo"])
                meta["monto_actual"] = float(meta["monto_actual"])
                meta["porcentaje"] = (
                    min(100.0, round((meta["monto_actual"] / meta["monto_objetivo"]) * 100, 1))
                    if meta["monto_objetivo"] > 0
                    else 0.0
                )

            cur.execute("SELECT * FROM rachas WHERE id_usuario = %s LIMIT 1", (id_usuario,))
            racha = cur.fetchone()
            if racha and isinstance(racha.get("ultima_fecha_ahorro"), (date, datetime)):
                racha["ultima_fecha_ahorro"] = racha["ultima_fecha_ahorro"].isoformat()

            cur.execute("SELECT * FROM categorias_antojo ORDER BY id_categoria ASC")
            categorias = cur.fetchall()
            for cat in categorias:
                cat["monto_sugerido"] = float(cat["monto_sugerido"])

            cur.execute(
                """
                SELECT l.id_logro, l.titulo, l.descripcion, l.icono, l.ahorros_requeridos,
                       CASE WHEN ul.id_usuario_logro IS NOT NULL THEN 1 ELSE 0 END AS desbloqueado
                FROM logros l
                LEFT JOIN usuario_logros ul
                    ON l.id_logro = ul.id_logro AND ul.id_usuario = %s
                ORDER BY l.ahorros_requeridos ASC
                """,
                (id_usuario,),
            )
            logros = cur.fetchall()
            for lg in logros:
                lg["desbloqueado"] = bool(lg["desbloqueado"])

        ahorros = listar_ahorros(id_usuario)

        return {
            "usuario": usuario,
            "mascota": mascota,
            "meta": meta,
            "racha": racha,
            "categorias": categorias,
            "logros": logros,
            "ahorros": ahorros,
        }
    finally:
        conn.close()