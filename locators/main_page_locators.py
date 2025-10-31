"""Локаторы для главной страницы (конструктор)"""

from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы элементов главной страницы"""

    # Навигация в шапке
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//a[@href='/' and contains(@class, 'AppHeader')]" "//p[text()='Конструктор']",
    )
    FEED_BUTTON = (
        By.XPATH,
        "//a[@href='/feed']//p[text()='Лента Заказов']",
    )
    PERSONAL_ACCOUNT_BUTTON = (
        By.XPATH,
        "//a[@href='/account']//p[text()='Личный Кабинет']",
    )

    # Кнопка "Оформить заказ"
    ORDER_BUTTON = (
        By.XPATH,
        "//button[contains(text(), 'Оформить заказ')]",
    )

    # Секции конструктора (табы)
    BUN_TAB = (
        By.XPATH,
        "//span[text()='Булки']",
    )
    SAUCE_TAB = (
        By.XPATH,
        "//span[text()='Соусы']",
    )
    FILLING_TAB = (
        By.XPATH,
        "//span[text()='Начинки']",
    )

    # Ингредиенты (первый в списке каждого типа)
    FIRST_BUN = (
        By.XPATH,
        "(//a[contains(@class, 'BurgerIngredient')])[1]",
    )
    FIRST_SAUCE = (
        By.XPATH,
        "//span[text()='Соусы']/ancestor::div[contains(@class, 'tab')]"
        "/following-sibling::div//a[contains(@class, 'BurgerIngredient')][1]",
    )
    FIRST_FILLING = (
        By.XPATH,
        "//span[text()='Начинки']/ancestor::div[contains(@class, 'tab')]"
        "/following-sibling::div//a[contains(@class, 'BurgerIngredient')][1]",
    )

    # Счётчики ингредиентов
    INGREDIENT_COUNTER = (
        By.XPATH,
        ".//p[@class='counter_counter__num__3nue1']",
    )

    # Конкретный счётчик первого ингредиента
    FIRST_INGREDIENT_COUNTER = (
        By.XPATH,
        "(//a[contains(@class, 'BurgerIngredient')])[1]"
        "//p[@class='counter_counter__num__3nue1']",
    )

    # Область конструктора (для перетаскивания)
    DROP_TARGET = (
        By.XPATH,
        "//section[contains(@class, 'BurgerConstructor')]",
    )

    # Элементы в конструкторе
    CONSTRUCTOR_INGREDIENTS = (
        By.XPATH,
        "//ul[contains(@class, 'BurgerConstructor')]//li",
    )
