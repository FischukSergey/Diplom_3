"""Page Object для страницы ленты заказов"""

import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators


class FeedPage(BasePage):
    """Класс для работы со страницей ленты заказов"""

    @allure.step("Открыть страницу ленты заказов")
    def open_feed_page(self, url):
        """Открыть страницу ленты заказов"""
        self.open(url)
        self.wait_for_page_load()

    @allure.step("Проверить, что находимся на странице ленты заказов")
    def is_on_feed_page(self):
        """Проверить, что находимся на странице ленты заказов"""
        return self.is_element_visible(FeedPageLocators.FEED_TITLE)

    @allure.step("Получить значение счётчика 'Выполнено за всё время'")
    def get_total_orders_counter(self):
        """
        Получить значение счётчика выполненных заказов за всё время
        :return: число заказов
        """
        counter_text = self.get_text(FeedPageLocators.TOTAL_ORDERS_COUNTER)
        # Убираем пробелы и преобразуем в число
        return int(counter_text.replace(" ", ""))

    @allure.step("Получить значение счётчика 'Выполнено за сегодня'")
    def get_today_orders_counter(self):
        """
        Получить значение счётчика выполненных заказов за сегодня
        :return: число заказов
        """
        counter_text = self.get_text(FeedPageLocators.TODAY_ORDERS_COUNTER)
        # Убираем пробелы и преобразуем в число
        return int(counter_text.replace(" ", ""))

    @allure.step("Получить список номеров заказов 'В работе'")
    def get_in_progress_orders(self):
        """
        Получить список номеров заказов в работе
        :return: список строк с номерами заказов
        """
        if not self.is_element_visible(FeedPageLocators.IN_PROGRESS_ORDERS, timeout=3):
            return []
        elements = self.find_elements(FeedPageLocators.IN_PROGRESS_ORDERS)
        return [elem.text for elem in elements]

    @allure.step("Проверить наличие заказа {order_number} в разделе 'В работе'")
    def is_order_in_progress(self, order_number):
        """
        Проверить, находится ли заказ в разделе 'В работе'
        :param order_number: номер заказа для проверки
        :return: True если заказ найден, False иначе
        """
        order_locator = (
            By.XPATH,
            FeedPageLocators.ORDER_NUMBER_TEMPLATE.format(order_number),
        )
        return self.is_element_visible(order_locator, timeout=5)

    @allure.step("Получить список номеров готовых заказов")
    def get_done_orders(self):
        """
        Получить список номеров готовых заказов
        :return: список строк с номерами заказов
        """
        if not self.is_element_visible(FeedPageLocators.DONE_ORDERS, timeout=3):
            return []
        elements = self.find_elements(FeedPageLocators.DONE_ORDERS)
        return [elem.text for elem in elements]

    @allure.step("Кликнуть на первый заказ в ленте")
    def click_first_order(self):
        """Кликнуть на первый заказ в ленте"""
        self.click_element(FeedPageLocators.FIRST_ORDER)

    @allure.step("Получить общее количество заказов в ленте")
    def get_all_orders_count(self):
        """Получить количество всех заказов в ленте"""
        elements = self.find_elements(FeedPageLocators.ALL_ORDERS)
        return len(elements)

    @allure.step("Обновить страницу ленты заказов")
    def refresh_feed_page(self):
        """Обновить страницу"""
        self.driver.refresh()
        self.wait_for_page_load()
