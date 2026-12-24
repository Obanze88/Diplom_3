from selenium.webdriver.common.by import By


class OrderLocators:

    CREATE_ORDER_BUTTON = (
        By.XPATH, "//button[normalize-space(.)='Оформить заказ']"
    )

    ORDER_NUMBER = (
        By.XPATH,
        "//h2[normalize-space(.) != '' and "
        "not(translate(normalize-space(.), '0123456789', ''))]"
    )