import allure
import pytest
import requests

from helpers import CREATE_COURIER_ENDPOINT, LOGIN_COURIER_ENDPOINT, make_courier_payload, delete_courier


@pytest.fixture
def new_courier():
    """Создаёт нового курьера и отдаёт его данные в тест, удаляет после теста."""
    with allure.step('Создание курьера перед тестом'):
        payload = make_courier_payload()
        response = requests.post(CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 201
    yield payload
    with allure.step('Удаление курьера после теста'):
        delete_courier(payload['login'], payload['password'])
