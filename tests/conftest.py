import pytest

from helpers.api_client import StellarBurgersApi


@pytest.fixture
def users_to_delete():
    access_tokens = []

    yield access_tokens

    for access_token in access_tokens:
        StellarBurgersApi.delete_user(access_token)