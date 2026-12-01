# Importamos io y utilidades principales de Flask.
import io
# NUEVO: Importamos 'session' para manejar las cookies de inicio de sesión.
from flask import Flask, jsonify, render_template, request, send_file, session
from flask_cors import CORS
import qrcode

from config import Config
from models import (
    actualizar_ahorro,
    actualizar_meta_activa,
    actualizar_tema_mascota,
    crear_ahorro,
    eliminar_ahorro,
    listar_ahorros,
    obtener_estado_completo,
    registrar_o_actualizar_usuario,
)

app = Flask(__name__, template_folder="templates")
# NUEVO: Flask necesita una "clave secreta" para encriptar las cookies de sesión. 
# En producción (en la nube), esta clave debe ir en un archivo .env.
app.secret_key = "axo_ahorro_clave_secreta_super_segura_123" 

CORS(app, supports_credentials=True) # NUEVO: Permitir que el navegador guarde la cookie


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "app": "AxoAhorro"}), 200


@app.route("/api/usuario", methods=["POST"])
def guardar_usuario():
    data = request.get_json(silent=True) or {}
    nombre = str(data.get("nombre", "")).strip()
    moneda = str(data.get("moneda", "$")).strip() or "$"
    # NUEVO: Recibimos el PIN que enviará el HTML
    pin = str(data.get("pin", "")).strip() 

    if not nombre or not pin:
        return jsonify({"error": "El nombre y el PIN son obligatorios."}), 400

    # NOTA: Aquí debes asegurarte de que tu función en models.py acepte el parámetro 'pin'
    # y lo guarde en la base de datos. Si el usuario ya existe, debe verificar que el PIN coincida.
    try:
        estado = registrar_o_actualizar_usuario(nombre=nombre, moneda=moneda, pin=pin)
    except ValueError as exc:
        # Si el PIN es incorrecto, models.py debería lanzar un ValueError
        return jsonify({"error": str(exc)}), 401

    # NUEVO: Guardamos el ID del usuario en la sesión del navegador (Cookie)
    session['id_usuario'] = estado['usuario']['id_usuario']
    
    return jsonify(estado), 200


