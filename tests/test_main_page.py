import allure

from config import MAIN_URL, FEED_URL
from pages.main_page import MainPage
from locators.main_locators import MainLocators


@allure.epic("Stellar Burgers UI")
@allure.feature("Основная функциональность")
class TestMainPage:

    @allure.title("Переход по клику на Конструктор")
    def test_constructor_navigation(self, driver):
        page = MainPage(driver)
        page.open(FEED_URL)

        page.click_constructor()

        assert page.wait_for_url(MAIN_URL)
        assert page.is_constructor_displayed()

    @allure.title("Переход по клику на Ленту заказов")
    def test_order_feed_navigation(self, driver):
        page = MainPage(driver)
        page.open(MAIN_URL)

        page.click_order_feed()

        assert page.wait_for_url(FEED_URL)
        assert page.is_order_feed_displayed()

    @allure.title("Открытие окна деталей ингредиента")
    def test_ingredient_modal_opens(self, driver):
        page = MainPage(driver)
        page.open(MAIN_URL)

        page.click_ingredient()

        assert page.is_ingredient_modal_displayed()

    @allure.title("Закрытие окна деталей ингредиента по крестику")
    def test_ingredient_modal_closes(self, driver):
        page = MainPage(driver)
        page.open(MAIN_URL)

        page.click_ingredient()
        assert page.is_ingredient_modal_displayed()

        page.close_ingredient_modal()

        assert page.is_ingredient_modal_closed()

    @allure.title("Увеличение счётчика при добавлении ингредиента")
    def test_ingredient_counter_increases(self, driver):
        page = MainPage(driver)
        page.open(MAIN_URL)

        ingredient = MainLocators.FIRST_FILLING

        count_before = page.get_ingredient_count(ingredient)

        page.add_ingredient(ingredient)

        assert page.wait_for_ingredient_count(
            ingredient, count_before + 1
        )

        count_after = page.get_ingredient_count(ingredient)

        assert count_after == count_before + 1