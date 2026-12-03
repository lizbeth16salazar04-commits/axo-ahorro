# ==========================================
# ARCHIVO: app.py
# ==========================================
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from config import Config
import models
import os
import qrcode
from io import BytesIO

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/usuario', methods=['POST'])
def api_usuario():
    datos = request.json
    nombre = datos.get('nombre')
    if not nombre:
        return jsonify({"error": "El nombre es obligatorio"}), 400
    try:
        estado = models.registrar_o_actualizar_usuario(nombre)
        return jsonify(estado)
    except Exception as e:
        print(f"Error en api_usuario: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/mascota', methods=['POST'])
def api_mascota():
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
    datos = request.json
    id_usuario = datos.get('id_usuario')
    concepto = datos.get('concepto')
    monto = datos.get('monto')
    id_categoria = datos.get('id_categoria')
    if not id_usuario:
        return jsonify({"error": "Falta el ID de usuario"}), 400
    try:
        models.crear_ahorro(id_usuario, concepto, monto, id_categoria)
        estado = models.obtener_estado_completo(id_usuario)
        return jsonify(estado)
    except Exception as e:
        print(f"Error en api_ahorro: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/logout', methods=['POST'])
def api_logout():
    return jsonify({"mensaje": "Sesión cerrada"}), 200

@app.route('/api/qr')
def api_qr():
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr.add_data("¡Estoy ahorrando con AxoAhorro!")
    qr.make(fit=True)
    img = qr.make_image(fill_color="#1E293B", back_color="#FDFBF7")
    img_io = BytesIO()
    img.save(img_io, 'PNG')
    img_io.seek(0)
    return send_file(img_io, mimetype='image/png')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=Config.FLASK_DEBUG)