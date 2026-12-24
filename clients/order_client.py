import requests
import allure

class OrderClient:
    def __init__(self, base_url: str = "https://qa-scooter.education-services.ru"):
        self.base_url = base_url
        self.create_endpoint = f"{base_url}/api/v1/orders"

    @allure.step("POST /api/v1/orders — создание заказа")
    def create_order(self, payload: dict) -> requests.Response:
        return requests.post(self.create_endpoint, json=payload)
    
    @allure.step("PUT /api/v1/orders/cancel — отмена заказа")
    def cancel_order(self, track) -> requests.Response:
        return requests.put(f"{self.base_url}/api/v1/orders/cancel", json={"track": track}, timeout=30)

    @allure.step("GET /api/v1/orders — получение списка заказов")
    def show_order(self, **params) -> requests.Response:
        return requests.get(self.create_endpoint, params=params, timeout=30)