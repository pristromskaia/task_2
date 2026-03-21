import pytest

from utils import helpers
from utils import api_methods


"""
@pytest.fixture
def created_user():
    user_data = helpers.generate_user_data()
    response = api_methods.create_user(user_data)
    response_data = response.json()
    access_token = response_data.get("accessToken")
    yield user_data, response, response_data
    if access_token:
        api_methods.delete_user(access_token)
"""

import pytest
from utils import helpers, api_methods


@pytest.fixture
def created_user():
    payload = helpers.generate_user_data()
    response = api_methods.create_user(payload)
    access_token = response.json().get("accessToken")
    assert response.status_code == 200, (
        f"Не удалось создать пользователя. "
        f"Status code: {response.status_code}, "
        f"Response: {response.text}"
    )
    yield payload, response

    if access_token:
        api_methods.delete_user(access_token)
