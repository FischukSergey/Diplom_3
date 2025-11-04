"""Page Object для главной страницы (конструктор)"""

import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from locators.ingredient_modal_locators import IngredientModalLocators


class MainPage(BasePage):
    """Класс для работы с главной страницей (конструктор)"""

    @allure.step("Открыть главную страницу")
    def open_main_page(self, url):
        """Открыть главную страницу"""
        self.open(url)
        self.wait_for_page_load()
        # Ждём закрытия модальных окон, если они есть (важно для Firefox)
        self.wait_for_element_to_disappear(
            IngredientModalLocators.MODAL_OVERLAY, timeout=10
        )

    @allure.step("Кликнуть на кнопку 'Конструктор'")
    def click_constructor_button(self):
        """Кликнуть на кнопку Конструктор в навигации"""
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Кликнуть на кнопку 'Лента Заказов'")
    def click_feed_button(self):
        """Кликнуть на кнопку Лента Заказов в навигации"""
        self.click_element(MainPageLocators.FEED_BUTTON)

    @allure.step("Кликнуть на первый ингредиент (булка)")
    def click_first_ingredient(self):
        """Кликнуть на первый ингредиент для открытия модального окна"""
        # Ждём, что модальное окно закрыто (важно для Firefox)
        self.wait_for_element_to_disappear(
            IngredientModalLocators.MODAL_OVERLAY, timeout=5
        )
        # Используем JavaScript клик для надежности
        ingredient = self.find_element(MainPageLocators.FIRST_BUN)
        self.driver.execute_script("arguments[0].click();", ingredient)

    @allure.step("Перетащить ингредиент в конструктор")
    def drag_ingredient_to_constructor(self):
        """Перетащить первый ингредиент в конструктор"""
        self.drag_and_drop_js(MainPageLocators.FIRST_BUN, MainPageLocators.DROP_TARGET)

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

    @allure.step("Ожидать появления счётчика с нужным значением")
    def wait_for_counter_value(self, expected_value, timeout=10):
        """
        Ожидать, что счётчик ингредиента примет нужное значение
        :param expected_value: ожидаемое значение счётчика (строка)
        :param timeout: максимальное время ожидания в секундах
        :return: True если счётчик достиг нужного значения
        """
        return self.wait_for_text_in_element(
            MainPageLocators.FIRST_INGREDIENT_COUNTER, expected_value, timeout
        )

    @allure.step("Проверить, что находимся на главной странице")
    def is_on_main_page(self):
        """Проверить, что находимся на главной странице"""
        # Проверяем наличие таба "Булки" - он всегда есть на главной
        return self.is_element_visible(MainPageLocators.BUN_TAB)

    @allure.step("Кликнуть на кнопку 'Личный Кабинет'")
    def click_account_button(self):
        """Кликнуть на кнопку Личный Кабинет в навигации"""
        # Используем JavaScript клик для надежности (может быть overlay)
        element = self.find_element(MainPageLocators.ACCOUNT_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввести email: {email}")
    def input_email(self, email):
        """Ввести email в поле на странице логина"""
        self.input_text(MainPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def input_password(self, password):
        """Ввести пароль в поле на странице логина"""
        self.input_text(MainPageLocators.PASSWORD_INPUT, password)

    @allure.step("Кликнуть на кнопку 'Войти'")
    def click_login_button(self):
        """Кликнуть на кнопку Войти на странице логина"""
        # Используем JavaScript клик для надежности
        login_button = self.find_element(MainPageLocators.LOGIN_BUTTON)
        self.driver.execute_script("arguments[0].click();", login_button)

    @allure.step("Войти в систему с email: {email}")
    def login(self, email, password):
        """
        Войти в систему через UI
        :param email: email пользователя
        :param password: пароль пользователя
        """
        # Открываем главную страницу (если еще не открыта)
        current_url = self.get_current_url()
        if "login" not in current_url:
            self.click_account_button()
            # Ждем перехода на страницу логина
            self.wait_for_url_contains("login", timeout=10)

        # Вводим данные и логинимся
        self.input_email(email)
        self.input_password(password)
        self.click_login_button()

        # Ждем возврата на главную страницу
        self.wait_for_page_load()

    @allure.step("Добавить ингредиент в конструктор")
    def add_ingredient_to_constructor(self, ingredient_locator):
        """
        Добавить ингредиент в конструктор (перетаскиванием)
        :param ingredient_locator: локатор ингредиента
        """
        self.drag_and_drop_js(ingredient_locator, MainPageLocators.DROP_TARGET)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        """Закрыть модальное окно используя JavaScript"""
        from locators.ingredient_modal_locators import IngredientModalLocators

        # Используем JavaScript для клика по кнопке закрытия
        close_button = self.find_element(MainPageLocators.CLOSE_MODAL_BUTTON)
        self.driver.execute_script("arguments[0].click();", close_button)
        # Ждем, пока модальное окно исчезнет
        self.wait_for_element_to_disappear(
            IngredientModalLocators.MODAL_OVERLAY, timeout=5
        )

    @allure.step("Создать заказ через UI")
    def create_order_ui(self):
        """
        Создать заказ через UI (нажать кнопку Оформить заказ)
        Предполагается, что ингредиенты уже добавлены в конструктор
        :return: номер заказа
        """
        from selenium.webdriver.support.ui import WebDriverWait

        # Нажимаем кнопку "Оформить заказ" через JavaScript для надежности
        order_button = self.find_element(MainPageLocators.ORDER_BUTTON)
        self.driver.execute_script("arguments[0].click();", order_button)

        # Ждем появления модального окна с номером заказа
        self.wait_for_element_to_appear(MainPageLocators.ORDER_NUMBER, timeout=30)

        # Ждем, пока номер заказа изменится с "9999" на реальный
        # (9999 - это временное значение во время создания заказа)
        def order_number_changed(driver):
            """Проверяет, что номер заказа изменился с 9999"""
            order_text = self.get_text(MainPageLocators.ORDER_NUMBER)
            # Номер заказа должен быть не "9999" и не пустым
            return order_text and order_text != "9999"

        WebDriverWait(self.driver, 30).until(order_number_changed)

        # Получаем реальный номер заказа из модального окна
        order_number_text = self.get_text(MainPageLocators.ORDER_NUMBER)

        # Закрываем модальное окно
        self.close_modal()

        return order_number_text

    @allure.step("Ожидать появления элемента")
    def wait_for_element_to_appear(self, locator, timeout=10):
        """
        Ждать появления элемента на странице
        :param locator: локатор элемента
        :param timeout: максимальное время ожидания
        """
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.support.ui import WebDriverWait

        WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Создать полноценный заказ с ингредиентами через UI")
    def create_full_order_ui(self):
        """
        Создать полноценный заказ через UI:
        1. Добавить булку в конструктор
        2. Добавить соус в конструктор
        3. Добавить начинку в конструктор
        4. Нажать кнопку "Оформить заказ"
        5. Получить номер заказа
        :return: номер заказа (строка)
        """
        # Добавляем ингредиенты в конструктор
        self.add_ingredient_to_constructor(MainPageLocators.FIRST_BUN)
        self.add_ingredient_to_constructor(MainPageLocators.FIRST_SAUCE)
        self.add_ingredient_to_constructor(MainPageLocators.FIRST_MAIN)

        # Создаем заказ и получаем номер
        order_number = self.create_order_ui()
        return order_number
