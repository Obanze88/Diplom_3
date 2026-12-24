import allure

from selenium.common.exceptions import TimeoutException

from config import FEED_URL
from pages.base_page import BasePage
from locators.feed_locators import FeedLocators


class FeedPage(BasePage):

    @allure.step("Открыть ленту заказов")
    def open_feed(self):
        self.open(FEED_URL)

    @allure.step("Получить значение счётчика заказов")
    def get_counter(self, locator):
        element = self.wait_for_element(locator)

        value = self.wait.until(
            lambda driver: element.text.strip() or False
        )

        return int("".join(value.split()))

    @allure.step("Получить общее количество заказов")
    def get_total_orders(self):
        return self.get_counter(
            FeedLocators.TOTAL_COUNTER
        )

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders(self):
        return self.get_counter(
            FeedLocators.TODAY_COUNTER
        )

    @allure.step("Дождаться увеличения общего счётчика")
    def wait_for_total_increase(self, previous):
        return self.wait.until(
            lambda driver: self.get_total_orders() > previous
        )

    @allure.step("Дождаться увеличения счётчика за сегодня")
    def wait_for_today_increase(self, previous):
        return self.wait.until(
            lambda driver: self.get_today_orders() > previous
        )

    @allure.step("Начать наблюдение за заказами в работе")
    def start_tracking_in_progress(self):
        self.driver.execute_script(
            """
            const xpath = arguments[0];

            window.qaObservedOrders = new Set();

            function collectOrders() {
                const elements = document.evaluate(
                    xpath,
                    document,
                    null,
                    XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,
                    null
                );

                for (let i = 0; i < elements.snapshotLength; i++) {
                    const element = elements.snapshotItem(i);
                    const value = element.textContent
                        .trim().replace(/^#/, '').trim();

                    if (/^[0-9]+$/.test(value)) {
                        window.qaObservedOrders.add(Number(value));
                    }
                }
            }

            collectOrders();

            window.qaOrderObserver = new MutationObserver(
                collectOrders
            );

            window.qaOrderObserver.observe(document.body, {
                childList: true,
                subtree: true,
                characterData: true
            });
            """,
            FeedLocators.IN_PROGRESS_ORDERS[1]
        )

    @allure.step("Получить наблюдавшиеся номера заказов")
    def get_observed_orders(self):
        return self.driver.execute_script(
            "return Array.from(window.qaObservedOrders || []);"
        )

    @allure.step("Проверить появление номера заказа в работе")
    def wait_for_order_in_progress(self, order_number):
        try:
            return self.wait.until(
                lambda driver: int(order_number)
                in self.get_observed_orders()
            )

        except TimeoutException:
            raise AssertionError(
                f"Заказ {order_number} не появился в работе. "
                f"Наблюдавшиеся номера: {self.get_observed_orders()}"
            ) from None