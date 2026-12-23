import requests
import allure
import pytest
from clients.order_client import OrderClient

class TestListOrder:
    
    @allure.title("В теле ответа возвращается список заказов")
    def test_orders_list_returns_list(self, order_client: OrderClient):
        response = order_client.get_orders_list()

        assert response.status_code == 200, (
            f"Ожидался 200, получен {response.status_code}. Тело: {response.text}"
        )

        body = response.json()
        assert "orders" in body, f"В теле ответа должен быть ключ 'orders', получено: {body}"
        assert isinstance(body["orders"], list), (
            f"Поле 'orders' должно быть списком, получен тип: {type(body['orders']).__name__}"
        )

    @allure.title("Если список не пуст, заказы содержат ключевые поля")
    def test_orders_list_items_structure(self, order_client: OrderClient):
        response = order_client.get_orders_list()

        assert response.status_code == 200
        orders = response.json()["orders"]

        # Проверяем структуру только если в списке есть заказы
        if orders:
            sample = orders[0]
            assert "id" in sample, f"У заказа должен быть 'id', получено: {sample}"
            assert "track" in sample, f"У заказа должен быть 'track', получено: {sample}"