import requests
import allure

from urls import ORDERS


@allure.feature("Список заказов")
class TestListOrders:

    @allure.title("В тело ответа возвращается список заказов")
    def test_get_orders_returns_orders_list(self):
        response = requests.get(ORDERS)

        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)