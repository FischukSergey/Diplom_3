"""Фабрика для создания WebDriver экземпляров"""

import tempfile
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


class DriverFactory:
    """Фабрика для создания драйверов браузеров"""

    @staticmethod
    def create_chrome_driver():
        """Создание Chrome драйвера с настройками"""
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        # Создаём уникальную временную директорию для user-data-dir
        temp_dir = tempfile.mkdtemp(prefix="chrome_")
        options.add_argument(f"--user-data-dir={temp_dir}")

        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        return driver

    @staticmethod
    def create_firefox_driver():
        """Создание Firefox драйвера с настройками"""
        import shutil

        options = webdriver.FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")

        # Используем системный geckodriver (избегаем GitHub rate limit)
        geckodriver_path = shutil.which("geckodriver")
        if geckodriver_path:
            service = FirefoxService(executable_path=geckodriver_path)
            driver = webdriver.Firefox(service=service, options=options)
        else:
            # Fallback на webdriver-manager
            service = FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service, options=options)
        return driver

    @staticmethod
    def get_driver(browser_name):
        """
        Получение драйвера по имени браузера
        :param browser_name: название браузера (chrome, firefox)
        :return: WebDriver instance
        """
        drivers = {
            "chrome": DriverFactory.create_chrome_driver,
            "firefox": DriverFactory.create_firefox_driver,
        }

        driver_creator = drivers.get(browser_name.lower())
        if not driver_creator:
            raise ValueError(
                f"Браузер '{browser_name}' не поддерживается. "
                f"Доступные браузеры: {', '.join(drivers.keys())}"
            )

        return driver_creator()
