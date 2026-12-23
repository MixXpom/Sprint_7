import pytest
import requests

from clients.courier_client import CourierClient
from clients.order_client import OrderClient
from generator_user import register_new_courier_and_return_login_password


@pytest.fixture
def courier_client():
    return CourierClient()

@pytest.fixture
def order_client():
    return OrderClient()

@pytest.fixture
def generated_courier(courier_client):
    """Создаёт уникального курьера через генератор и удаляет его после теста.
    Возвращает словарь с ключами: login, password, firstName.
    """
    result = register_new_courier_and_return_login_password()
    assert result, "Генератор вернул пустой список — регистрация курьера не удалась"

    login, password, first_name = result
    courier = {"login": login, "password": password, "firstName": first_name}

    yield courier

    # Teardown: логинимся, достаём id и удаляем курьера
    # Ошибка стенда здесь не должна помечать тест как ERROR.
    try:
        response = courier_client.login_courier({"login": login, "password": password})
        if response.status_code == 200:
            courier_id = response.json().get("id")
            if courier_id:
                courier_client.delete_courier(courier_id)
    except requests.RequestException:
        print(f"\n[teardown] Не удалось удалить курьера {login} — стенд недоступен")