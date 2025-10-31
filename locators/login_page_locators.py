"""Локаторы для страницы входа"""

from selenium.webdriver.common.by import By


class LoginPageLocators:
    """Локаторы элементов страницы входа"""

    # Заголовок страницы
    PAGE_TITLE = (
        By.XPATH,
        "//h2[text()='Вход']",
    )

    # Поля ввода
    EMAIL_INPUT = (
        By.XPATH,
        "//label[text()='Email']/following-sibling::input",
    )
    PASSWORD_INPUT = (
        By.XPATH,
        "//label[text()='Пароль']/following-sibling::input",
    )

    # Кнопка "Войти"
    LOGIN_BUTTON = (
        By.XPATH,
        "//button[text()='Войти']",
    )

    # Ссылка "Зарегистрироваться"
    REGISTER_LINK = (
        By.XPATH,
        "//a[@href='/register']",
    )

    # Ссылка "Восстановить пароль"
    RESTORE_PASSWORD_LINK = (
        By.XPATH,
        "//a[@href='/forgot-password']",
    )

    # Сообщение об ошибке
    ERROR_MESSAGE = (
        By.XPATH,
        "//p[contains(@class, 'input__error')]",
    )
