import os
import json
import redis
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# Environment configuration
POD_NAME = os.environ.get("HOSTNAME", "order-service-local")
DB_HOST = os.environ.get("DB_HOST", "order-db")
DB_PORT = int(os.environ.get("DB_PORT", 6379))

# Kubernetes Service Discovery URLs
USER_SERVICE_URL = os.environ.get("USER_SERVICE_URL", "http://user-service:5000")
PRODUCT_SERVICE_URL = os.environ.get("PRODUCT_SERVICE_URL", "http://product-service:5000")

# Connect to Database 3 (Redis)
r = redis.Redis(host=DB_HOST, port=DB_PORT, decode_responses=True)

@app.route('/health', methods=['GET'])
def health():
    db_status = "connected"
    try:
        r.ping()
    except Exception as e:
        db_status = f"error: {str(e)}"
    return jsonify({
        "service": "order-service",
        "status": "UP",
        "pod": POD_NAME,
        "database": db_status,
        "discovered_services": {
            "user_service": USER_SERVICE_URL,
            "product_service": PRODUCT_SERVICE_URL
        }
    }), 200

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json() or {}
    order_id = data.get("id")
    user_id = data.get("user_id")
    product_id = data.get("product_id")
    quantity = int(data.get("quantity", 1))

    if not order_id or not user_id or not product_id:
        return jsonify({"error": "id, user_id, and product_id are required"}), 400

    # 1. SERVICE DISCOVERY: Call User Service
    user_resp_pod = "unknown"
    try:
        user_res = requests.get(f"{USER_SERVICE_URL}/users/{user_id}", timeout=3)
        if user_res.status_code != 200:
            return jsonify({"error": f"Service Discovery: User {user_id} not found via {USER_SERVICE_URL}"}), 400
        user_data = user_res.json().get("user", {})
        user_resp_pod = user_res.json().get("handled_by_pod", "unknown")
    except Exception as e:
        return jsonify({"error": f"Failed to reach user-service: {str(e)}"}), 503

    # 2. SERVICE DISCOVERY: Call Product Service
    product_resp_pod = "unknown"
    try:
        prod_res = requests.get(f"{PRODUCT_SERVICE_URL}/products/{product_id}", timeout=3)
        if prod_res.status_code != 200:
            return jsonify({"error": f"Service Discovery: Product {product_id} not found via {PRODUCT_SERVICE_URL}"}), 400
        prod_data = prod_res.json().get("product", {})
        product_resp_pod = prod_res.json().get("handled_by_pod", "unknown")
    except Exception as e:
        return jsonify({"error": f"Failed to reach product-service: {str(e)}"}), 503

    unit_price = float(prod_data.get("price", 0))
    total_price = round(unit_price * quantity, 2)

    order_record = {
        "order_id": order_id,
        "user_id": user_id,
        "user_name": user_data.get("name"),
        "product_id": product_id,
        "product_name": prod_data.get("name"),
        "unit_price": unit_price,
        "quantity": quantity,
        "total_price": total_price,
        "status": "CONFIRMED",
        "handled_by": {
            "order_service_pod": POD_NAME,
            "user_service_pod": user_resp_pod,
            "product_service_pod": product_resp_pod
        }
    }

    # Save to Database 3 (order-db)
    r.set(f"order:{order_id}", json.dumps(order_record))
    r.sadd("orders:all", order_id)

    return jsonify({
        "message": "Order created successfully",
        "order": order_record
    }), 201

@app.route('/orders/<order_id>', methods=['GET'])
def get_order(order_id):
    val = r.get(f"order:{order_id}")
    if not val:
        return jsonify({"error": f"Order {order_id} not found", "handled_by_pod": POD_NAME}), 404
    return jsonify({
        "order": json.loads(val),
        "handled_by_pod": POD_NAME
    }), 200

@app.route('/orders', methods=['GET'])
def list_orders():
    order_ids = r.smembers("orders:all") or []
    orders = []
    for oid in order_ids:
        val = r.get(f"order:{oid}")
        if val:
            orders.append(json.loads(val))
    return jsonify({
        "count": len(orders),
        "orders": orders,
        "handled_by_pod": POD_NAME
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
