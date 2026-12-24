import allure

from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.main_locators import MainLocators


class MainPage(BasePage):

    @allure.step("Перейти в конструктор")
    def click_constructor(self):
        self.click(MainLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Перейти в ленту заказов")
    def click_order_feed(self):
        self.click(MainLocators.ORDER_FEED_BUTTON)

    @allure.step("Проверить отображение конструктора")
    def is_constructor_displayed(self):
        return self.wait_for_element(
            MainLocators.CONSTRUCTOR_HEADER
        ).is_displayed()

    @allure.step("Проверить отображение ленты заказов")
    def is_order_feed_displayed(self):
        return self.wait_for_element(
            MainLocators.ORDER_FEED_HEADER
        ).is_displayed()

    @allure.step("Нажать на ингредиент")
    def click_ingredient(self):
        self.click(MainLocators.FIRST_INGREDIENT)

    @allure.step("Проверить отображение деталей ингредиента")
    def is_ingredient_modal_displayed(self):
        return self.wait_for_element(
            MainLocators.INGREDIENT_MODAL_HEADER
        ).is_displayed()

    @allure.step("Закрыть окно деталей ингредиента")
    def close_ingredient_modal(self):
        self.click(MainLocators.CLOSE_MODAL_BUTTON)

    @allure.step("Проверить закрытие окна")
    def is_ingredient_modal_closed(self):
        return self.wait.until(
            EC.invisibility_of_element_located(
                MainLocators.INGREDIENT_MODAL_HEADER
            )
        )

    @allure.step("Перетащить ингредиент в конструктор")
    def add_ingredient(self, locator):
        ingredient = self.wait_for_element(locator)

        constructor = self.wait_for_element(
            MainLocators.BURGER_CONSTRUCTOR
        )

        self.driver.execute_script(
            """
            arguments[0].scrollIntoView({
                block: 'center'
            });
            """,
            ingredient
        )

        self.driver.execute_async_script(
            """
            const source = arguments[0];
            const target = arguments[1];
            const done = arguments[2];

            const draggable =
                source.closest('[draggable="true"]') ||
                source.querySelector('[draggable="true"]') ||
                source;

            const dataTransfer = new DataTransfer();

            dataTransfer.setData('text/plain', '');

            function sendEvent(element, type) {
                const rect = element.getBoundingClientRect();

                const event = new DragEvent(type, {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer,
                    clientX: rect.left + rect.width / 2,
                    clientY: rect.top + rect.height / 2
                });

                element.dispatchEvent(event);
            }

            sendEvent(draggable, 'dragstart');

            requestAnimationFrame(() => {
                sendEvent(target, 'dragenter');
                sendEvent(target, 'dragover');

                requestAnimationFrame(() => {
                    sendEvent(target, 'drop');
                    sendEvent(draggable, 'dragend');
                    done();
                });
            });
            """,
            ingredient,
            constructor
        )

    @allure.step("Получить значение счётчика ингредиента")
    def get_ingredient_count(self, locator):
        ingredient = self.wait_for_element(locator)

        counters = ingredient.find_elements(
            *MainLocators.INGREDIENT_COUNTER
        )

        if not counters:
            return 0

        return int(counters[0].text)

    @allure.step("Дождаться изменения счётчика ингредиента")
    def wait_for_ingredient_count(self, locator, expected):
        return self.wait.until(
            lambda driver: self.get_ingredient_count(locator) == expected
        )