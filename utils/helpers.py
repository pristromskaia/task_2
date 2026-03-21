import random
import pytest
import requests
import string

from uuid import uuid4
from faker import Faker
from allure import step

from utils import api_methods


fake = Faker()


@step("Генерация данных нового пользователя")
def generate_user_data():
    return {
        "email": f"user_{uuid4().hex}@example.com",
        "password": fake.password(),
        "name": fake.first_name(),
    }


@step("Генерация неправильных данных для логина")
def generate_fake_data():
    return {
        "email": f"user_{uuid4().hex}@example.com",
        "password": fake.password(),
    }


@step("Генерация новых данных для изменения пользователя")
def generate_updated_field(field_name):
    data = {
        "email": f"user_{uuid4().hex}@example.com",
        "password": fake.password(),
        "name": fake.first_name(),
    }
    return {field_name: data[field_name]}


@step("Получение списка ингридиентов для заказа")
def get_random_ingredients():
    response = api_methods.get_ingredients()
    ingredients_data = response.json()["data"]

    buns = [i for i in ingredients_data if i["type"] == "bun"]
    sauces = [i for i in ingredients_data if i["type"] == "sauce"]
    mains = [i for i in ingredients_data if i["type"] == "main"]

    return [
        random.choice(buns)["_id"],
        random.choice(mains)["_id"],
        random.choice(sauces)["_id"],
    ]


@step("Генерация невалидного хеша ингредиента")
def generate_invalid_ingredient_hash():
    hex_chars = string.hexdigits.lower()[:16]
    return "".join(random.choice(hex_chars) for _ in range(23))
