"""Page Object для страницы входа"""

import allure
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):
    """Класс для работы со страницей входа"""

    @allure.step("Открыть страницу входа")
    def open_login_page(self, url):
        """Открыть страницу входа"""
        self.open(url)
        self.wait_for_page_load()

    @allure.step("Проверить, что находимся на странице входа")
    def is_on_login_page(self):
        """Проверить, что находимся на странице входа"""
        return self.is_element_visible(LoginPageLocators.PAGE_TITLE)

    @allure.step("Ввести email: {email}")
    def enter_email(self, email):
        """Ввести email"""
        self.input_text(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step("Ввести пароль")
    def enter_password(self, password):
        """Ввести пароль"""
        self.input_text(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Кликнуть на кнопку 'Войти'")
    def click_login_button(self):
        """Кликнуть на кнопку Войти"""
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step("Выполнить вход с email: {email}")
    def login(self, email, password):
        """
        Выполнить вход в систему
        :param email: email пользователя
        :param password: пароль пользователя
        """
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    @allure.step("Кликнуть на ссылку 'Зарегистрироваться'")
    def click_register_link(self):
        """Кликнуть на ссылку регистрации"""
        self.click_element(LoginPageLocators.REGISTER_LINK)

    @allure.step("Кликнуть на ссылку 'Восстановить пароль'")
    def click_restore_password_link(self):
        """Кликнуть на ссылку восстановления пароля"""
        self.click_element(LoginPageLocators.RESTORE_PASSWORD_LINK)

    @allure.step("Проверить наличие сообщения об ошибке")
    def is_error_message_visible(self):
        """Проверить, отображается ли сообщение об ошибке"""
        return self.is_element_visible(LoginPageLocators.ERROR_MESSAGE)

    @allure.step("Получить текст сообщения об ошибке")
    def get_error_message(self):
        """Получить текст сообщения об ошибке"""
        return self.get_text(LoginPageLocators.ERROR_MESSAGE)
