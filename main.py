from flask import Flask, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)

# =========================
# 🧠 EVENT BUS (SIMULADO)
# =========================
def publicar_evento(nombre_evento, data):
    print(f"\n📢 Evento publicado: {nombre_evento}")

    if nombre_evento == "factura_vencida":
        notificar_cliente(data)
        registrar_evento(data)
        log_evento(data)

# =========================
# 🔌 CONSUMIDORES (REACCIONES)
# =========================
def notificar_cliente(data):
    print(f"📧 Notificando cliente {data['cliente_id']} - factura vencida ({data['dias_mora']} días)")

def registrar_evento(data):
    print(f"📊 Registrando en sistema: cliente {data['cliente_id']} con mora")

def log_evento(data):
    print(f"🧾 LOG: Evento procesado correctamente")

# =========================
# 🌐 RUTA BASE (IMPORTANTE PARA RENDER)
# =========================
@app.route("/")
def home():
    return "API AquaSucre funcionando 🚀"

# =========================
# 🌐 ENDPOINT PRINCIPAL
# =========================
@app.route("/facturas", methods=["POST"])
def crear_factura():
    data = request.json

    cliente_id = data.get("cliente_id")
    valor = data.get("valor")
    fecha_vencimiento = data.get("fecha_vencimiento")

    # Validación básica
    if not cliente_id or not valor or not fecha_vencimiento:
        return jsonify({"error": "Datos incompletos"}), 400

    try:
        fecha_venc = datetime.strptime(fecha_vencimiento, "%Y-%m-%d")
    except ValueError:
        return jsonify({"error": "Formato de fecha inválido. Usa YYYY-MM-DD"}), 400

    hoy = datetime.now()

    print(f"\n🧾 Factura recibida para cliente {cliente_id}")

    # =========================
    # 🧠 LÓGICA DE NEGOCIO
    # =========================
    if hoy > fecha_venc:
        dias_mora = (hoy - fecha_venc).days

        evento = {
            "cliente_id": cliente_id,
            "valor": valor,
            "dias_mora": dias_mora,
            "timestamp": datetime.now().isoformat()
        }

        publicar_evento("factura_vencida", evento)

        return jsonify({
            "mensaje": "Factura vencida detectada",
            "evento": "factura_vencida",
            "dias_mora": dias_mora
        })

    else:
        return jsonify({
            "mensaje": "Factura registrada sin mora"
        })

# =========================
# ▶️ EJECUCIÓN PARA RENDER
# =========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)