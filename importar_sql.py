import pymysql

print("--- INICIANDO CONEXIÓN ---")

# Datos de tu captura de Render
host = "ballast.proxy.rlwy.net"
user = "root"
password = "pDDGIQnGuahWfuTJIHObJsqkGhgALWeC"
port = 54067
db_name = "railway"

try:
    print("1. Conectando al servidor de Railway...")
    conexion = pymysql.connect(
        host=host,
        user=user,
        password=password,
        database=db_name,
        port=port
    )
    cursor = conexion.cursor()
    print("✅ ¡Conexión exitosa!")

    print("2. Creando la tabla 'usuarios'...")
    # Aquí creamos la tabla usuarios directamente, con las columnas básicas
    sql_tabla = """
    CREATE TABLE IF NOT EXISTS usuarios (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(50) NOT NULL,
        pin VARCHAR(10) NOT NULL,
        color_ajolote VARCHAR(20)
    );
    """
    cursor.execute(sql_tabla)
    conexion.commit()
    print("✅ ¡Tabla 'usuarios' creada o ya existente!")

except Exception as e:
    print("\n❌ ❌ ❌ ¡ERROR DETECTADO! ❌ ❌ ❌")
    print(f"El error exacto es: {e}")
finally:
    if 'conexion' in locals() and conexion.open:
        conexion.close()
        print("Conexión cerrada.") 