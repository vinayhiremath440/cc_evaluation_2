import os
import json
import redis
from flask import Flask, request, jsonify

app = Flask(__name__)

# Environment configuration
POD_NAME = os.environ.get("HOSTNAME", "user-service-local")
DB_HOST = os.environ.get("DB_HOST", "user-db")
DB_PORT = int(os.environ.get("DB_PORT", 6379))

# Connect to Database 1 (Redis)
r = redis.Redis(host=DB_HOST, port=DB_PORT, decode_responses=True)

@app.route('/health', methods=['GET'])
def health():
    db_status = "connected"
    try:
        r.ping()
    except Exception as e:
        db_status = f"error: {str(e)}"
    return jsonify({
        "service": "user-service",
        "status": "UP",
        "pod": POD_NAME,
        "database": db_status
    }), 200

@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json() or {}
    user_id = data.get("id")
    if not user_id:
        return jsonify({"error": "id is required"}), 400
    
    user_data = {
        "id": user_id,
        "name": data.get("name", "Unknown"),
        "email": data.get("email", "")
    }
    r.set(f"user:{user_id}", json.dumps(user_data))
    r.sadd("users:all", user_id)
    
    return jsonify({
        "message": "User created successfully",
        "user": user_data,
        "handled_by_pod": POD_NAME
    }), 201

@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    val = r.get(f"user:{user_id}")
    if not val:
        return jsonify({"error": f"User {user_id} not found", "handled_by_pod": POD_NAME}), 404
    user_data = json.loads(val)
    return jsonify({
        "user": user_data,
        "handled_by_pod": POD_NAME
    }), 200

@app.route('/users', methods=['GET'])
def list_users():
    user_ids = r.smembers("users:all") or []
    users = []
    for uid in user_ids:
        val = r.get(f"user:{uid}")
        if val:
            users.append(json.loads(val))
    return jsonify({
        "count": len(users),
        "users": users,
        "handled_by_pod": POD_NAME
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
