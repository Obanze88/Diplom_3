from selenium.webdriver.common.by import By


class MainLocators:

    CONSTRUCTOR_BUTTON = (
        By.XPATH, "//a[normalize-space(.)='Конструктор']"
    )

    ORDER_FEED_BUTTON = (
        By.CSS_SELECTOR, "a[href='/feed']"
    )

    CONSTRUCTOR_HEADER = (
        By.XPATH, "//h1[normalize-space(.)='Соберите бургер']"
    )

    ORDER_FEED_HEADER = (
        By.XPATH, "//h1[normalize-space(.)='Лента заказов']"
    )

    FIRST_INGREDIENT = (
        By.XPATH, "(//a[starts-with(@href, '/ingredient/')])[1]"
    )

    INGREDIENT_MODAL_HEADER = (
        By.XPATH, "//*[self::h1 or self::h2][normalize-space(.)='Детали ингредиента']"
    )

    CLOSE_MODAL_BUTTON = (
        By.CSS_SELECTOR, "button[class*='Modal_modal__close']"
    )

    FIRST_FILLING = (
        By.XPATH,
        "(//h2[normalize-space(.)='Начинки']/following-sibling::ul[1]//a)[1]"
    )

    BURGER_CONSTRUCTOR = (
        By.CSS_SELECTOR, "section[class*='BurgerConstructor_basket']"
    )

    INGREDIENT_COUNTER = (
        By.CSS_SELECTOR, "[class*='counter__num']"
    )