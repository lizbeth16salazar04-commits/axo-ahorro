import pymysql

print("--- CONECTANDO A LA NUBE (RAILWAY) ---")
host = "ballast.proxy.rlwy.net"
user = "root"
password = "pDDGIQnGuahWfuTJIHObJsqkGhgALWeC"
port = 54067
db_name = "railway"

try:
    conexion = pymysql.connect(host=host, user=user, password=password, database=db_name, port=port)
    cursor = conexion.cursor()
    print("✅ Conexión exitosa. Creando TODAS las tablas faltantes...")

    # Creamos la tabla mascotas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mascotas (
            id_mascota INT AUTO_INCREMENT PRIMARY KEY,
            id_usuario INT NOT NULL,
            nombre_mascota VARCHAR(50) DEFAULT 'Axo',
            tema_color VARCHAR(30) DEFAULT 'rosa_clasico',
            color_cuerpo VARCHAR(10) DEFAULT '#FF7AA2',
            color_branquias VARCHAR(10) DEFAULT '#FF477E',
            color_mejillas VARCHAR(10) DEFAULT '#FFB3C6',
            nivel INT DEFAULT 1,
            experiencia INT DEFAULT 0,
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE
        );
    """)

    # Creamos la tabla metas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS metas (
            id_meta INT AUTO_INCREMENT PRIMARY KEY,
            id_usuario INT NOT NULL,
            titulo VARCHAR(100) NOT NULL,
            monto_objetivo DECIMAL(10,2) NOT NULL,
            monto_actual DECIMAL(10,2) DEFAULT 0.00,
            estado ENUM('activa', 'completada') DEFAULT 'activa',
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE
        );
    """)

    # Creamos la tabla rachas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS rachas (
            id_racha INT AUTO_INCREMENT PRIMARY KEY,
            id_usuario INT NOT NULL,
            racha_actual INT DEFAULT 0,
            mejor_racha INT DEFAULT 0,
            ultima_fecha_ahorro DATE DEFAULT NULL,
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE
        );
    """)

    # Creamos la tabla categorias_antojo
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categorias_antojo (
            id_categoria INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(50) NOT NULL,
            emoji VARCHAR(10) DEFAULT '✨',
            monto_sugerido DECIMAL(10,2) DEFAULT 20.00
        );
    """)
    
    # Insertamos unas categorías por defecto
    cursor.execute("INSERT IGNORE INTO categorias_antojo (id_categoria, nombre, emoji, monto_sugerido) VALUES (1, 'Café', '☕', 40.00);")
    cursor.execute("INSERT IGNORE INTO categorias_antojo (id_categoria, nombre, emoji, monto_sugerido) VALUES (2, 'Comida rápida', '🍔', 120.00);")
    cursor.execute("INSERT IGNORE INTO categorias_antojo (id_categoria, nombre, emoji, monto_sugerido) VALUES (3, 'Snacks', '🍿', 35.00);")

    # Creamos la tabla ahorros
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ahorros (
            id_ahorro INT AUTO_INCREMENT PRIMARY KEY,
            id_usuario INT NOT NULL,
            id_meta INT,
            id_categoria INT,
            concepto VARCHAR(100) NOT NULL,
            monto DECIMAL(10,2) NOT NULL,
            fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE,
            FOREIGN KEY (id_meta) REFERENCES metas(id_meta) ON DELETE SET NULL,
            FOREIGN KEY (id_categoria) REFERENCES categorias_antojo(id_categoria) ON DELETE SET NULL
        );
    """)

    # Creamos la tabla logros
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logros (
            id_logro INT AUTO_INCREMENT PRIMARY KEY,
            titulo VARCHAR(100) NOT NULL,
            descripcion TEXT,
            icono VARCHAR(10) DEFAULT '🏆',
            ahorros_requeridos INT NOT NULL
        );
    """)
    
    # Insertamos logros por defecto
    cursor.execute("INSERT IGNORE INTO logros (id_logro, titulo, descripcion, icono, ahorros_requeridos) VALUES (1, 'Primer Paso', 'Registraste tu primer ahorro', '🌱', 1);")
    cursor.execute("INSERT IGNORE INTO logros (id_logro, titulo, descripcion, icono, ahorros_requeridos) VALUES (2, 'Constante', 'Registraste 5 ahorros', '🔥', 5);")

    # Creamos la tabla usuario_logros
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuario_logros (
            id_usuario_logro INT AUTO_INCREMENT PRIMARY KEY,
            id_usuario INT NOT NULL,
            id_logro INT NOT NULL,
            fecha_desbloqueado DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario) ON DELETE CASCADE,
            FOREIGN KEY (id_logro) REFERENCES logros(id_logro) ON DELETE CASCADE
        );
    """)

    conexion.commit()
    print("✅ ¡TODAS LAS TABLAS FALTANTES HAN SIDO CREADAS CON ÉXITO!")
    conexion.close()

except Exception as e:
    print(f"\n❌ ERROR: {e}")