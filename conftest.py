import pytest

from helpers import (
    delete_courier,
    make_courier_payload,
    register_new_courier,
)


@pytest.fixture
def new_courier_payload():
    payload = make_courier_payload()
    yield payload
    # Постусловие: выполняется всегда, даже если тест упал
    delete_courier(payload['login'], payload['password'])


@pytest.fixture
def registered_courier(new_courier_payload):
    # Предусловие: курьер уже зарегистрирован к моменту теста
    register_new_courier(new_courier_payload)
    yield new_courier_payload
