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

    # Секции конструктора (табы)
    BUN_TAB = (
        By.XPATH,
        "//span[text()='Булки']",
    )

    # Ингредиенты
    FIRST_BUN = (
        By.XPATH,
        "(//a[contains(@class, 'BurgerIngredient')])[1]",
    )

    # Первый соус (обычно это второй блок ингредиентов после булок)
    FIRST_SAUCE = (
        By.XPATH,
        "//span[text()='Соусы']/ancestor::section//"
        "a[contains(@class, 'BurgerIngredient')][1]",
    )

    # Первая начинка (обычно это третий блок ингредиентов)
    FIRST_MAIN = (
        By.XPATH,
        "//span[text()='Начинки']/ancestor::section//"
        "a[contains(@class, 'BurgerIngredient')][1]",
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

    # Кнопка "Личный Кабинет" в шапке
    ACCOUNT_BUTTON = (
        By.XPATH,
        "//a[@href='/account']//p[text()='Личный Кабинет']",
    )

    # Кнопка "Оформить заказ"
    ORDER_BUTTON = (
        By.XPATH,
        "//button[text()='Оформить заказ']",
    )

    # Модальное окно с номером заказа
    ORDER_MODAL = (
        By.XPATH,
        "//div[contains(@class, 'Modal_modal_opened')]",
    )

    # Номер заказа в модальном окне
    ORDER_NUMBER = (
        By.XPATH,
        "//h2[contains(@class, 'Modal_modal__title_shadow')]",
    )

    # Поле email на странице логина
    EMAIL_INPUT = (
        By.XPATH,
        "//input[@name='name' and @type='text']",
    )

    # Поле пароля на странице логина
    PASSWORD_INPUT = (
        By.XPATH,
        "//input[@name='Пароль' and @type='password']",
    )

    # Кнопка "Войти" на странице логина
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[text()='Войти']",
    )

    # Кнопка закрытия модального окна (крестик)
    CLOSE_MODAL_BUTTON = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal'] button[class*='close']",
    )
