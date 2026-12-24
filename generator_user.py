import requests
import random
import string

# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

# метод генерирует данные нового курьера БЕЗ регистрации в API
# возвращает словарь в формате API: login, password, firstName
def generate_new_courier_data():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }


# метод регистрации нового курьера возвращает список из логина, пароля и имени
# если регистрация не удалась, возвращает пустой список
def register_new_courier_and_return_login_password():
    login_pass = []

    # данные берём из той же функции — без дублирования кода
    payload = generate_new_courier_data()

    response = requests.post(' https://qa-scooter.education-services.ru/api/v1/courier', data=payload, timeout=30)

    if response.status_code == 201:
        return [payload["login"], payload["password"], payload["firstName"]]

        print(f"\n[generator] Попытка {attempt + 1} не удалась: "
              f"{response.status_code} {response.text}")

    return []