# NUEVO: Ruta para cerrar sesión
@app.route("/api/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"mensaje": "Sesión cerrada"}), 200


# NUEVO: Función de ayuda para obtener el ID del usuario logueado
def obtener_id_actual():
    return session.get('id_usuario')


# --- RUTAS PROTEGIDAS ---
# Ahora, en lugar de recibir el ID por la URL, lo sacamos de la sesión.

@app.route("/api/estado", methods=["GET"]) # Ya no pide <int:id_usuario> en la URL
def obtener_estado():
    id_usuario = obtener_id_actual()
    if not id_usuario:
        return jsonify({"error": "No autorizado. Inicia sesión."}), 401
        
    estado = obtener_estado_completo(id_usuario)
    if not estado:
        return jsonify({"error": "Usuario no encontrado."}), 404
    return jsonify(estado), 200


@app.route("/api/mascota", methods=["PUT"]) # Ya no pide <int:id_usuario>
def cambiar_mascota():
    id_usuario = obtener_id_actual()
    if not id_usuario:
        return jsonify({"error": "No autorizado."}), 401

    data = request.get_json(silent=True) or {}
    tema_color = str(data.get("tema_color", "rosa_clasico")).strip()
    nombre_mascota = data.get("nombre_mascota")

    try:
        estado = actualizar_tema_mascota(
            id_usuario=id_usuario,
            tema_color=tema_color,
            nombre_mascota=nombre_mascota,
        )
        return jsonify(estado), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/meta", methods=["PUT"]) # Ya no pide <int:id_usuario>
def actualizar_meta():
    id_usuario = obtener_id_actual()
    if not id_usuario:
        return jsonify({"error": "No autorizado."}), 401

    data = request.get_json(silent=True) or {}
    titulo = str(data.get("titulo", "")).strip()
    icono = str(data.get("icono", "🎯")).strip() or "🎯"

    try:
        monto_objetivo = float(data.get("monto_objetivo", 0))
    except (TypeError, ValueError):
        return jsonify({"error": "El monto objetivo debe ser numérico."}), 400

    if not titulo or monto_objetivo <= 0:
        return jsonify({"error": "Indica un título y un monto objetivo mayor a 0."}), 400

    estado = actualizar_meta_activa(
        id_usuario=id_usuario,
        titulo=titulo,
        monto_objetivo=monto_objetivo,
        icono=icono,
    )
    return jsonify(estado), 200


@app.route("/api/ahorros", methods=["GET"])
def get_ahorros():
    id_usuario = obtener_id_actual()
    if not id_usuario:
        return jsonify({"error": "No autorizado."}), 401
        
    ahorros = listar_ahorros(id_usuario)
    return jsonify({"ahorros": ahorros}), 200


@app.route("/api/ahorros", methods=["POST"])
def post_ahorro():
    id_usuario = obtener_id_actual()
    if not id_usuario:
        return jsonify({"error": "No autorizado."}), 401

    data = request.get_json(silent=True) or {}
    concepto = str(data.get("concepto", "")).strip()
    id_categoria = data.get("id_categoria")
    confirmado = bool(data.get("confirmado", True))

    try:
        monto = float(data.get("monto", 0))
    except (TypeError, ValueError):
        return jsonify({"error": "El monto debe ser un número válido."}), 400

    if not concepto or monto <= 0:
        return jsonify({"error": "Debes indicar un concepto y un monto mayor a 0."}), 400

    try:
        nuevo_id = crear_ahorro(
            id_usuario=id_usuario,
            concepto=concepto,
            monto=monto,
            id_categoria=id_categoria,
            confirmado=confirmado,
        )
        estado = obtener_estado_completo(id_usuario)
        return jsonify({"id_ahorro": nuevo_id, "estado": estado}), 201
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/api/ahorros/<int:id_ahorro>", methods=["PUT"])
def put_ahorro(id_ahorro: int):
    id_usuario = obtener_id_actual()
    if not id_usuario:
        return jsonify({"error": "No autorizado."}), 401

    data = request.get_json(silent=True) or {}

    if "monto" in data:
        try:
            if float(data["monto"]) <= 0:
                return jsonify({"error": "El monto debe ser mayor a 0."}), 400
        except (TypeError, ValueError):
            return jsonify({"error": "Monto inválido."}), 400

    id_usuario_ahorro = actualizar_ahorro(id_ahorro=id_ahorro, datos=data)
    if id_usuario_ahorro is None:
        return jsonify({"error": "Registro de ahorro no encontrado."}), 404
    
    # Validar que el ahorro pertenezca al usuario logueado (seguridad extra)
    if id_usuario_ahorro != id_usuario:
        return jsonify({"error": "No tienes permiso para editar este ahorro."}), 403

    estado = obtener_estado_completo(id_usuario)
    return jsonify({"id_ahorro": id_ahorro, "estado": estado}), 200


@app.route("/api/ahorros/<int:id_ahorro>", methods=["DELETE"])
def delete_ahorro(id_ahorro: int):
    id_usuario = obtener_id_actual()
    if not id_usuario:
        return jsonify({"error": "No autorizado."}), 401

    id_usuario_ahorro = eliminar_ahorro(id_ahorro=id_ahorro)
    if id_usuario_ahorro is None:
        return jsonify({"error": "Registro de ahorro no encontrado."}), 404

    if id_usuario_ahorro != id_usuario:
        return jsonify({"error": "No tienes permiso para eliminar este ahorro."}), 403

    estado = obtener_estado_completo(id_usuario)
    return jsonify({"eliminado": True, "id_ahorro": id_ahorro, "estado": estado}), 200


@app.route("/api/qr", methods=["GET"])
def generar_qr():
    id_usuario = obtener_id_actual()
    if not id_usuario:
        return jsonify({"error": "No autorizado."}), 401
        
    estado = obtener_estado_completo(id_usuario)
    # ... (El resto de tu código de QR se queda exactamente igual) ...
    if estado and estado.get("meta"):
        usuario_nombre = estado["usuario"]["nombre"]
        meta_titulo = estado["meta"]["titulo"]
        porcentaje = estado["meta"]["porcentaje"]
        monto_actual = estado["meta"]["monto_actual"]
        contenido_qr = (
            f"AxoAhorro | Hola {usuario_nombre} | "
            f"Meta: {meta_titulo} (${monto_actual:.2f} - {porcentaje}%)"
        )
    else:
        contenido_qr = f"AxoAhorro - Usuario #{id_usuario}"

    qr = qrcode.QRCode(version=1, box_size=8, border=2)
    qr.add_data(contenido_qr)
    qr.make(fit=True)
    imagen = qr.make_image(fill_color="#1E293B", back_color="#FDFBF7")

    buffer = io.BytesIO()
    imagen.save(buffer, format="PNG")
    buffer.seek(0)
    return send_file(buffer, mimetype="image/png")


if __name__ == "__main__":
    app.run(host=Config.FLASK_HOST, port=Config.FLASK_PORT, debug=Config.FLASK_DEBUG) 