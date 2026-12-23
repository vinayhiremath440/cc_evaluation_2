import requests
import json

print("=== 1. CREATING USER ===")
u_res = requests.post("http://127.0.0.1:5005/users", json={
    "id": "u101",
    "name": "Vinay Kumar",
    "email": "vinay@example.com"
})
print("User Service Response:", json.dumps(u_res.json(), indent=2))

print("\n=== 2. CREATING PRODUCT ===")
p_res = requests.post("http://127.0.0.1:5006/products", json={
    "id": "p201",
    "name": "Cloud Computing Microservices Handbook",
    "price": 79.50,
    "stock": 500
})
print("Product Service Response:", json.dumps(p_res.json(), indent=2))

print("\n=== 3. PLACING ORDER (TESTING SERVICE DISCOVERY & CROSS-SERVICE CALLS) ===")
o_res = requests.post("http://127.0.0.1:5007/orders", json={
    "id": "ord-1001",
    "user_id": "u101",
    "product_id": "p201",
    "quantity": 3
})
print("Order Service Response:", json.dumps(o_res.json(), indent=2))

print("\n=== 4. TESTING LOAD BALANCING (10 REQUESTS TO ORDER SERVICE) ===")
pods_hit = {}
for i in range(10):
    res = requests.get("http://127.0.0.1:5007/health")
    pod = res.json().get("pod", "unknown")
    pods_hit[pod] = pods_hit.get(pod, 0) + 1

print("Distribution across order-service replicas:")
for pod, count in pods_hit.items():
    print(f"  Pod {pod}: {count} requests handled")
