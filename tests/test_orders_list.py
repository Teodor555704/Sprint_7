import allure
import requests

from helpers import ORDERS_ENDPOINT


@allure.title('В ответе на запрос списка заказов возвращается список orders')
def test_get_orders_list_returns_orders():
    with allure.step('Отправляем запрос на получение списка заказов'):
        response = requests.get(ORDERS_ENDPOINT)
    with allure.step('Проверяем код ответа и тело'):
        assert response.status_code == 200
        orders = response.json().get('orders')
        assert isinstance(orders, list)
