import requests


class CourierClient:
    def __init__(self, base_url: str = " https://qa-scooter.education-services.ru"):
        self.base_url = base_url
        self.create_endpoint = f"{base_url}/api/v1/courier"
        self.login_endpoint = f"{base_url}/api/v1/courier/login"

    def create_courier(self, payload: dict) -> requests.Response:
        """POST /api/v1/courier — создание курьера."""
        return requests.post(self.create_endpoint, data=payload, timeout=10)

    def login_courier(self, payload: dict) -> requests.Response:
        """POST /api/v1/courier/login — логин курьера."""
        return requests.post(self.login_endpoint, json=payload, timeout=30)

    def delete_courier(self, courier_id) -> requests.Response:
        """DELETE /api/v1/courier/{id} — удаление курьера."""
        return requests.delete(f"{self.base_url}/api/v1/courier/{courier_id}")