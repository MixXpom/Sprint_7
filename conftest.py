import pytest

from clients.courier_client import CourierClient
from generator_user import register_new_courier_and_return_login_password


@pytest.fixture
def courier_client():
    return CourierClient()


@pytest.fixture
def generated_courier():
    """Создаёт уникального курьера через генератор.

    Возвращает кортеж (login, password, first_name).
    Автоматически НЕ удаляет курьера — удаление добавишь, когда в API появится ручка удаления.
    """
    login, password, first_name = register_new_courier_and_return_login_password()
    return {"login": login, "password": password, "first_name": first_name}