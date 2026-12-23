import os
import json
import redis
from flask import Flask, request, jsonify

app = Flask(__name__)

# Environment configuration
POD_NAME = os.environ.get("HOSTNAME", "product-service-local")
DB_HOST = os.environ.get("DB_HOST", "product-db")
DB_PORT = int(os.environ.get("DB_PORT", 6379))

# Connect to Database 2 (Redis)
r = redis.Redis(host=DB_HOST, port=DB_PORT, decode_responses=True)

@app.route('/health', methods=['GET'])
def health():
    db_status = "connected"
    try:
        r.ping()
    except Exception as e:
        db_status = f"error: {str(e)}"
    return jsonify({
        "service": "product-service",
        "status": "UP",
        "pod": POD_NAME,
        "database": db_status
    }), 200

@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json() or {}
    product_id = data.get("id")
    if not product_id:
        return jsonify({"error": "id is required"}), 400
    
    product_data = {
        "id": product_id,
        "name": data.get("name", "Standard Item"),
        "price": float(data.get("price", 10.0)),
        "stock": int(data.get("stock", 100))
    }
    r.set(f"product:{product_id}", json.dumps(product_data))
    r.sadd("products:all", product_id)
    
    return jsonify({
        "message": "Product created successfully",
        "product": product_data,
        "handled_by_pod": POD_NAME
    }), 201

@app.route('/products/<product_id>', methods=['GET'])
def get_product(product_id):
    val = r.get(f"product:{product_id}")
    if not val:
        return jsonify({"error": f"Product {product_id} not found", "handled_by_pod": POD_NAME}), 404
    product_data = json.loads(val)
    return jsonify({
        "product": product_data,
        "handled_by_pod": POD_NAME
    }), 200

@app.route('/products', methods=['GET'])
def list_products():
    product_ids = r.smembers("products:all") or []
    products = []
    for pid in product_ids:
        val = r.get(f"product:{pid}")
        if val:
            products.append(json.loads(val))
    return jsonify({
        "count": len(products),
        "products": products,
        "handled_by_pod": POD_NAME
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
