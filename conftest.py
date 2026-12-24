import pytest
import requests
import logging
from clients.courier_client import CourierClient
from clients.order_client import OrderClient
from generator_user import register_new_courier_and_return_login_password

logger = logging.getLogger(__name__)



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
    if not result:
        raise RuntimeError(
            "Не удалось создать курьера перед тестом — стенд недоступен или регистрация не прошла"
        )

    login, password, first_name = result
    courier = {"login": login, "password": password, "firstName": first_name}

    yield courier

    # Teardown: логинимся, достаём id и удаляем курьера
    try:
        response = courier_client.login_courier({"login": login, "password": password})
        if response.status_code == 200:
            courier_id = response.json().get("id")
            if courier_id:
                courier_client.delete_courier(courier_id)
        else:
            logger.warning(
                "Не удалось залогиниться для удаления курьера %s: статус %s",
                login, response.status_code,
            )
    except requests.RequestException:
        logger.warning("Не удалось удалить курьера %s — стенд недоступен", login)