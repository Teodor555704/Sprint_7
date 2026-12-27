from datetime import datetime, timedelta

import allure
import pytest
import requests

from helpers import ORDERS_ENDPOINT


def make_order_payload(color):
    return {
        'firstName': 'Иван',
        'lastName': 'Иванов',
        'address': 'ул. Ленина, 1',
        'metroStation': '4',
        'phone': '+79990000000',
        'rentTime': 3,
        'deliveryDate': (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d'),
        'comment': 'Позвоните за полчаса до доставки',
        'color': color
    }


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Заказ создаётся с цветом: {colors}')
    @pytest.mark.parametrize(
        'colors',
        [['BLACK'], ['GREY'], ['BLACK', 'GREY'], []],
        ids=['black', 'grey', 'black_and_grey', 'no_color']
    )
    def test_create_order_with_color_returns_track(self, colors):
        payload = make_order_payload(colors)
        with allure.step('Создаём заказ'):
            response = requests.post(ORDERS_ENDPOINT, json=payload)
        with allure.step('Проверяем код ответа и тело'):
            assert response.status_code == 201
            assert 'track' in response.json()
