import requests
import allure

from urls import CREATE_COURIER
from data import CourierData
from helpers import generate_random_string, delete_courier
from messages import ErrorMessages


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Курьера можно создать")
    def test_create_courier_success(self):
        login = generate_random_string()
        password = generate_random_string()
        first_name = generate_random_string()

        payload = CourierData.courier_body(login, password, first_name)

        response = requests.post(CREATE_COURIER, data=payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        delete_courier(login, password)

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_two_identical_couriers_returns_error(self, new_courier):
        payload = CourierData.courier_body(
            new_courier[0],
            new_courier[1],
            new_courier[2]
        )

        response = requests.post(CREATE_COURIER, data=payload)

        assert response.status_code == 409
        assert response.json()["message"] == ErrorMessages.COURIER_LOGIN_ALREADY_EXISTS

    @allure.title("Нельзя создать курьера без обязательного поля")
    def test_create_courier_without_required_field_returns_error(self):
        payload = {
            "password": generate_random_string(),
            "firstName": generate_random_string()
        }

        response = requests.post(CREATE_COURIER, data=payload)

        assert response.status_code == 400
        assert response.json()["message"] == ErrorMessages.CREATE_COURIER_NOT_ENOUGH_DATA

    @allure.title("Если логин уже существует, возвращается ошибка")
    def test_create_courier_with_existing_login_returns_error(self, new_courier):
        payload = CourierData.courier_body(
            new_courier[0],
            generate_random_string(),
            generate_random_string()
        )

        response = requests.post(CREATE_COURIER, data=payload)

        assert response.status_code == 409
        assert "message" in response.json()