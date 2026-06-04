import pytest

from helpers import register_new_courier_and_return_login_password, delete_courier


@pytest.fixture
def new_courier():
    courier = register_new_courier_and_return_login_password()
    yield courier

    if courier:
        delete_courier(courier[0], courier[1])