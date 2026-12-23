import random
import uuid
from locust import HttpUser, task, between

class MicroserviceUser(HttpUser):
    # Wait between 0.1 and 0.5 seconds between tasks to simulate high concurrent load
    wait_time = between(0.1, 0.5)

    @task(3)
    def check_health(self):
        """Test health endpoint and record response time and active pod"""
        with self.client.get("/health", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Health check failed: {response.status_code}")

    @task(5)
    def place_order(self):
        """
        Creates an order which exercises:
        1. Order Service
        2. Service Discovery -> User Service
        3. Service Discovery -> Product Service
        4. Write to Database
        """
        order_id = f"ord-{uuid.uuid4().hex[:8]}"
        payload = {
            "id": order_id,
            "user_id": "u101",
            "product_id": "p201",
            "quantity": random.randint(1, 5)
        }
        with self.client.post("/orders", json=payload, catch_response=True) as response:
            if response.status_code == 201:
                response.success()
            else:
                response.failure(f"Create order failed: {response.text}")

    @task(2)
    def list_orders(self):
        """Query list of all orders from database"""
        with self.client.get("/orders", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"List orders failed: {response.status_code}")
