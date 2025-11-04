"""Тесты ленты заказов Stellar Burgers"""

import allure
from pages.feed_page import FeedPage
from pages.main_page import MainPage
from urls import PAGES


@allure.feature("Лента заказов")
@allure.story("Счётчики и отображение заказов")
class TestOrderFeed:
    """Тесты функциональности ленты заказов"""

    @allure.title("Счётчик 'Выполнено за всё время' увеличивается")
    @allure.description("Проверка увеличения счётчика общего количества заказов")
    def test_total_counter_increases(self, driver, user_with_order):
        """
        Тест проверяет увеличение счётчика 'Выполнено за всё время'
        1. Открываем страницу ленты заказов
        2. Получаем текущее значение счётчика
        3. Входим в систему и создаём новый заказ через UI
        4. Переходим на страницу ленты заказов
        5. Проверяем, что счётчик увеличился
        """
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        user_data = user_with_order["user_data"]

        # Открываем страницу ленты заказов
        feed_page.open_feed_page(PAGES["feed"])

        # Получаем начальное значение счётчика
        initial_total = feed_page.get_total_orders_counter()

        # Открываем главную страницу
        main_page.open_main_page(PAGES["main"])

        # Логинимся и создаём заказ через UI
        main_page.login(user_data["email"], user_data["password"])
        main_page.create_full_order_ui()

        # Переходим на страницу ленты заказов
        main_page.click_feed_button()
        feed_page.wait_for_url_contains("feed")

        # Получаем новое значение счётчика (обновляется автоматически)
        new_total = feed_page.get_total_orders_counter()

        # Проверяем, что счётчик увеличился
        assert new_total > initial_total, (
            f"Счётчик 'Выполнено за всё время' не увеличился. "
            f"Было: {initial_total}, стало: {new_total}"
        )

    @allure.title("Счётчик 'Выполнено за сегодня' увеличивается")
    @allure.description("Проверка увеличения счётчика заказов за текущий день")
    def test_today_counter_increases(self, driver, user_with_order):
        """
        Тест проверяет увеличение счётчика 'Выполнено за сегодня'
        1. Открываем страницу ленты заказов
        2. Получаем текущее значение счётчика
        3. Входим в систему и создаём новый заказ через UI
        4. Переходим на страницу ленты заказов
        5. Проверяем, что счётчик увеличился
        """
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        user_data = user_with_order["user_data"]

        # Открываем страницу ленты заказов
        feed_page.open_feed_page(PAGES["feed"])

        # Получаем начальное значение счётчика
        initial_today = feed_page.get_today_orders_counter()

        # Открываем главную страницу
        main_page.open_main_page(PAGES["main"])

        # Логинимся и создаём заказ через UI
        main_page.login(user_data["email"], user_data["password"])
        main_page.create_full_order_ui()

        # Переходим на страницу ленты заказов
        main_page.click_feed_button()
        feed_page.wait_for_url_contains("feed")

        # Получаем новое значение счётчика (обновляется автоматически)
        new_today = feed_page.get_today_orders_counter()

        # Проверяем, что счётчик увеличился
        assert new_today > initial_today, (
            f"Счётчик 'Выполнено за сегодня' не увеличился. "
            f"Было: {initial_today}, стало: {new_today}"
        )

    @allure.title("Заказ появляется в ленте заказов")
    @allure.description("Проверка создания заказа через UI и отображения в ленте")
    def test_order_appears_in_progress(self, driver, user_with_order):
        """
        Тест проверяет появление заказа в ленте заказов
        1. Входим в систему через UI
        2. Создаём заказ через UI и получаем его номер
        3. Переходим на страницу ленты заказов
        4. Ожидаем появления заказа в ленте по номеру
        """
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        user_data = user_with_order["user_data"]

        # Открываем главную страницу
        main_page.open_main_page(PAGES["main"])

        # Логинимся и создаём заказ через UI
        main_page.login(user_data["email"], user_data["password"])
        order_number_text = main_page.create_full_order_ui()

        # Проверяем, что номер заказа получен
        assert order_number_text, "Номер заказа не получен из UI"

        # Переходим на страницу ленты заказов
        main_page.click_feed_button()
        feed_page.wait_for_url_contains("feed")

        # Ожидаем появления заказа в ленте по его номеру
        # Метод wait_for_order_in_feed принимает строку и сам извлечет цифры
        feed_page.wait_for_order_in_feed(order_number_text, timeout=15)
