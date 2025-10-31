"""Локаторы для модального окна ингредиента"""

from selenium.webdriver.common.by import By


class IngredientModalLocators:
    """Локаторы элементов модального окна с деталями ингредиента"""

    # Модальное окно
    MODAL = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal')]",
    )

    # Заголовок "Детали ингредиента"
    MODAL_TITLE = (
        By.XPATH,
        "//h2[text()='Детали ингредиента']",
    )

    # Название ингредиента в модальном окне
    INGREDIENT_NAME = (
        By.XPATH,
        "//h2[text()='Детали ингредиента']/following-sibling::p",
    )

    # Изображение ингредиента
    INGREDIENT_IMAGE = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal')]//img",
    )

    # Характеристики ингредиента
    CALORIES = (
        By.XPATH,
        "//p[text()='Калории,ккал']/following-sibling::p",
    )
    PROTEIN = (
        By.XPATH,
        "//p[text()='Белки, г']/following-sibling::p",
    )
    FAT = (
        By.XPATH,
        "//p[text()='Жиры, г']/following-sibling::p",
    )
    CARBOHYDRATES = (
        By.XPATH,
        "//p[text()='Углеводы, г']/following-sibling::p",
    )

    # Кнопка закрытия (крестик)
    CLOSE_BUTTON = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal')]//button[contains(@class, "
        "'Modal_close')]",
    )

    # Overlay (подложка модального окна)
    MODAL_OVERLAY = (
        By.XPATH,
        "//div[contains(@class, 'Modal_overlay')]",
    )
