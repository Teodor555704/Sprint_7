import allure
import pytest
import requests

from helpers import CREATE_COURIER_ENDPOINT


@allure.title('Курьера можно создать: запрос возвращает 201 и ok: true')
def test_create_courier_success_returns_ok_true(new_courier_payload):
    payload = new_courier_payload
    with allure.step('Отправляем запрос на создание курьера'):
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
    with allure.step('Проверяем код ответа и тело'):
        assert response.status_code == 201
        assert response.json() == {'ok': True}


@allure.title('Нельзя создать двух одинаковых курьеров: возвращается 409')
def test_create_courier_with_existing_login_shows_error(registered_courier):
    payload = registered_courier
    with allure.step('Повторно отправляем запрос с тем же логином'):
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
    with allure.step('Проверяем код ответа'):
        assert response.status_code == 409


@allure.title('Нельзя создать курьера без обязательного поля: возвращается 400')
@pytest.mark.parametrize('missing_field', ['login', 'password'])
def test_create_courier_missing_required_field_shows_error(
        new_courier_payload, missing_field):
    payload = dict(new_courier_payload)
    del payload[missing_field]
    with allure.step(f'Отправляем запрос без поля {missing_field}'):
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
    with allure.step('Проверяем код ответа'):
        assert response.status_code == 400
