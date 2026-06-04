import pytest
import requests
import allure

from urls import ORDERS
from data import OrderData


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors_returns_track(self, color):
        payload = OrderData.BASE_ORDER.copy()
        payload["color"] = color

        response = requests.post(ORDERS, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()