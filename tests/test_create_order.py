import allure

from helpers.api_client import StellarBurgersApi
from helpers.data import OrderData, UserData


class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization_success(self, users_to_delete):
        user_data = UserData.get_unique_user()
        create_user_response = StellarBurgersApi.create_user(user_data)
        create_user_body = create_user_response.json()
        access_token = create_user_body.get("accessToken")
        users_to_delete.append(access_token)

        order_data = OrderData.get_order_with_ingredients()

        response = StellarBurgersApi.create_order(order_data, access_token)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["success"] is True
        assert "order" in response_body
        assert "number" in response_body["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization_success(self):
        order_data = OrderData.get_order_with_ingredients()

        response = StellarBurgersApi.create_order(order_data)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["success"] is True
        assert "order" in response_body
        assert "number" in response_body["order"]

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients_success(self):
        order_data = OrderData.get_order_with_ingredients()

        response = StellarBurgersApi.create_order(order_data)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["success"] is True
        assert "name" in response_body
        assert "order" in response_body

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_returns_error(self):
        order_data = OrderData.get_empty_ingredients()

        response = StellarBurgersApi.create_order(order_data)
        response_body = response.json()

        assert response.status_code == 400
        assert response_body["success"] is False
        assert response_body["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash_returns_server_error(self):
        order_data = OrderData.get_invalid_ingredient()

        response = StellarBurgersApi.create_order(order_data)

        assert response.status_code == 500