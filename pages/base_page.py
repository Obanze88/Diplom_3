import allure

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    StaleElementReferenceException
)

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import TIMEOUT


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    @allure.step("Открыть страницу")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Дождаться появления элемента")
    def wait_for_element(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Нажать на элемент")
    def click(self, locator):

        def click_when_ready(driver):
            try:
                element = EC.element_to_be_clickable(
                    locator
                )(driver)

                if not element:
                    return False

                element.click()
                return True

            except (
                ElementClickInterceptedException,
                StaleElementReferenceException
            ):
                return False

        self.wait.until(
            click_when_ready,
            message=f"Не удалось нажать элемент: {locator}"
        )

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        return self.wait_for_element(locator).text

    @allure.step("Дождаться открытия нужной страницы")
    def wait_for_url(self, url):
        return self.wait.until(EC.url_to_be(url))