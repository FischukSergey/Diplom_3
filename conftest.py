"""Конфигурация pytest и фикстуры для тестов"""

import pytest
import allure
from helpers.driver_factory import DriverFactory


def pytest_addoption(parser):
    """Добавление опции командной строки для выбора браузера"""
    parser.addoption(
        "--browser-name",
        action="store",
        default="chrome",
        help="Выбор браузера: chrome или firefox",
    )


@pytest.fixture(scope="function")
def browser_name(request):
    """Фикстура для получения имени браузера из командной строки"""
    return request.config.getoption("--browser-name")


@pytest.fixture(scope="function")
def driver(request, browser_name):
    """Фикстура для создания и закрытия WebDriver"""
    # Добавляем информацию о браузере в Allure отчёт
    allure.dynamic.parameter("Browser", browser_name.upper())

    # Создаем драйвер через фабрику
    driver = DriverFactory.get_driver(browser_name)

    driver.implicitly_wait(10)
    driver.maximize_window()

    yield driver

    # Сделать скриншот при падении теста
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="screenshot_on_failure",
            attachment_type=allure.attachment_type.PNG,
        )

    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для сохранения результата выполнения теста"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
