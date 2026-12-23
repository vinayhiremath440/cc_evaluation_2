import requests
import json

print("=== PLACING 10 ORDERS TO DEMONSTRATE SERVICE DISCOVERY LOAD BALANCING ===")
user_pods = {}
product_pods = {}

for i in range(1, 11):
    res = requests.post("http://127.0.0.1:5007/orders", json={
        "id": f"ord-batch-{i}",
        "user_id": "u101",
        "product_id": "p201",
        "quantity": i
    })
    data = res.json().get("order", {})
    u_pod = data.get("handled_by", {}).get("user_service_pod", "unknown")
    p_pod = data.get("handled_by", {}).get("product_service_pod", "unknown")
    user_pods[u_pod] = user_pods.get(u_pod, 0) + 1
    product_pods[p_pod] = product_pods.get(p_pod, 0) + 1

print("\n--- User Service Pod Distribution (ClusterIP Load Balancing) ---")
for pod, count in user_pods.items():
    print(f"  {pod}: {count} calls")

print("\n--- Product Service Pod Distribution (ClusterIP Load Balancing) ---")
for pod, count in product_pods.items():
    print(f"  {pod}: {count} calls")
