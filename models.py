# ==========================================
# ARCHIVO: models.py
# Descripción: Lógica de base de datos para AxoAhorro
# ==========================================
from datetime import date, datetime
import pymysql
from pymysql.cursors import DictCursor
from config import Config

def obtener_conexion():
    """Crea y devuelve una conexión a la base de datos MySQL."""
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
    if Config.DB_SSL:
        params["ssl"] = {}
    return pymysql.connect(**params)

def registrar_o_actualizar_usuario(nombre: str):
    """Busca un usuario por nombre. Si no existe, lo crea junto con su mascota y meta."""
    nombre_limpio = nombre.strip()
    if not nombre_limpio:
        raise ValueError("El nombre es obligatorio.")
        
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            # Buscamos si el usuario ya existe
            cur.execute("SELECT id_usuario FROM usuarios WHERE LOWER(nombre) = LOWER(%s) LIMIT 1", (nombre_limpio,))
            existente = cur.fetchone()

            if existente:
                # Si ya existe, solo tomamos su ID
                id_usuario = existente["id_usuario"]
            else:
                # Si es nuevo, lo insertamos
                cur.execute("INSERT INTO usuarios (nombre) VALUES (%s)", (nombre_limpio,))
                id_usuario = cur.lastrowid

                # Creamos su mascota ajolote
                cur.execute("""
                    INSERT INTO mascotas (id_usuario, nombre_mascota, tema_color)
                    VALUES (%s, 'Axo', 'rosa_clasico')
                """, (id_usuario,))

                # Creamos su meta inicial
                cur.execute("""
                    INSERT INTO metas (id_usuario, titulo, monto_objetivo, monto_actual)
                    VALUES (%s, 'Viaje a la Playa', 4500.00, 0.00)
                """, (id_usuario,))

                # Creamos su registro de rachas
                cur.execute("""
                    INSERT INTO rachas (id_usuario, racha_actual, mejor_racha)
                    VALUES (%s, 0, 0)
                """, (id_usuario,))

        conn.commit()
        return obtener_estado_completo(id_usuario)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def actualizar_tema_mascota(id_usuario: int, tema_color: str):
    """Cambia el color del ajolote basado en los temas predefinidos."""
    if tema_color not in Config.TEMAS_AJOLOTE:
        raise ValueError("Tema de color no válido.")
    tema = Config.TEMAS_AJOLOTE[tema_color]
    
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE mascotas
                SET tema_color = %s, color_cuerpo = %s, color_branquias = %s, color_mejillas = %s
                WHERE id_usuario = %s
            """, (tema_color, tema["color_cuerpo"], tema["color_branquias"], tema["color_mejillas"], id_usuario))
        conn.commit()
        return obtener_estado_completo(id_usuario)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def actualizar_meta_activa(id_usuario: int, titulo: str, monto_objetivo: float):
    """Actualiza la meta actual del usuario o crea una nueva."""
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id_meta FROM metas WHERE id_usuario = %s AND estado = 'activa' LIMIT 1", (id_usuario,))
            meta = cur.fetchone()
            
            if meta:
                cur.execute("UPDATE metas SET titulo = %s, monto_objetivo = %s WHERE id_meta = %s", (titulo.strip(), float(monto_objetivo), meta["id_meta"]))
            else:
                cur.execute("INSERT INTO metas (id_usuario, titulo, monto_objetivo, monto_actual) VALUES (%s, %s, %s, 0.00)", (id_usuario, titulo.strip(), float(monto_objetivo)))
        conn.commit()
        return obtener_estado_completo(id_usuario)
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def crear_ahorro(id_usuario: int, concepto: str, monto: float, id_categoria: int = None):
    """Registra un nuevo ahorro, actualiza la racha y la meta activa."""
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id_meta FROM metas WHERE id_usuario = %s AND estado = 'activa' LIMIT 1", (id_usuario,))
            meta = cur.fetchone()
            if not meta:
                raise ValueError("El usuario no tiene una meta activa.")
            
            cur.execute("""
                INSERT INTO ahorros (id_usuario, id_meta, id_categoria, concepto, monto)
                VALUES (%s, %s, %s, %s, %s)
            """, (id_usuario, meta["id_meta"], id_categoria, concepto.strip(), float(monto)))
            
            # Actualizamos la racha
            _actualizar_racha_en_cursor(cur, id_usuario)
            
            # Sumamos el monto a la meta
            cur.execute("UPDATE metas SET monto_actual = monto_actual + %s WHERE id_meta = %s", (float(monto), meta["id_meta"]))

        conn.commit()
        recalcular_logros_y_nivel(id_usuario)
        return True
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def _actualizar_racha_en_cursor(cur, id_usuario: int):
    """Calcula si el usuario mantuvo su racha de ahorro diaria."""
    hoy = date.today()
    cur.execute("SELECT racha_actual, mejor_racha, ultima_fecha_ahorro FROM rachas WHERE id_usuario = %s", (id_usuario,))
    racha = cur.fetchone()
    
    if not racha:
        cur.execute("INSERT INTO rachas (id_usuario, racha_actual, mejor_racha, ultima_fecha_ahorro) VALUES (%s, 1, 1, %s)", (id_usuario, hoy))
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
    cur.execute("UPDATE rachas SET racha_actual = %s, mejor_racha = %s, ultima_fecha_ahorro = %s WHERE id_usuario = %s", (nueva_racha, nuevo_mejor, hoy, id_usuario))

def recalcular_logros_y_nivel(id_usuario: int):
    """Revisa los ahorros del usuario y le asigna nivel y logros."""
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS total FROM ahorros WHERE id_usuario = %s", (id_usuario,))
            total_ahorros = int(cur.fetchone()["total"] or 0)
            
            nivel = max(1, (total_ahorros // 3) + 1)
            experiencia = total_ahorros * 30

            cur.execute("UPDATE mascotas SET nivel = %s, experiencia = %s WHERE id_usuario = %s", (nivel, experiencia, id_usuario))

            cur.execute("SELECT id_logro, ahorros_requeridos FROM logros")
            for logro in cur.fetchall():
                if total_ahorros >= int(logro["ahorros_requeridos"]):
                    cur.execute("INSERT IGNORE INTO usuario_logros (id_usuario, id_logro) VALUES (%s, %s)", (id_usuario, logro["id_logro"]))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def listar_ahorros(id_usuario: int):
    """Devuelve la lista de todos los ahorros del usuario."""
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT a.id_ahorro, a.concepto, a.monto, a.fecha_registro,
                       COALESCE(c.nombre, 'Antojo') AS categoria_nombre,
                       COALESCE(c.emoji, '✨') AS categoria_emoji
                FROM ahorros a
                LEFT JOIN categorias_antojo c ON a.id_categoria = c.id_categoria
                WHERE a.id_usuario = %s
                ORDER BY a.fecha_registro DESC
            """, (id_usuario,))
            filas = cur.fetchall()
            for f in filas:
                f["monto"] = float(f["monto"])
                if isinstance(f["fecha_registro"], datetime):
                    f["fecha_registro"] = f["fecha_registro"].isoformat()
            return filas
    finally:
        conn.close()

