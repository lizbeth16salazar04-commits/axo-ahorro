# Importamos os para leer variables de entorno del sistema o de la nube (Render, Aiven, Clever Cloud).
import os


class Config:
    # Host de MySQL: 'localhost' para XAMPP en tu PC o DB_HOST en la nube.
    DB_HOST = os.environ.get("DB_HOST", "localhost")
    # Puerto de MySQL: 3306 por defecto en XAMPP.
    DB_PORT = int(os.environ.get("DB_PORT", 3306))
    # Usuario de MySQL: 'root' por defecto en XAMPP.
    DB_USER = os.environ.get("DB_USER", "root")
    # Contraseña de MySQL: vacía '' por defecto en XAMPP.
    DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
    # Nombre de la base de datos en MySQL (cámbialo a "gastos_hormiga_db" si importaste esa en phpMyAdmin).
    DB_NAME = os.environ.get("DB_NAME", "axoahorro_db")
    # Activa conexión segura SSL si se configura DB_SSL=true (necesario en algunos servicios en la nube).
    DB_SSL = os.environ.get("DB_SSL", "false").lower() == "true"

    # Dirección IP y puerto donde escuchará Flask.
    FLASK_HOST = os.environ.get("FLASK_HOST", "0.0.0.0")
    FLASK_PORT = int(os.environ.get("PORT", os.environ.get("FLASK_PORT", 5000)))
    # Modo debug: recarga el servidor automáticamente cuando guardas cambios en el código.
    FLASK_DEBUG = os.environ.get("FLASK_DEBUG", "true").lower() == "true"

    # Diccionario con las 4 paletas de colores oficiales de la mascota ajolote (6 branquias).
    TEMAS_AJOLOTE = {
        "rosa_clasico": {
            "nombre": "Rosa Clásico",
            "color_cuerpo": "#FF7AA2",
            "color_branquias": "#FF477E",
            "color_mejillas": "#FFB3C6",
        },
        "verde_lima": {
            "nombre": "Verde Lima",
            "color_cuerpo": "#A3E635",
            "color_branquias": "#10B981",
            "color_mejillas": "#BEF264",
        },
        "morado_mistico": {
            "nombre": "Morado Místico",
            "color_cuerpo": "#A78BFA",
            "color_branquias": "#7C3AED",
            "color_mejillas": "#DDD6FE",
        },
        "dorado_ajolote": {
            "nombre": "Dorado Ajolote",
            "color_cuerpo": "#FBBF24",
            "color_branquias": "#F59E0B",
            "color_mejillas": "#FDE68A",
        },
    }
    