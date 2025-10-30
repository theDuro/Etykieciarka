from flask import Blueprint, request, jsonify, session
from models.order_request import OrderRequest, SPRHeader, SPRItem
from models.order_response import OrderResponseOK, OrderResponseError
from datetime import datetime
import random

order_bp = Blueprint("order", __name__)

# 🧮 Generator unikalnego SSCC (18 cyfr)
def generate_sscc():
    prefix = "37312345"  # prefiks firmy (stały)
    unique = str(random.randint(1000000000, 9999999999))
    check_digit = str(sum(int(d) for d in prefix + unique) % 10)
    return prefix + unique + check_digit

# 📦 POST /api/order – przyjmowanie zamówienia
@order_bp.route("/api/order", methods=["POST"])
def handle_order():
    try:
        data = request.get_json()

        # Walidacja wejścia
        if not data or "SPR_HEADER" not in data:
            raise ValueError("Brak pola SPR_HEADER w żądaniu")

        headers = []
        for h in data.get("SPR_HEADER", []):
            items = [SPRItem(**i) for i in h.get("SPR_ITEM", [])]
            headers.append(SPRHeader(**{**h, "SPR_ITEM": items}))

        req = OrderRequest(SPR_HEADER=headers)

        # 🔢 Generowanie unikalnego SSCC
        sscc = generate_sscc()

        # Tworzymy odpowiedź OK
        resp = OrderResponseOK(
            C_ORDER_NR=req.SPR_HEADER[0].C_ORDER_NR if req.SPR_HEADER else None,
            sscc=sscc,
            ts=datetime.utcnow().isoformat() + "Z"
        )

        # 💾 Zapis do sesji (mapa {sscc: obiekt})
        if "orders" not in session:
            session["orders"] = {}
        session["orders"][sscc] = resp.__dict__
        session.modified = True

        return jsonify(resp.__dict__), 200

    except Exception as e:
        err = OrderResponseError(
            C_ORDER_NR="UNKNOWN",
            error="INVALID_PAYLOAD",
            message=str(e),
            ts=datetime.utcnow().isoformat() + "Z"
        )
        return jsonify(err.__dict__), 400



# 🔍 GET /api/order/<sscc> – pojedyncze zamówienie
@order_bp.route("/api/order/<sscc>", methods=["GET"])
def get_order_by_sscc(sscc):
    order = session.get("orders", {}).get(sscc)
    if not order:
        err = OrderResponseError(
            C_ORDER_NR="UNKNOWN",
            error="NOT_FOUND",
            message=f"Zamówienie o SSCC {sscc} nie zostało znalezione",
            ts=datetime.utcnow().isoformat() + "Z"
        )
        return jsonify(err.__dict__), 404
    return jsonify(order), 200