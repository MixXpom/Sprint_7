import allure
import pytest

from clients.order_client import OrderClient
from data.orders import BASE_PAYLOAD


@allure.feature("Заказы")
@allure.story("Создание заказа")
class TestOrderCreate:

    @allure.title("Создание заказа без указания цвета")
    def test_create_order_without_color(self, order_client: OrderClient):
        payload = BASE_PAYLOAD.copy()
        response = order_client.create_order(payload)

        assert response.status_code == 201
        body = response.json()
        assert "track" in body and isinstance(body["track"], int)

        order_client.cancel_order(body["track"])

    @allure.title("Создание заказа с одним цветом (black)")
    def test_create_order_with_color(self, order_client: OrderClient):
        payload = {**BASE_PAYLOAD, "color": ["black"]}
        response = order_client.create_order(payload)

        assert response.status_code == 201
        body = response.json()
        assert "track" in body and isinstance(body["track"], int)

        order_client.cancel_order(body["track"])

    @allure.title("Создание заказа с двумя цветами (black и grey)")
    def test_create_order_with_two_colors(self, order_client: OrderClient):
        payload = {**BASE_PAYLOAD, "color": ["black", "grey"]}
        response = order_client.create_order(payload)

        assert response.status_code == 201
        body = response.json()
        assert "track" in body and isinstance(body["track"], int)

        order_client.cancel_order(body["track"])