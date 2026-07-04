from uuid import uuid4

from helpers.api_client import StellarBurgersApi


class UserData:
    PASSWORD = "Password123"
    NAME = "Margarita"

    @staticmethod
    def get_unique_user():
        return {
            "email": f"margarita_{uuid4()}@yandex.ru",
            "password": UserData.PASSWORD,
            "name": UserData.NAME,
        }

    @staticmethod
    def get_user_without_email():
        return {
            "password": UserData.PASSWORD,
            "name": UserData.NAME,
        }

    @staticmethod
    def get_invalid_login_data():
        return {
            "email": f"wrong_{uuid4()}@yandex.ru",
            "password": "wrong_password",
        }


class OrderData:
    INVALID_INGREDIENT_HASH = "invalid_ingredient_hash"

    @staticmethod
    def get_order_with_ingredients():
        return {
            "ingredients": StellarBurgersApi.get_ingredient_ids()
        }

    @staticmethod
    def get_empty_ingredients():
        return {
            "ingredients": []
        }

    @staticmethod
    def get_invalid_ingredient():
        return {
            "ingredients": [OrderData.INVALID_INGREDIENT_HASH]
        }