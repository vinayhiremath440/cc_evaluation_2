# Cloud-Native Microservices on Kubernetes with Locust Load Testing

A cloud-native e-commerce microservices application deployed on a **3-node Kubernetes (Minikube) cluster**, demonstrating **Service Discovery**, **Load Balancing**, and **Stress Testing with Locust**.

## Architecture

- **3 Microservices** (Python / Flask + Gunicorn, 3 replicas each):
  - `user-service` (Port `5000`, ClusterIP) — User profile management
  - `product-service` (Port `5000`, ClusterIP) — Product catalog & inventory
  - `order-service` (Port `5000`, NodePort `30080`) — Order orchestration via Kubernetes Service Discovery
- **3 Dedicated Databases** (Database-per-Service pattern using Redis):
  - `user-db` (`user-db:6379`)
  - `product-db` (`product-db:6379`)
  - `order-db` (`order-db:6379`)

## Project Structure

```text
cloud-microservices-lab/
├── user-service/          # User microservice (Flask + Dockerfile)
├── product-service/       # Product microservice (Flask + Dockerfile)
├── order-service/         # Order microservice (Flask + Dockerfile)
├── k8s/
│   ├── 01-databases.yaml  # Redis Deployments & ClusterIP Services
│   └── 02-microservices.yaml # Microservice Deployments (3 replicas each) & Services
├── locust/
│   ├── locustfile.py      # Locust load test script
│   └── load_test_results_stats.csv
├── assets/                # Architecture & benchmark charts
├── test_app.py            # End-to-end service discovery test
├── test_lb.py             # Load balancing distribution test
├── run_demo.ps1           # Automated PowerShell demo script
├── start_locust_gui.ps1   # Launch Locust web UI
├── Cloud_Microservices_Presentation.pptx
└── Cloud_Microservices_Lab_Report.docx
```

## Quick Start

### 1. Deploy to Kubernetes
```powershell
kubectl apply -f k8s/01-databases.yaml
kubectl apply -f k8s/02-microservices.yaml
kubectl get pods -o wide
```

### 2. Run the Automated Demo
```powershell
powershell -ExecutionPolicy Bypass -File .\run_demo.ps1
```

### 3. Run Locust Load Test
```powershell
powershell -ExecutionPolicy Bypass -File .\start_locust_gui.ps1
```
Open `http://localhost:8089` in your browser to start swarming.

## Benchmark Summary (Locust)
- **Virtual Users:** 20 concurrent users (30s duration)
- **Total Requests:** 1,107
- **Failure Rate:** 0.00%
- **Throughput:** 37.88 req/s
- **Median Latency:** 48 ms
