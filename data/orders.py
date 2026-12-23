import pytest

BASE_PAYLOAD = {
    "firstName": "Иван",
    "lastName": "Тестов",
    "address": "Москва, ул. Тестовая, 1",
    "metroStation": "4",
    "phone": "+7 900 000-00-00",
    "rentTime": 5,
    "deliveryDate": "2026-12-30",
    "comment": "Тестовый заказ",
}

COLOR_CASES = [
    pytest.param(["BLACK"], id="один цвет BLACK"),
    pytest.param(["GREY"], id="один цвет GREY"),
    pytest.param(["BLACK", "GREY"], id="оба цвета"),
    pytest.param(None, id="без цвета"),
]