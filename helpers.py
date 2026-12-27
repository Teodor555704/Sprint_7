import random
import string

import requests

BASE_URL = 'https://qa-scooter.praktikum-services.ru'

CREATE_COURIER_ENDPOINT = f'{BASE_URL}/api/v1/courier'
LOGIN_COURIER_ENDPOINT = f'{BASE_URL}/api/v1/courier/login'
ORDERS_ENDPOINT = f'{BASE_URL}/api/v1/orders'


def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def make_courier_payload():
    """Генерирует данные нового уникального курьера."""
    return {
        'login': generate_random_string(10),
        'password': generate_random_string(10),
        'firstName': generate_random_string(10)
    }


def delete_courier(login, password):
    """Удаляет курьера по логину и паролю: логинится, берёт id и отправляет DELETE."""
    response = requests.post(LOGIN_COURIER_ENDPOINT, data={'login': login, 'password': password})
    user_id = response.json().get('id')
    if user_id:
        requests.delete(f'{BASE_URL}/api/v1/courier/{user_id}')
