import uuid

import pytest
import requests

from selenium import webdriver

from config import REGISTER_API_URL, USER_API_URL, TIMEOUT


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        browser = webdriver.Chrome()
    else:
        browser = webdriver.Firefox()

    try:
        browser.set_window_size(1440, 900)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def registered_user():
    user_data = {
        "email": f"qa_{uuid.uuid4().hex}@example.com",
        "password": uuid.uuid4().hex,
        "name": "Test User"
    }

    response = requests.post(
        REGISTER_API_URL,
        json=user_data,
        timeout=TIMEOUT
    )

    assert response.status_code == 200

    token = response.json()["accessToken"]

    yield user_data

    response = requests.delete(
        USER_API_URL,
        headers={"Authorization": token},
        timeout=TIMEOUT
    )

    assert response.ok, "Не удалось удалить тестового пользователя"