import requests

class OrderClient:
    def __init__(self, base_url: str = " https://qa-scooter.education-services.ru"):
        self.base_url = base_url
        self.create_endpoint = f"{base_url}/api/v1/orders"

    def create_order(self, payload: dict) -> requests.Response:
        """POST /api/v1/orders — создание заказа."""
        return requests.post(self.create_endpoint, json=payload)

    def cancel_order(self, track) -> requests.Response:
        """PUT /api/v1/orders/cancel — отмена заказа (для teardown)."""
        return requests.put(f"{self.base_url}/api/v1/orders/cancel", json={"track": track})

    def show_order(self, **params) -> requests.Response:
        """GET /api/v1/orders — получение списка заказов."""
        return requests.get(self.create_endpoint, params=params)