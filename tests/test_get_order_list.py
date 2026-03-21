import allure
from utils import api_methods
from utils.response_messages import ResponseMessages as r


class TestGetOrderList:
    @allure.title("Получение списка заказов с авторизацией")
    def test_get_order_list_with_authorization(self, created_user):
        user_data, response = created_user
        access_token = response.json().get("accessToken")

        order_response = api_methods.get_order_list(access_token)
        assert order_response.status_code == 200

        order_response_data = order_response.json()
        assert order_response_data.get("success") is True
        assert isinstance(order_response_data.get("orders"), list)

    @allure.title("Получение списка заказов без авторизации")
    def test_get_order_list_without_authorization(self):
        order_response = api_methods.get_order_list()

        order_response_data = order_response.json()
        assert order_response.status_code == 401
        assert order_response_data.get("message") == r.AUTH_REQUIRED
