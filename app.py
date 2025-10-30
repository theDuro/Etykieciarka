from flask import Flask
from order_controller import order_bp
import os

app = Flask(__name__)

# 🔐 Konfiguracja sesji (do przechowywania zamówień)
app.secret_key = os.urandom(24)
app.config["SESSION_TYPE"] = "filesystem"

# Rejestracja blueprintu z kontrolerem
app.register_blueprint(order_bp)

@app.route("/", methods=["GET"])
def health_check():
    return {
        "status": "running",
        "message": "API etykiet działa poprawnie",
        "endpoints": [
            "POST /api/order - Przyjmuje zamówienia i generuje etykiety",
            "GET /api/order/<sscc> - Zwraca konkretne zamówienie"
        ]
    }

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 Serwer Flask uruchamia się...")
    print("=" * 60)
    print("📍 Adres: http://localhost:8080")
    print("📍 Health check: http://localhost:8080/")
    print("📍 API endpoint: http://localhost:8080/api/order")
    print("=" * 60)
    print("⏳ Nasłuchiwanie na porcie 8080...")
    print("🛑 Aby zatrzymać serwer, naciśnij CTRL+C")
    print("=" * 60)

    app.run(debug=True, host="0.0.0.0", port=8080)
