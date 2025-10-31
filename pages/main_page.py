"""Page Object для главной страницы (конструктор)"""

import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    """Класс для работы с главной страницей (конструктор)"""

    @allure.step("Открыть главную страницу")
    def open_main_page(self, url):
        """Открыть главную страницу"""
        self.open(url)
        self.wait_for_page_load()

    @allure.step("Кликнуть на кнопку 'Конструктор'")
    def click_constructor_button(self):
        """Кликнуть на кнопку Конструктор в навигации"""
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Кликнуть на кнопку 'Лента Заказов'")
    def click_feed_button(self):
        """Кликнуть на кнопку Лента Заказов в навигации"""
        self.click_element(MainPageLocators.FEED_BUTTON)

    @allure.step("Кликнуть на кнопку 'Личный Кабинет'")
    def click_personal_account_button(self):
        """Кликнуть на кнопку Личный Кабинет в навигации"""
        self.click_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step("Кликнуть на первый ингредиент (булка)")
    def click_first_ingredient(self):
        """Кликнуть на первый ингредиент для открытия модального окна"""
        self.click_element(MainPageLocators.FIRST_BUN)

    @allure.step("Кликнуть на соус")
    def click_sauce_ingredient(self):
        """Кликнуть на ингредиент-соус"""
        self.click_element(MainPageLocators.FIRST_SAUCE)

    @allure.step("Кликнуть на начинку")
    def click_filling_ingredient(self):
        """Кликнуть на ингредиент-начинку"""
        self.click_element(MainPageLocators.FIRST_FILLING)

    @allure.step("Перетащить ингредиент в конструктор")
    def drag_ingredient_to_constructor(self, drag_and_drop_script):
        """
        Перетащить первый ингредиент в конструктор
        :param drag_and_drop_script: JavaScript для drag and drop
        """
        import time

        self.drag_and_drop_js(
            MainPageLocators.FIRST_BUN,
            MainPageLocators.DROP_TARGET,
            drag_and_drop_script,
        )
        # Небольшое ожидание для обновления счётчика
        time.sleep(1)

    @allure.step("Получить значение счётчика первого ингредиента")
    def get_first_ingredient_counter(self):
        """
        Получить значение счётчика первого ингредиента
        :return: значение счётчика или 0 если счётчик не виден
        """
        if self.is_element_visible(
            MainPageLocators.FIRST_INGREDIENT_COUNTER, timeout=2
        ):
            counter_text = self.get_text(MainPageLocators.FIRST_INGREDIENT_COUNTER)
            return int(counter_text) if counter_text else 0
        return 0

    @allure.step("Проверить видимость счётчика ингредиента")
    def is_ingredient_counter_visible(self):
        """Проверить, виден ли счётчик ингредиента"""
        return self.is_element_visible(
            MainPageLocators.FIRST_INGREDIENT_COUNTER, timeout=5
        )

    @allure.step("Получить текст счётчика первого ингредиента")
    def get_first_ingredient_counter_text(self):
        """
        Получить текст счётчика первого ингредиента как строку
        :return: текст счётчика
        """
        return self.get_text(MainPageLocators.FIRST_INGREDIENT_COUNTER)

    @allure.step("Кликнуть на таб 'Булки'")
    def click_bun_tab(self):
        """Кликнуть на таб Булки"""
        self.click_element(MainPageLocators.BUN_TAB)

    @allure.step("Кликнуть на таб 'Соусы'")
    def click_sauce_tab(self):
        """Кликнуть на таб Соусы"""
        self.click_element(MainPageLocators.SAUCE_TAB)

    @allure.step("Кликнуть на таб 'Начинки'")
    def click_filling_tab(self):
        """Кликнуть на таб Начинки"""
        self.click_element(MainPageLocators.FILLING_TAB)

    @allure.step("Кликнуть на кнопку 'Оформить заказ'")
    def click_order_button(self):
        """Кликнуть на кнопку Оформить заказ"""
        self.click_element(MainPageLocators.ORDER_BUTTON)

    @allure.step("Проверить, что находимся на главной странице")
    def is_on_main_page(self):
        """Проверить, что находимся на главной странице"""
        # Проверяем наличие таба "Булки" - он всегда есть на главной
        return self.is_element_visible(MainPageLocators.BUN_TAB)

    @allure.step("Получить количество ингредиентов в конструкторе")
    def get_constructor_ingredients_count(self):
        """Получить количество ингредиентов в конструкторе"""
        elements = self.find_elements(MainPageLocators.CONSTRUCTOR_INGREDIENTS)
        return len(elements)
