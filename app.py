# ==========================================
# ARCHIVO: app.py
# Descripción: Rutas de la aplicación Flask
# ==========================================
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from config import Config
import models
import os

# Importaciones para generar el código QR
import qrcode
from io import BytesIO

app = Flask(__name__)
CORS(app)

# --- RUTAS DE LA API ---

@app.route('/')
def index():
    """Muestra la página principal."""
    return render_template('index.html')

@app.route('/api/usuario', methods=['POST'])
def api_usuario():
    """Recibe el nombre y devuelve el estado del usuario (Login/Creación)."""
    datos = request.json
    nombre = datos.get('nombre')
    
    if not nombre:
        return jsonify({"error": "El nombre es obligatorio"}), 400

    try:
        # Llamamos a la función del models.py que ya no pide PIN
        estado = models.registrar_o_actualizar_usuario(nombre)
        return jsonify(estado)
    except Exception as e:
        print(f"Error en api_usuario: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/mascota', methods=['POST'])
def api_mascota():
    """Actualiza el tema de la mascota."""
    datos = request.json
    id_usuario = datos.get('id_usuario')
    tema_color = datos.get('tema_color')

    if not id_usuario or not tema_color:
         return jsonify({"error": "Faltan datos"}), 400

    try:
        estado = models.actualizar_tema_mascota(id_usuario, tema_color)
        return jsonify(estado)
    except Exception as e:
        print(f"Error en api_mascota: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/meta', methods=['POST'])
def api_meta():
    """Actualiza la meta activa."""
    datos = request.json
    id_usuario = datos.get('id_usuario')
    titulo = datos.get('titulo')
    monto_objetivo = datos.get('monto_objetivo')

    if not id_usuario:
        return jsonify({"error": "Falta el ID de usuario"}), 400

    try:
        estado = models.actualizar_meta_activa(id_usuario, titulo, monto_objetivo)
        return jsonify(estado)
    except Exception as e:
        print(f"Error en api_meta: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/ahorro', methods=['POST'])
def api_ahorro():
    """Registra un nuevo ahorro."""
    datos = request.json
    id_usuario = datos.get('id_usuario')
    concepto = datos.get('concepto')
    monto = datos.get('monto')
    id_categoria = datos.get('id_categoria')

    if not id_usuario:
        return jsonify({"error": "Falta el ID de usuario"}), 400

    try:
        models.crear_ahorro(id_usuario, concepto, monto, id_categoria)
        # Devolvemos el estado actualizado para que el frontend se refresque
        estado = models.obtener_estado_completo(id_usuario)
        return jsonify(estado)
    except Exception as e:
        print(f"Error en api_ahorro: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/logout', methods=['POST'])
def api_logout():
    """Ruta simple para cerrar sesión (el frontend solo limpia su memoria)."""
    return jsonify({"mensaje": "Sesión cerrada"}), 200

@app.route('/api/qr')
def api_qr():
    """Genera un código QR con un mensaje de ahorro."""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    
    contenido = "¡Estoy ahorrando con AxoAhorro!"
    qr.add_data(contenido)
    qr.make(fit=True)

    # Colores personalizados para el QR
    img = qr.make_image(fill_color="#1E293B", back_color="#FDFBF7")
    
    # Guardamos en memoria
    img_io = BytesIO()
    img.save(img_io, 'PNG')
    img_io.seek(0)
    
    return send_file(img_io, mimetype='image/png')

# --- INICIO DEL SERVIDOR ---
if __name__ == '__main__':
    # Render usa la variable de entorno PORT, si no existe usa el 5000
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=Config.FLASK_DEBUG)