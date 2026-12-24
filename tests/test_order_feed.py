import allure
import pytest

from pages.login_page import LoginPage
from pages.order_page import OrderPage
from pages.feed_page import FeedPage


@pytest.fixture
def authorized_driver(driver, registered_user):
    page = LoginPage(driver)

    page.login(
        registered_user["email"],
        registered_user["password"]
    )

    return driver


@allure.epic("Stellar Burgers UI")
@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Увеличение счётчика Выполнено за всё время")
    def test_total_orders_counter_increases(
        self, authorized_driver
    ):
        feed = FeedPage(authorized_driver)
        order = OrderPage(authorized_driver)

        feed.open_feed()
        total_before = feed.get_total_orders()

        order_number = order.create_order()
        assert int(order_number) > 0

        feed.open_feed()

        assert feed.wait_for_total_increase(total_before)

    @allure.title("Увеличение счётчика Выполнено за сегодня")
    def test_today_orders_counter_increases(
        self, authorized_driver
    ):
        feed = FeedPage(authorized_driver)
        order = OrderPage(authorized_driver)

        feed.open_feed()
        today_before = feed.get_today_orders()

        order_number = order.create_order()
        assert int(order_number) > 0

        feed.open_feed()

        assert feed.wait_for_today_increase(today_before)

    @allure.title("Появление номера заказа в разделе В работе")
    def test_order_number_appears_in_progress(
        self, authorized_driver
    ):
        driver = authorized_driver
        order_tab = driver.current_window_handle

        driver.switch_to.new_window("tab")
        feed_tab = driver.current_window_handle

        feed = FeedPage(driver)
        feed.open_feed()
        feed.get_total_orders()
        feed.start_tracking_in_progress()

        driver.switch_to.window(order_tab)

        order = OrderPage(driver)
        order_number = order.create_order()

        driver.switch_to.window(feed_tab)

        assert feed.wait_for_order_in_progress(order_number)