import random
import string

import requests

BASE_URL = 'https://qa-scooter.praktikum-services.ru'
CREATE_COURIER_ENDPOINT = f'{BASE_URL}/api/v1/courier'
LOGIN_COURIER_ENDPOINT = f'{BASE_URL}/api/v1/courier/login'
ORDERS_ENDPOINT = f'{BASE_URL}/api/v1/orders'
ORDER_TRACK_ENDPOINT = f'{BASE_URL}/api/v1/orders/track'


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def make_courier_payload():
    return {
        'login': generate_random_string(),
        'password': generate_random_string(),
        'first_name': generate_random_string(),
    }


def register_new_courier(payload):
    return requests.post(CREATE_COURIER_ENDPOINT, data=payload)


def login_courier(login, password):
    return requests.post(LOGIN_COURIER_ENDPOINT, data={
        'login': login,
        'password': password,
    })


def delete_courier(login, password):
    login_response = login_courier(login, password)
    if login_response.status_code != 200:
        return None
    courier_id = login_response.json().get('id')
    if courier_id is None:
        return None
    return requests.delete(f'{CREATE_COURIER_ENDPOINT}/{courier_id}')


def make_order_payload(color=None):
    payload = {
        'firstName': 'Ниндзя',
        'lastName': 'Тартл',
        'address': 'Ул. Черепашья, 42',
        'metroStation': '4',
        'phone': '+7 800 355 35 35',
        'rentTime': 5,
        'deliveryDate': '2026-12-30',
        'comment': 'Позвоните за час до доставки',
    }
    if color:
        payload['color'] = color
    return payload
