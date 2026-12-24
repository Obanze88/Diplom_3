from selenium.webdriver.common.by import By


class LoginLocators:

    EMAIL_INPUT = (
        By.CSS_SELECTOR,
        "input[type='email'], input[name='name'], input[name='email']"
    )

    PASSWORD_INPUT = (
        By.CSS_SELECTOR, "input[type='password']"
    )

    LOGIN_BUTTON = (
        By.XPATH, "//button[normalize-space(.)='Войти']"
    )