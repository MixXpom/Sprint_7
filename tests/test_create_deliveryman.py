import requests
import allure
import pytest
from clients.courier_client import CourierClient
from generator_user import generate_new_courier_data

REQUIRED_FIELDS = ["login", "password"]
@allure.feature("Курьеры")
@allure.story("Создание курьера")
class TestCreateDeliveryman:

    @allure.title("Курьера можно создать: регистрация успешна, курьер авторизуется")
    def test_sucsess_create(self, courier_client: CourierClient, generated_courier):
         # Проверяем, что курьер реально существует: логин проходит и возвращает id.
        response = courier_client.login_courier({
            "login": generated_courier["login"],
            "password": generated_courier["password"],
        })

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_fail_create_duplicate_deliveryman(self, courier_client: CourierClient, generated_courier): 
        # Первый — успешный
        second = courier_client.create_courier(generated_courier)

        assert second.status_code == 409
        body = second.json()
        assert body.get("message") == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Создание курьера с логином, который уже есть, возвращает ошибку")
    def test_fail_create_deliveryman_dublicat_login(self, courier_client: CourierClient, generated_courier):
        # Тот же логин, но другие пароль и имя
        payload = {
            "login": generated_courier["login"],
            "password": "another_password",
        }
        response = courier_client.create_courier(payload)

        assert response.status_code == 409
    
    @allure.title("Без каждого обязательного поля запрос возвращает ошибку")
    @pytest.mark.parametrize("missing_field", REQUIRED_FIELDS, ids=[f"без поля {f}" for f in REQUIRED_FIELDS])
    def test_wrong_create_without_field(self, courier_client: CourierClient, missing_field):
        payload = generate_new_courier_data()
        payload.pop(missing_field)  # удаляем одно обязательное поле

        response = courier_client.create_courier(payload)

        assert response.status_code == 400


    @allure.title("Пустое значение обязательного поля тоже возвращает ошибку")
    @pytest.mark.parametrize("empty_field", REQUIRED_FIELDS, ids=[f"пустое поле {f}" for f in REQUIRED_FIELDS])
    def test_wrong_create_deliveryman_empty_field(self, courier_client: CourierClient, empty_field):
        payload = generate_new_courier_data()
        payload[empty_field] = ""  # поле есть, но пустое

        response = courier_client.create_courier(payload)

        assert response.status_code == 400

    @allure.title("Успешный запрос возвращает ровно {'ok': true}")
    def test_create_courier_response_body(self, courier_client: CourierClient):
        payload = generate_new_courier_data()
        response = courier_client.create_courier(payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}, f"Тело ответа: {response.json()}"
    
    @allure.title("Успешный запрос  ручка создания курьера считает firstName необязательным")
    def test_empty_first_name_is_accepted(self, courier_client: CourierClient):
        payload = generate_new_courier_data()
        payload["firstName"] = ""
        response = courier_client.create_courier(payload)

        assert response.status_code == 201   