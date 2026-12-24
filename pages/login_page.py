import allure

from config import LOGIN_URL, MAIN_URL
from pages.base_page import BasePage
from locators.login_locators import LoginLocators


class LoginPage(BasePage):

    def login(self, email, password):

        with allure.step("Открыть страницу авторизации"):
            self.open(LOGIN_URL)

        with allure.step("Ввести email"):
            self.wait_for_element(
                LoginLocators.EMAIL_INPUT
            ).send_keys(email)

        with allure.step("Ввести пароль"):
            self.wait_for_element(
                LoginLocators.PASSWORD_INPUT
            ).send_keys(password)

        with allure.step("Нажать кнопку Войти"):
            self.click(LoginLocators.LOGIN_BUTTON)

        with allure.step("Дождаться перехода в конструктор"):
            self.wait_for_url(MAIN_URL)