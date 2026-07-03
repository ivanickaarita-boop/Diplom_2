import pytest

from helpers.api_client import StellarBurgersApi
from helpers.data import UserData


@pytest.fixture
def user_data():
    return UserData.get_unique_user()


@pytest.fixture
def created_user(user_data):
    response = StellarBurgersApi.create_user(user_data)
    access_token = response.json().get("accessToken")

    yield user_data, response

    if access_token:
        StellarBurgersApi.delete_user(access_token)


@pytest.fixture
def auth_user(created_user):
    user_data, response = created_user
    access_token = response.json().get("accessToken")

    return user_data, access_token


@pytest.fixture
def ingredient_ids():
    response = StellarBurgersApi.get_ingredients()
    ingredients = response.json()["data"]

    return [ingredients[0]["_id"], ingredients[1]["_id"]]