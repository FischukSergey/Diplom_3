"""Локаторы для страницы ленты заказов"""

from selenium.webdriver.common.by import By


class FeedPageLocators:
    """Локаторы элементов страницы ленты заказов"""

    # Заголовок страницы
    FEED_TITLE = (
        By.XPATH,
        "//h1[text()='Лента заказов']",
    )

    # Счётчики
    TOTAL_ORDERS_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за все время:']/following-sibling::p",
    )
    TODAY_ORDERS_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за сегодня:']/following-sibling::p",
    )

    # Раздел "В работе"
    IN_PROGRESS_SECTION = (
        By.XPATH,
        "//p[text()='В работе:']",
    )
    IN_PROGRESS_ORDERS = (
        By.XPATH,
        "//p[text()='В работе:']/following-sibling::ul//li",
    )

    # Раздел "Готовы"
    DONE_SECTION = (
        By.XPATH,
        "//p[text()='Готовы:']",
    )
    DONE_ORDERS = (
        By.XPATH,
        "//p[text()='Готовы:']/following-sibling::ul//li",
    )

    # Список всех заказов
    ALL_ORDERS = (
        By.XPATH,
        "//ul[contains(@class, 'orderList')]//li",
    )

    # Первый заказ в ленте
    FIRST_ORDER = (
        By.XPATH,
        "(//ul[contains(@class, 'orderList')]//li)[1]",
    )

    # Номер заказа в списке заказов
    ORDER_NUMBER_TEMPLATE = "//p[text()='#{}']"

    # Ингредиенты в карточке заказа
    ORDER_INGREDIENTS = (
        By.XPATH,
        "//div[contains(@class, 'orderCard')]//img",
    )
