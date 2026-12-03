# ==========================================
# ARCHIVO: config.py
# Descripción: Configuración general de la app
# ==========================================
import os

class Config:
    # Datos de conexión a MySQL (XAMPP local o Nube)
    DB_HOST = os.environ.get("DB_HOST", "localhost")
    DB_PORT = int(os.environ.get("DB_PORT", 3306))
    DB_USER = os.environ.get("DB_USER", "root")
    DB_PASSWORD = os.environ.get("DB_PASSWORD", "")
    DB_NAME = os.environ.get("DB_NAME", "axoahorro_db")
    DB_SSL = os.environ.get("DB_SSL", "false").lower() == "true"

    # Configuración del servidor Flask
    FLASK_HOST = os.environ.get("FLASK_HOST", "0.0.0.0")
    FLASK_PORT = int(os.environ.get("PORT", os.environ.get("FLASK_PORT", 5000)))
    FLASK_DEBUG = os.environ.get("FLASK_DEBUG", "true").lower() == "true"

    # Paletas de colores del ajolote
    TEMAS_AJOLOTE = {
        "rosa_clasico": {"nombre": "Rosa Clásico", "color_cuerpo": "#FF7AA2", "color_branquias": "#FF477E", "color_mejillas": "#FFB3C6"},
        "verde_lima": {"nombre": "Verde Lima", "color_cuerpo": "#A3E635", "color_branquias": "#10B981", "color_mejillas": "#BEF264"},
        "morado_mistico": {"nombre": "Morado Místico", "color_cuerpo": "#A78BFA", "color_branquias": "#7C3AED", "color_mejillas": "#DDD6FE"},
        "dorado_ajolote": {"nombre": "Dorado Ajolote", "color_cuerpo": "#FBBF24", "color_branquias": "#F59E0B", "color_mejillas": "#FDE68A"},
    }