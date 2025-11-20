from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    wait_time = between(1, 3)  # 每个用户请求间隔1-3秒

    @task
    def order_book(self):
        # 模拟请求/order接口，传参item和qty
        self.client.post("/order", json={"item": "book", "qty": 1})