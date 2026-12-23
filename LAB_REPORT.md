# Cloud Computing Lab Report: Microservices, Kubernetes & Locust Load Testing

## 1. Project Overview & Architecture

This lab implements a cloud-native **E-Commerce Microservices Architecture** deployed on a **3-Node Kubernetes Cluster**, demonstrating **Service Discovery**, **Load Balancing**, and **Performance/Stress Testing using Locust**.

### System Components:
1. **User Service (`user-service`)**:
   - Manages user profiles (ID, name, email).
   - Dedicated Database: **`user-db`** (Redis Key-Value Store).
   - Replicas: 3 pods.
2. **Product Catalog Service (`product-service`)**:
   - Manages product inventory (ID, name, price, stock).
   - Dedicated Database: **`product-db`** (Redis Key-Value Store).
   - Replicas: 3 pods.
3. **Order Service (`order-service`)**:
   - Orchestrates order placement by querying User and Product services.
   - Dedicated Database: **`order-db`** (Redis Store).
   - Replicas: 3 pods.
   - External Entrypoint: NodePort `30080`.

---

## 2. Kubernetes Cluster Details

- **Cluster Technology**: Minikube Multi-Node Cluster
- **Nodes (3 Nodes)**:
  - `minikube` (Control Plane)
  - `minikube-m02` (Worker Node 1)
  - `minikube-m03` (Worker Node 2)
- **Container Runtime**: Containerd
- **Addons**: Metrics-Server (for CPU/Memory tracking)

```bash
kubectl get nodes -o wide
```

---

## 3. Service Discovery Implementation

In Kubernetes, services communicate using internal DNS records created automatically by CoreDNS:
- Order Service discovers User Service via: `http://user-service:5000`
- Order Service discovers Product Service via: `http://product-service:5000`
- Services discover their respective databases via: `user-db:6379`, `product-db:6379`, `order-db:6379`

### Cross-Service Response Evidence:
When an order is created, the response returns the handling pod names:
```json
{
  "message": "Order created successfully",
  "order": {
    "order_id": "ord-1001",
    "product_name": "Cloud Computing Microservices Handbook",
    "quantity": 3,
    "total_price": 238.5,
    "user_name": "Vinay Kumar",
    "status": "CONFIRMED",
    "handled_by": {
      "order_service_pod": "order-service-698848b8fd-99qdr",
      "user_service_pod": "user-service-7c5b498c66-dfxwf",
      "product_service_pod": "product-service-588dbd774d-hvxqv"
    }
  }
}
```

---

## 4. Kubernetes Load Balancing Evidence

Because each service runs 3 replicas across different nodes, incoming requests to Kubernetes Services (`ClusterIP` and `NodePort`) are distributed automatically.

### Test of 10 Sequential Requests:
- **User Service Pods Distribution**:
  - `user-service-7c5b498c66-gtlcg`: 5 requests
  - `user-service-7c5b498c66-94wq2`: 5 requests
- **Product Service Pods Distribution**:
  - `product-service-588dbd774d-h74xx`: 4 requests
  - `product-service-588dbd774d-hvxqv`: 3 requests
  - `product-service-588dbd774d-jkdvv`: 3 requests

---

## 5. Locust Load Testing & Stress Results

Locust was executed with **20 concurrent virtual users**, generating continuous load across the microservice mesh for **30 seconds**.

### Performance Summary:
- **Total Requests Processed**: `1,107 requests`
- **Failure Count**: `0`
- **Failure Rate**: `0.00%`
- **Throughput**: `37.88 requests/second`
- **Response Latency**:
  - Median (50%): `48 ms`
  - 80th Percentile: `130 ms`
  - 95th Percentile: `1,100 ms`

### Resource Utilization During Load (`kubectl top pods`):
- `order-service-698848b8fd-pn527`: 96m CPU, 86Mi Memory
- `order-service-698848b8fd-xx5jc`: 94m CPU, 85Mi Memory
- `order-service-698848b8fd-99qdr`: 56m CPU, 84Mi Memory
- `order-db`: 37m CPU, 6Mi Memory
- `product-service` & `user-service` pods: Balanced between 6m - 8m CPU

---

## 6. How to Run the Demo for Your Guide

Open PowerShell and execute:

```powershell
cd c:\Users\vinay\Downloads\cloud-microservices-lab
powershell -ExecutionPolicy Bypass -File .\run_demo.ps1
```

To run an interactive Locust web GUI:
```powershell
powershell -ExecutionPolicy Bypass -File .\start_locust_gui.ps1
```
Then open: `http://localhost:8089` in your web browser.
