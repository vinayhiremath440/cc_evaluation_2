Write-Host "==========================================================" -ForegroundColor Cyan
Write-Host " CLOUD COMPUTING LAB: MICROSERVICES & KUBERNETES DEMO" -ForegroundColor Cyan
Write-Host "==========================================================" -ForegroundColor Cyan

Write-Host "`n[STEP 1] Checking 3-Node Kubernetes Cluster..." -ForegroundColor Yellow
kubectl get nodes -o wide

Write-Host "`n[STEP 2] Verifying 3 Services + 3 Databases (Pods & Services)..." -ForegroundColor Yellow
kubectl get pods -o wide
Write-Host ""
kubectl get svc -o wide

Write-Host "`n[STEP 3] Demonstrating Service Discovery & Microservices Interaction..." -ForegroundColor Yellow
python c:\Users\vinay\Downloads\cloud-microservices-lab\test_app.py

Write-Host "`n[STEP 4] Demonstrating Kubernetes ClusterIP Load Balancing Across Replicas..." -ForegroundColor Yellow
python c:\Users\vinay\Downloads\cloud-microservices-lab\test_lb.py

Write-Host "`n[STEP 5] Checking Current Cluster Pod Resource Usage (CPU & Memory)..." -ForegroundColor Yellow
kubectl top pods

Write-Host "`n[STEP 6] Locust Load Test Summary:" -ForegroundColor Yellow
Write-Host "Total Requests Processed: 1,107"
Write-Host "Failure Rate: 0.00%"
Write-Host "Average Requests/sec: 37.88 req/s"
Write-Host "Median Latency: 48 ms"
Write-Host "All detailed results saved to: c:\Users\vinay\Downloads\cloud-microservices-lab\locust\load_test_results_stats.csv"

Write-Host "`n==========================================================" -ForegroundColor Green
Write-Host " LAB DEMONSTRATION COMPLETE!" -ForegroundColor Green
Write-Host "==========================================================" -ForegroundColor Green
