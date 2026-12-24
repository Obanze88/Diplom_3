from selenium.webdriver.common.by import By


class FeedLocators:

    TOTAL_COUNTER = (
        By.XPATH,
        "//p[contains(normalize-space(.), 'Выполнено за') "
        "and contains(normalize-space(.), 'время')]"
        "/following-sibling::p[1]"
    )

    TODAY_COUNTER = (
        By.XPATH,
        "//p[contains(normalize-space(.), 'Выполнено за сегодня')]"
        "/following-sibling::p[1]"
    )

    IN_PROGRESS_ORDERS = (
        By.XPATH,
        "//p[contains(normalize-space(.), 'В работе')]"
        "/following-sibling::*[1]//li"
    )