def obtener_estado_completo(id_usuario: int):
    """Recopila toda la info del usuario para enviarla al HTML."""
    conn = obtener_conexion()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id_usuario, nombre, fecha_registro FROM usuarios WHERE id_usuario = %s", (id_usuario,))
            usuario = cur.fetchone()
            if not usuario:
                return None
            if isinstance(usuario["fecha_registro"], datetime):
                usuario["fecha_registro"] = usuario["fecha_registro"].isoformat()

            cur.execute("SELECT * FROM mascotas WHERE id_usuario = %s LIMIT 1", (id_usuario,))
            mascota = cur.fetchone()

            cur.execute("SELECT * FROM metas WHERE id_usuario = %s AND estado = 'activa' LIMIT 1", (id_usuario,))
            meta = cur.fetchone()
            if meta:
                meta["monto_objetivo"] = float(meta["monto_objetivo"])
                meta["monto_actual"] = float(meta["monto_actual"])
                meta["porcentaje"] = min(100.0, round((meta["monto_actual"] / meta["monto_objetivo"]) * 100, 1)) if meta["monto_objetivo"] > 0 else 0.0

            cur.execute("SELECT * FROM rachas WHERE id_usuario = %s LIMIT 1", (id_usuario,))
            racha = cur.fetchone()
            if racha and isinstance(racha.get("ultima_fecha_ahorro"), (date, datetime)):
                racha["ultima_fecha_ahorro"] = racha["ultima_fecha_ahorro"].isoformat()

            cur.execute("SELECT * FROM categorias_antojo")
            categorias = cur.fetchall()

            cur.execute("""
                SELECT l.id_logro, l.titulo, l.descripcion, l.icono, l.ahorros_requeridos,
                       CASE WHEN ul.id_usuario_logro IS NOT NULL THEN 1 ELSE 0 END AS desbloqueado
                FROM logros l
                LEFT JOIN usuario_logros ul ON l.id_logro = ul.id_logro AND ul.id_usuario = %s
            """, (id_usuario,))
            logros = cur.fetchall()
            for lg in logros:
                lg["desbloqueado"] = bool(lg["desbloqueado"])

        ahorros = listar_ahorros(id_usuario)

        return {
            "usuario": usuario, "mascota": mascota, "meta": meta, "racha": racha,
            "categorias": categorias, "logros": logros, "ahorros": ahorros,
        }
    finally:
        conn.close()
        