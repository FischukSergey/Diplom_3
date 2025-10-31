"""Локаторы для модального окна оформленного заказа"""

from selenium.webdriver.common.by import By


class OrderModalLocators:
    """Локаторы элементов модального окна с номером заказа"""

    # Модальное окно заказа
    ORDER_MODAL = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal')]",
    )

    # Номер заказа
    ORDER_NUMBER = (
        By.XPATH,
        "//h2[contains(@class, 'Modal_order_number')]",
    )

    # Текст "идентификатор заказа"
    ORDER_IDENTIFIER_TEXT = (
        By.XPATH,
        "//p[text()='идентификатор заказа']",
    )

    # Изображение (галочка/анимация)
    ORDER_IMAGE = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal')]//img",
    )

    # Кнопка закрытия
    CLOSE_BUTTON = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal')]//button[contains(@class, "
        "'Modal_close')]",
    )
