import requests

from helpers import urls


class StellarBurgersApi:
    @staticmethod
    def create_user(user_data):
        return requests.post(urls.REGISTER_USER, json=user_data)

    @staticmethod
    def login_user(user_data):
        return requests.post(urls.LOGIN_USER, json=user_data)

    @staticmethod
    def delete_user(access_token):
        return requests.delete(
            urls.DELETE_USER,
            headers={"Authorization": access_token},
        )

    @staticmethod
    def get_ingredients():
        return requests.get(urls.GET_INGREDIENTS)

    @staticmethod
    def get_ingredient_ids():
        response = StellarBurgersApi.get_ingredients()
        ingredients = response.json()["data"]

        return [ingredients[0]["_id"], ingredients[1]["_id"]]

    @staticmethod
    def create_order(order_data, access_token=None):
        headers = {}

        if access_token:
            headers["Authorization"] = access_token

        return requests.post(
            urls.CREATE_ORDER,
            json=order_data,
            headers=headers,
        )