import allure

from helpers.api_client import StellarBurgersApi
from helpers.data import UserData


class TestCreateUser:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, users_to_delete):
        user_data = UserData.get_unique_user()

        response = StellarBurgersApi.create_user(user_data)
        response_body = response.json()
        users_to_delete.append(response_body.get("accessToken"))

        assert response.status_code == 200
        assert response_body["success"] is True
        assert response_body["user"]["email"] == user_data["email"]
        assert response_body["user"]["name"] == user_data["name"]
        assert "accessToken" in response_body
        assert "refreshToken" in response_body

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_error(self, users_to_delete):
        user_data = UserData.get_unique_user()

        first_response = StellarBurgersApi.create_user(user_data)
        first_response_body = first_response.json()
        users_to_delete.append(first_response_body.get("accessToken"))

        response = StellarBurgersApi.create_user(user_data)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body["success"] is False
        assert response_body["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля email")
    def test_create_user_without_required_field_returns_error(self):
        user_data = UserData.get_user_without_email()

        response = StellarBurgersApi.create_user(user_data)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body["success"] is False
        assert response_body["message"] == "Email, password and name are required fields"