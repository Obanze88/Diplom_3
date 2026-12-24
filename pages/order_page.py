import allure

from config import MAIN_URL
from pages.main_page import MainPage
from locators.main_locators import MainLocators
from locators.order_locators import OrderLocators


class OrderPage(MainPage):

    ORDER_NUMBER_PLACEHOLDER = "9999"

    @allure.step("Собрать бургер")
    def build_burger(self):
        self.open(MAIN_URL)

        self.add_ingredient(MainLocators.FIRST_INGREDIENT)

        self.wait_for_ingredient_count(
            MainLocators.FIRST_INGREDIENT, 2
        )

        self.add_ingredient(MainLocators.FIRST_FILLING)

        self.wait_for_ingredient_count(
            MainLocators.FIRST_FILLING, 1
        )

    @allure.step("Получить фактический номер заказа")
    def get_confirmed_order_number(self):

        def confirmed_number(driver):
            elements = driver.find_elements(
                *OrderLocators.ORDER_NUMBER
            )

            for element in elements:
                if not element.is_displayed():
                    continue

                number = element.text.strip()

                if (
                    number.isdigit()
                    and int(number) > 0
                    and number != self.ORDER_NUMBER_PLACEHOLDER
                ):
                    return number

            return False

        return self.wait.until(confirmed_number)

    @allure.step("Оформить заказ и получить его номер")
    def create_order(self):
        self.build_burger()

        self.click(OrderLocators.CREATE_ORDER_BUTTON)

        return self.get_confirmed_order_number()