import allure
from utils import api_methods
from utils.response_messages import ResponseMessages as r
from utils.helpers import generate_fake_data


class TestLoginUser:

    @allure.title("Логин под существующим пользователем")
    def test_login_with_valid_credentials(self, created_user):
        user_data, _ = created_user

        response = api_methods.login_user(user_data["email"], user_data["password"])
        response_data = response.json()

        assert response.status_code == 200
        assert response_data.get("success") is True
        assert response_data.get("accessToken") is not None
        assert response_data.get("refreshToken") is not None

    @allure.title("Логин с неверным логином")
    def test_login_with_invalid_login(self, created_user):
        user_data, _ = created_user
        fake_data = generate_fake_data()
        response = api_methods.login_user(fake_data["email"], user_data["password"])
        response_data = response.json()

        assert response.status_code == 401
        assert response_data.get("success") is False
        assert response_data.get("message") == r.INVALID_CREDENTIALS

    @allure.title("Логин с неверным паролем")
    def test_login_with_invalid_password(self, created_user):
        user_data, _ = created_user
        fake_data = generate_fake_data()
        response = api_methods.login_user(user_data["email"], fake_data["password"])
        response_data = response.json()

        assert response.status_code == 401
        assert response_data.get("success") is False
        assert response_data.get("message") == r.INVALID_CREDENTIALS
