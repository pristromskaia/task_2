import allure
import pytest

from utils import api_methods
from utils.helpers import generate_updated_field
from utils.response_messages import ResponseMessages as r


class TestChangeUserData:

    @pytest.mark.parametrize("field_name", ["email", "name"])
    @allure.title("Изменение имени или логина пользователя с авторизацией")
    def test_update_user_data_with_authorization(self, created_user, field_name):
        user_data, response = created_user
        access_token = response.json().get("accessToken")
        updated_data = generate_updated_field(field_name)

        change_response = api_methods.update_user(updated_data, access_token)
        change_response_data = change_response.json()

        assert change_response.status_code == 200
        assert change_response_data.get("success") is True
        assert change_response_data["user"][field_name] == updated_data[field_name]

    @allure.title("Изменение пароля пользователя с авторизацией")
    def test_update_user_password_with_authorization(self, created_user):
        user_data, response = created_user
        access_token = response.json().get("accessToken")
        updated_data = generate_updated_field("password")

        change_response = api_methods.update_user(updated_data, access_token)
        change_response_data = change_response.json()

        assert change_response.status_code == 200
        assert change_response_data.get("success") is True

    @pytest.mark.parametrize("field_name", ["email", "password", "name"])
    @allure.title("Изменение данных пользователя без авторизации")
    def test_update_user_data_without_authorization(self, field_name):
        updated_data = generate_updated_field(field_name)

        change_response = api_methods.update_user(updated_data, None)
        change_response_data = change_response.json()

        assert change_response.status_code == 401
        assert change_response_data.get("success") is False
        assert change_response_data.get("message") == r.AUTH_REQUIRED
