import allure
import pytest
import requests

from helpers import ORDERS_ENDPOINT, make_order_payload


@allure.title('Можно создать заказ с цветом {color}: возвращается 201 и track')
@pytest.mark.parametrize('color', [['BLACK'], ['GREY'], ['BLACK', 'GREY'], []])
def test_create_order_with_color_returns_track(color):
    payload = make_order_payload(color)
    with allure.step(f'Отправляем запрос на создание заказа с цветами {color}'):
        response = requests.post(ORDERS_ENDPOINT, json=payload)
    with allure.step('Проверяем код ответа и номер трека'):
        assert response.status_code == 201
        assert response.json().get('track') is not None


@allure.title('Можно создать заказ без поля color: возвращается 201 и track')
def test_create_order_without_color_returns_track():
    payload = make_order_payload()
    with allure.step('Отправляем запрос на создание заказа без поля color'):
        response = requests.post(ORDERS_ENDPOINT, json=payload)
    with allure.step('Проверяем код ответа и номер трека'):
        assert response.status_code == 201
        assert response.json().get('track') is not None
