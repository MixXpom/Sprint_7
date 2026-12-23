import allure
import pytest

from clients.courier_client import CourierClient

# Обязательные поля ручки логина
REQUIRED_FIELDS = ["login", "password"]


@allure.feature("Курьеры")
@allure.story("Логин курьера")
class TestDeliverymanLogin:

    @allure.title("Курьер может авторизоваться: код 200 и в ответе есть id")
    def test_login_courier_success(self, courier_client: CourierClient, generated_courier):
        payload = {
            "login": generated_courier["login"],
            "password": generated_courier["password"],
        }
        response = courier_client.login_courier(payload)

        assert response.status_code == 200, (f"Ожидался 200, получен {response.status_code}. Тело: {response.text}")
        body = response.json()
        assert "id" in body, f"В ответе должен быть id курьера, получено: {body}"
        assert isinstance(body["id"], int), f"id должен быть числом, получено: {body['id']!r}"

    @allure.title("Неправильный пароль: запрос возвращает ошибку")
    def test_login_wrong_password_fails(self, courier_client: CourierClient, generated_courier):
        payload = {
            "login": generated_courier["login"],
            "password": "wrong_password",
        }
        response = courier_client.login_courier(payload)

        assert response.status_code == 404, (f"Ожидался 404 при неверном пароле, получен {response.status_code}. Тело: {response.text}")
        body = response.json()
        assert "message" in body, f"В ответе должно быть сообщение об ошибке, получено: {body}"
        assert body.get("message") == "Учетная запись не найдена", (f"Ожидалось сообщение 'Учетная запись не найдена', получено: {body}")

    @allure.title("Неправильный логин: запрос возвращает ошибку")
    def test_login_wrong_login_fails(self, courier_client: CourierClient, generated_courier):
        payload = {
            "login": "nonexistent_login_123",
            "password": generated_courier["password"],
        }
        response = courier_client.login_courier(payload)

        assert response.status_code == 404, (f"Ожидался 404 при неверном логине, получен {response.status_code}. Тело: {response.text}")
        body = response.json()
        assert body.get("message") == "Учетная запись не найдена", (f"Ожидалось сообщение 'Учетная запись не найдена', получено: {body}")

    @allure.title("Авторизация под несуществующим пользователем возвращает ошибку")
    def test_login_nonexistent_user_fails(self, courier_client: CourierClient):
        payload = {
            "login": "totally_unknown_user",
            "password": "some_password",
        }
        response = courier_client.login_courier(payload)

        assert response.status_code == 404, (f"Ожидался 404 для несуществующего пользователя, получен {response.status_code}. Тело: {response.text}")
        body = response.json()
        assert body.get("message") == "Учетная запись не найдена", (f"Ожидалось сообщение 'Учетная запись не найдена', получено: {body}")

    @allure.title("Без каждого обязательного поля запрос возвращает ошибку")
    @pytest.mark.parametrize("missing_field", REQUIRED_FIELDS,
                             ids=[f"без поля {f}" for f in REQUIRED_FIELDS])
    def test_login_missing_field_fails(self, courier_client: CourierClient,
                                       generated_courier, missing_field):
        payload = {
            "login": generated_courier["login"],
            "password": generated_courier["password"],
        }
        payload.pop(missing_field)  # удаляем одно обязательное поле
        response = courier_client.login_courier(payload)

        assert response.status_code == 400, (f"Ожидался 400 без поля '{missing_field}', получен {response.status_code}. Тело: {response.text}")
        body = response.json()
        assert "message" in body, f"В ответе должно быть сообщение об ошибке, получено: {body}"
        assert body.get("message") == "Недостаточно данных для входа", (f"Ожидалось сообщение 'Недостаточно данных для входа', получено: {body}")