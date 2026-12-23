import requests
import allure
import pytest
from clients.courier_client import CourierClient

REQUIRED_FIELDS = ["login", "password", "firstName"]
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

        assert response.status_code == 200, (f"Курьер должен быть создан и авторизоваться, получен {response.status_code}. Тело: {response.text}")
        assert "id" in response.json(), f"В ответе должен быть id курьера, получено: {response.json()}"

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_fail_create_duplicate_deliveryman(self, courier_client: CourierClient, generated_courier): 
        # Первый — успешный
        second = courier_client.create_courier(generated_courier)

        assert second.status_code == 409, (f"Ожидался 409 (конфликт), получен {second.status_code}. Тело: {second.text}")
        body = second.json()
        assert body.get("message") == "Этот логин уже используется", (f"Ожидалось сообщение 'Этот логин уже используется', получено: {body}")

    @allure.title("Создание курьера с логином, который уже есть, возвращает ошибку")
    def test_fail_create_deliveryman_dublicat_login(self, courier_client: CourierClient, generated_courier):
        # Тот же логин, но другие пароль и имя
        payload = {
            "login": generated_courier["login"],
            "password": "another_password",
            "firstName": "Другое Имя",
        }
        response = courier_client.create_courier(payload)

        assert response.status_code == 409, (f"Ожидался 409 при существующем логине, получен {response.status_code}. Тело: {response.text}")
    
    @allure.title("Без каждого обязательного поля запрос возвращает ошибку")
    @pytest.mark.parametrize("missing_field", REQUIRED_FIELDS, ids=[f"без поля {f}" for f in REQUIRED_FIELDS])
    def test_wrong_create_without_field(elf, courier_client: CourierClient, generated_courier, missing_field):
        courier_client.create_courier(generated_courier)
        payload = dict(generated_courier)
        payload.pop(missing_field)  # удаляем одно обязательное поле

        response = courier_client.create_courier(payload)

        assert response.status_code == 400, (f"Ожидался 400 без поля '{missing_field}', получен {response.status_code}. Тело: {response.text}")
        assert "message" in response.json(), (f"В ответе должно быть сообщение об ошибке, получено: {response.json()}")


    @allure.title("Пустое значение обязательного поля тоже возвращает ошибку")
    @pytest.mark.parametrize("empty_field", REQUIRED_FIELDS, ids=[f"пустое поле {f}" for f in REQUIRED_FIELDS])
    def test_wrong_create_deliveryman_empty_field(self, courier_client: CourierClient, generated_courier, empty_field):
        payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
        }
        payload[empty_field] = ""  # поле есть, но пустое

        response = courier_client.create_courier(payload)

        assert response.status_code == 400, (f"Ожидался 400 с пустым полем '{empty_field}', получен {response.status_code}. Тело: {response.text}")

    @allure.title("Успешный запрос возвращает ровно {'ok': true}")
    def test_create_courier_response_body(self, courier_client: CourierClient, generated_courier):
        response = courier_client.create_courier(generated_courier)

        assert response.status_code == 201
        assert response.json() == {"ok": True}, (
            f"Тело ответа должно быть ровно {{'ok': True}}, получено: {response.json()}"
        )