import allure
import pytest

from clients.order_client import OrderClient
from data.orders import BASE_PAYLOAD, COLOR_CASES


@allure.feature("Заказы")
@allure.story("Создание заказа")
class TestOrderCreate:

    @allure.title("Создание заказа: {case}")
    @pytest.mark.parametrize("colors", COLOR_CASES)
    def test_create_order_with_colors(self, order_client: OrderClient, colors):
        payload = dict(BASE_PAYLOAD)
        if colors is not None:
            payload["color"] = colors

        response = order_client.create_order(payload)

        assert response.status_code == 201
        body = response.json()
        assert "track" in body
        assert isinstance(body["track"], int)

        # Teardown внутри теста: отменяем заказ, чтобы не засорять базу
        order_client.cancel_order(body["track"])