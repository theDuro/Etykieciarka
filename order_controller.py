from flask import Blueprint, request, jsonify
from models.order_request import OrderRequest, SPRHeader, SPRItem
from models.order_response import OrderResponseOK, OrderResponseError
from datetime import datetime
import random
import json

order_bp = Blueprint("order", __name__)

# 🔹 Globalne przechowywanie zamówień (sscc -> dane zamówienia)
orders_storage = {}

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
        if not data or "SPR_HEADER" not in data:
            raise ValueError("Brak pola SPR_HEADER w żądaniu")

        headers = []
        for h in data.get("SPR_HEADER", []):
            items = [SPRItem(**i) for i in h.get("SPR_ITEM", [])]
            headers.append(SPRHeader(**{**h, "SPR_ITEM": items}))

        req = OrderRequest(SPR_HEADER=headers)
        sscc = generate_sscc()

        # Tworzymy pełny JSON odpowiedzi w stylu GET
        response = {
            "ts": datetime.utcnow().isoformat() + "Z",
            "C_ORDER_NR": req.SPR_HEADER[0].C_ORDER_NR if req.SPR_HEADER else "identyfikator_korelacyjny",
            "status": "OK",
            "sscc": sscc,
            "picking_date": datetime.utcnow().strftime("%Y-%m-%d"),
            "gross_weight_kg": 123.45,  # stała wartość
            "items": [
                {
                    "position_nr": i.POSITION_NR,
                    "product_nr": i.PRODUCT_NR,
                    "prod_serial_nr": i.PROD_SERIAL_NR,
                    "bu_quantity": i.BU_QUANTITY
                } for i in req.SPR_HEADER[0].SPR_ITEM
            ]
        }

        # 💾 Zapis do globalnego słownika
        orders_storage[sscc] = response

        return jsonify(response), 200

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
    order = orders_storage.get(sscc)
    if not order:
        err = OrderResponseError(
            C_ORDER_NR="UNKNOWN",
            error="NOT_FOUND",
            message=f"Zamówienie o SSCC {sscc} nie zostało znalezione",
            ts=datetime.utcnow().isoformat() + "Z"
        )
        return jsonify(err.__dict__), 404

    return jsonify(order), 200