Write-Host "Starting Locust Load Testing Web Interface on http://localhost:8089" -ForegroundColor Green
Write-Host "Target Host: http://127.0.0.1:5007 (or minikube service url)" -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop.`n" -ForegroundColor Cyan
python -m locust -f c:\Users\vinay\Downloads\cloud-microservices-lab\locust\locustfile.py --host http://127.0.0.1:5007
