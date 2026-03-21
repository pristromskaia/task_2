import requests
from allure import step


from utils.urls import Urls


@step("Создание пользователя")
def create_user(payload):
    return requests.post(Urls.CREATE_USER, json=payload)


@step("Авторизация пользователя")
def login_user(email, password):
    payload = {"email": email, "password": password}
    return requests.post(Urls.LOGIN_USER, json=payload)


@step("Удаление пользователя")
def delete_user(access_token):
    headers = {"Authorization": access_token}
    return requests.delete(Urls.DELETE_USER, headers=headers)


@step("Изменение данных пользователя")
def update_user(payload, access_token=None):
    headers = {}
    if access_token:
        headers = {"Authorization": access_token}
    return requests.patch(Urls.UPDATE_USER, json=payload, headers=headers)


@step("Получение списка заказов")
def get_order_list(access_token=None):
    if access_token:
        headers = {"Authorization": access_token}
        return requests.get(Urls.GET_ORDERS, headers=headers)

    return requests.get(Urls.GET_ORDERS)


@step("Получение списка ингредиентов")
def get_ingredients():
    return requests.get(Urls.GET_INGREDIENTS)


@step("Создание заказа")
def create_order(payload, access_token=None):
    if access_token:
        headers = {"Authorization": access_token}
        return requests.post(Urls.CREATE_ORDER, json=payload, headers=headers)

    return requests.post(Urls.CREATE_ORDER, json=payload)
