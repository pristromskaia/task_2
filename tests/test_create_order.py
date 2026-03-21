import allure
from utils import api_methods
from utils.helpers import get_random_ingredients, generate_invalid_ingredient_hash
from utils.response_messages import ResponseMessages as r


class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization(self, created_user):
        user_data, response = created_user
        access_token = response.json().get("accessToken")
        ingredients = get_random_ingredients()

        payload = {"ingredients": ingredients}

        order_response = api_methods.create_order(payload, access_token)
        assert order_response.status_code == 200

        order_response_data = order_response.json()

        assert order_response_data.get("success") is True
        assert order_response_data.get("name") is not None
        assert order_response_data.get("order") is not None
        assert order_response_data["order"].get("number") is not None

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization(self):
        ingredients = get_random_ingredients()

        payload = {"ingredients": ingredients}

        order_response = api_methods.create_order(payload)
        assert order_response.status_code == 200

        order_response_data = order_response.json()

        assert order_response_data.get("success") is True
        assert order_response_data.get("name") is not None
        assert order_response_data.get("order") is not None
        assert order_response_data["order"].get("number") is not None

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self):
        payload = {"ingredients": []}

        order_response = api_methods.create_order(payload)

        assert order_response.status_code == 400

        order_response_data = order_response.json()

        assert order_response_data.get("success") is False
        assert order_response_data.get("message") == r.INGREDIENT_IDS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self):
        payload = {"ingredients": [generate_invalid_ingredient_hash()]}

        order_response = api_methods.create_order(payload)

        assert order_response.status_code == 500
        assert "Internal Server Error" in order_response.text
