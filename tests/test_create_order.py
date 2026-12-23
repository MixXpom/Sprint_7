import allure
import pytest

from clients.order_client import OrderClient

BASE_PAYLOAD = {
    "firstName": "Иван",
    "lastName": "Иванов",
    "address": "Москва, ул. Апишная, 1",
    "metroStation": "1",
    "phone": "+7 987 654-32-11",
    "rentTime": 5,
    "deliveryDate": "2026-12-26",
    "comment": "Тестовый заказ",
}

# Варианты параметризации: один цвет, оба цвета, без цвета
COLOR_CASES = [
    pytest.param(["BLACK"], id="один цвет BLACK"),
    pytest.param(["GREY"], id="один цвет GREY"),
    pytest.param(["BLACK", "GREY"], id="оба цвета"),
    pytest.param(None, id="без цвета"),
]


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

        assert response.status_code == 201, (
            f"Ожидался 201, получен {response.status_code}. Тело: {response.text}"
        )
        body = response.json()
        assert "track" in body, f"В теле ответа должен быть track, получено: {body}"
        assert isinstance(body["track"], int), (
            f"track должен быть числом, получено: {body['track']!r}"
        )

        # Teardown внутри теста: отменяем заказ, чтобы не засорять базу
        order_client.cancel_order(body["track"])