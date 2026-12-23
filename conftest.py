import pytest

from clients.courier_client import CourierClient
from generator_user import register_new_courier_and_return_login_password


@pytest.fixture
def courier_client():
    return CourierClient()


@pytest.fixture
def generated_courier():
    """Создаёт уникального курьера через генератор из generator_user.py.

    Возвращает словарь с ключами в формате API: login, password, firstName.
    """
    result = register_new_courier_and_return_login_password()
    assert result, "Генератор вернул пустой список — регистрация курьера не удалась"

    login, password, first_name = result  # распаковка списка из трёх строк
    return {"login": login, "password": password, "firstName": first_name}