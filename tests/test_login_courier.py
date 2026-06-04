import requests
import allure

from urls import LOGIN_COURIER
from helpers import generate_random_string


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_courier_can_login(self, new_courier):
        payload = {
            "login": new_courier[0],
            "password": new_courier[1]
        }

        response = requests.post(LOGIN_COURIER, data=payload)

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Для авторизации нужны все обязательные поля")
    def test_login_without_required_field_returns_error(self, new_courier):
        payload = {
         "password": new_courier[1]
        }

        response = requests.post(LOGIN_COURIER, data=payload)

        assert response.status_code == 400
        assert "message" in response.json()

    @allure.title("Ошибка, если неверный пароль")
    def test_login_with_wrong_password_returns_error(self, new_courier):
        payload = {
            "login": new_courier[0],
            "password": generate_random_string()
        }

        response = requests.post(LOGIN_COURIER, data=payload)

        assert response.status_code == 404
        assert "message" in response.json()

    @allure.title("Ошибка, если авторизоваться под несуществующим пользователем")
    def test_login_nonexistent_courier_returns_error(self):
        payload = {
            "login": generate_random_string(),
            "password": generate_random_string()
        }

        response = requests.post(LOGIN_COURIER, data=payload)

        assert response.status_code == 404
        assert "message" in response.json()