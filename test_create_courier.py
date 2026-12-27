import allure
import pytest
import requests

from helpers import CREATE_COURIER_ENDPOINT, make_courier_payload, delete_courier


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать, запрос возвращает 201 и ok true')
    def test_create_courier_success_returns_ok_true(self):
        payload = make_courier_payload()
        with allure.step('Отправляем запрос на создание курьера'):
            response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        with allure.step('Проверяем код ответа и тело'):
            assert response.status_code == 201
            assert response.json() == {'ok': True}
        delete_courier(payload['login'], payload['password'])

    @allure.title('Нельзя создать двух одинаковых курьеров, возвращается 409')
    def test_create_courier_with_existing_login_shows_error(self):
        payload = make_courier_payload()
        requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        with allure.step('Повторно создаём курьера с тем же логином'):
            response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        with allure.step('Проверяем код ответа и тело'):
            assert response.status_code == 409
            assert response.json()['message'] == 'Этот логин уже используется. Попробуйте другой.'
        delete_courier(payload['login'], payload['password'])

    @allure.title('Запрос без поля {missing_field} возвращает ошибку 400')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_without_required_field_shows_error(self, missing_field):
        payload = make_courier_payload()
        payload.pop(missing_field)
        with allure.step('Отправляем запрос без обязательного поля'):
            response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        with allure.step('Проверяем код ответа и тело'):
            assert response.status_code == 400
            assert 'Недостаточно данных' in response.json()['message']
