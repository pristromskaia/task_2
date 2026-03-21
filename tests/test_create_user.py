import pytest
import requests
import allure
from utils.urls import Urls
from utils import helpers
from utils import api_methods
from utils.response_messages import ResponseMessages as r


class TestCreateUser:

    @allure.title("Создание нового пользователя")
    def test_create_user_with_valid_data(self, created_user):
        payload, response = created_user
        response_data = response.json()

        assert response.status_code == 200
        assert response_data.get("success") is True
        assert response_data.get("accessToken") is not None

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_already_registered_user(self, created_user):
        user_data, _ = created_user

        response = api_methods.create_user(user_data)
        response_data = response.json()

        assert response.status_code == 403
        assert response_data.get("success") is False
        assert response_data.get("message") == r.USER_ALREADY_EXISTS

    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    @allure.title("Создание пользователя без обязательного поля")
    def test_create_user_without_required_field(self, missing_field):
        user_data = helpers.generate_user_data()
        user_data.pop(missing_field)

        response = api_methods.create_user(user_data)
        response_data = response.json()

        assert response.status_code == 403
        assert response_data.get("success") is False
        assert response_data.get("message") == r.REQUIRED_FIELDS
