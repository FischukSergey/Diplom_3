"""Page Object для модального окна оформленного заказа"""

import allure
from pages.base_page import BasePage
from locators.order_modal_locators import OrderModalLocators


class OrderModal(BasePage):
    """Класс для работы с модальным окном оформленного заказа"""

    @allure.step("Проверить, что модальное окно заказа открыто")
    def is_order_modal_opened(self):
        """Проверить, что модальное окно заказа открыто"""
        return self.is_element_visible(OrderModalLocators.ORDER_MODAL, timeout=15)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        """
        Получить номер заказа из модального окна
        :return: номер заказа как строка
        """
        order_number_text = self.get_text(OrderModalLocators.ORDER_NUMBER, timeout=15)
        return order_number_text

    @allure.step("Проверить текст 'идентификатор заказа'")
    def is_order_identifier_text_visible(self):
        """Проверить наличие текста идентификатор заказа"""
        return self.is_element_visible(OrderModalLocators.ORDER_IDENTIFIER_TEXT)

    @allure.step("Кликнуть на кнопку закрытия модального окна заказа")
    def click_close_button(self):
        """Закрыть модальное окно заказа"""
        self.click_element(OrderModalLocators.CLOSE_BUTTON)

    @allure.step("Проверить, что модальное окно заказа закрыто")
    def is_order_modal_closed(self):
        """Проверить, что модальное окно заказа закрыто"""
        return self.wait_for_element_to_disappear(OrderModalLocators.ORDER_MODAL)

    @allure.step("Проверить наличие изображения в модальном окне")
    def is_order_image_visible(self):
        """Проверить наличие изображения (галочка/анимация)"""
        return self.is_element_visible(OrderModalLocators.ORDER_IMAGE)
