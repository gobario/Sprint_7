import random
import string
import requests
import allure

from urls import CREATE_COURIER, LOGIN_COURIER


def generate_random_string(length=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


@allure.step("Создать нового уникального курьера")
def register_new_courier_and_return_login_password():
    login = generate_random_string()
    password = generate_random_string()
    first_name = generate_random_string()

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(CREATE_COURIER, data=payload)

    if response.status_code == 201:
        return [login, password, first_name]

    return []


@allure.step("Удалить курьера после теста")
def delete_courier(login, password):
    response = requests.post(LOGIN_COURIER, data={
        "login": login,
        "password": password
    })

    if response.status_code == 200:
        courier_id = response.json()["id"]
        requests.delete(f"{CREATE_COURIER}/{courier_id}")