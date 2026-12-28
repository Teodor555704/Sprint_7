import allure
import requests

from helpers import LOGIN_COURIER_ENDPOINT, make_courier_payload


@allure.title('Курьер может авторизоваться: возвращается 200 и id')
def test_login_courier_success_returns_id(registered_courier):
    with allure.step('Отправляем запрос на авторизацию'):
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=registered_courier)
    with allure.step('Проверяем код ответа и id'):
        assert response.status_code == 200
        assert response.json().get('id') is not None


@allure.title('Авторизация без логина: возвращается 400')
def test_login_courier_without_login_returns_400():
    payload = make_courier_payload()
    del payload['login']
    with allure.step('Отправляем запрос без поля login'):
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload)
    with allure.step('Проверяем код ответа'):
        assert response.status_code == 400


@allure.title('Авторизация без пароля: возвращается 504')
def test_login_courier_without_password_returns_504():
    payload = make_courier_payload()
    del payload['password']
    with allure.step('Отправляем запрос без поля password'):
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload)
    with allure.step('Проверяем код ответа'):
        assert response.status_code == 504


@allure.title('Авторизация с неверным паролем: возвращается 404')
def test_login_courier_with_wrong_password_shows_error(registered_courier):
    payload = dict(registered_courier)
    payload['password'] = 'wrong_' + payload['password']
    with allure.step('Отправляем запрос с неверным паролем'):
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload)
    with allure.step('Проверяем код ответа'):
        assert response.status_code == 404


@allure.title('Авторизация несуществующего пользователя: возвращается 404')
def test_login_nonexistent_user_shows_error():
    payload = make_courier_payload()
    with allure.step('Отправляем запрос с незарегистрированным логином'):
        response = requests.post(LOGIN_COURIER_ENDPOINT, data=payload)
    with allure.step('Проверяем код ответа'):
        assert response.status_code == 404
