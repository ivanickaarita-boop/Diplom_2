import allure

from helpers.api_client import StellarBurgersApi
from helpers.data import UserData


class TestLoginUser:
    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user_success(self, users_to_delete):
        user_data = UserData.get_unique_user()

        create_response = StellarBurgersApi.create_user(user_data)
        create_response_body = create_response.json()
        users_to_delete.append(create_response_body.get("accessToken"))

        response = StellarBurgersApi.login_user(user_data)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["success"] is True
        assert response_body["user"]["email"] == user_data["email"]
        assert response_body["user"]["name"] == user_data["name"]
        assert "accessToken" in response_body
        assert "refreshToken" in response_body

    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_invalid_email_and_password_returns_error(self):
        invalid_user_data = UserData.get_invalid_login_data()

        response = StellarBurgersApi.login_user(invalid_user_data)
        response_body = response.json()

        assert response.status_code == 401
        assert response_body["success"] is False
        assert response_body["message"] == "email or password are incorrect"