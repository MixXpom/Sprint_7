import requests
import allure
import pytest
from clients.order_client import OrderClient

class TestListOrder:

    @allure.title("В теле ответа возвращается список заказов")
    def test_orders_list_returns_list(self, order_client: OrderClient):
        response = order_client.show_order()

        assert response.status_code == 200

        body = response.json()
        assert "orders" in body
        assert isinstance(body["orders"], list)
