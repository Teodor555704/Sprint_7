import allure
import requests

from helpers import ORDERS_ENDPOINT


@allure.feature('Список заказов')
class TestOrdersList:

    @allure.title('В теле ответа возвращается список заказов')
    def test_orders_list_returns_orders_list(self):
        with allure.step('Запрашиваем список заказов'):
            response = requests.get(ORDERS_ENDPOINT)
        with allure.step('Проверяем код ответа и тело'):
            assert response.status_code == 200
            assert isinstance(response.json()['orders'], list)
