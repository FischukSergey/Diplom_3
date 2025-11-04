# Автотесты для Stellar Burgers

Автоматизированное тестирование веб-приложения [Stellar Burgers](https://stellarburgers.education-services.ru/) с использованием Selenium, pytest и Allure.

## Описание проекта

Проект содержит автоматизированные тесты для проверки основной функциональности приложения Stellar Burgers:
- Навигация по разделам (Конструктор, Лента заказов)
- Работа с ингредиентами (модальные окна, счётчики)
- Функциональность ленты заказов (счётчики, статусы заказов)

## Требования

### Автоматическая установка драйверов

Проект использует `webdriver-manager`, который автоматически скачивает и устанавливает нужные версии драйверов браузеров. Ручная установка не требуется! 🎉

### Запуск в нескольких браузерах

В отчёте будет видно, в каком браузере прошёл каждый тест благодаря параметру "Browser":

```bash
# Очистить старые результаты
rm -rf reports/allure-results

# Запустить для обоих браузеров последовательно
pytest --browser-name=chrome --alluredir=reports/allure-results
pytest --browser-name=firefox --alluredir=reports/allure-results

# Просмотр объединённого отчёта (результаты обоих браузеров)
allure serve reports/allure-results
```

**📁 Раздельные отчёты (если нужно):**

```bash
# Для Chrome
pytest --browser-name=chrome --alluredir=reports/chrome-results
allure serve reports/chrome-results

# Для Firefox
pytest --browser-name=firefox --alluredir=reports/firefox-results
allure serve reports/firefox-results
```

## Описание тестов

### Основная функциональность (test_main_functionality.py)

1. **test_navigate_to_constructor** - Проверка перехода на главную страницу при клике на "Конструктор"
2. **test_navigate_to_feed** - Проверка перехода на страницу ленты заказов
3. **test_ingredient_modal_opens** - Проверка открытия модального окна при клике на ингредиент
4. **test_ingredient_modal_closes** - Проверка закрытия модального окна по крестику
5. **test_ingredient_counter_increases** - Проверка увеличения счётчика при добавлении ингредиента

### Лента заказов (test_order_feed.py)

1. **test_total_counter_increases** - Проверка увеличения счётчика "Выполнено за всё время"
2. **test_today_counter_increases** - Проверка увеличения счётчика "Выполнено за сегодня"
3. **test_order_appears_in_progress** - Проверка появления заказа в разделе "В работе"

## Особенности реализации

### Паттерн Page Object

Все элементы страниц описаны в отдельных классах:
- Локаторы вынесены в отдельный пакет `locators/`
- Методы взаимодействия с элементами в пакете `pages/`
- Базовый класс `BasePage` содержит общие методы

### Фабрика драйверов

Используется паттерн "Фабрика" для создания драйверов браузеров в `conftest.py`

### Drag-and-Drop через JavaScript

Для корректной работы в Firefox используется JavaScript для выполнения drag-and-drop операций.

### API для тестовых данных

Тестовые пользователи создаются через API перед тестом и автоматически удаляются после выполнения

### Поддержка ведущих нулей в номерах заказов

Метод `is_order_in_feed()` автоматически обрабатывает номера заказов с ведущими нулями:
- Использует `zfill(7)` для форматирования до 7 цифр


### Allure отчёты

- Декораторы `@allure.feature`, `@allure.story`, `@allure.title`
- Шаги в методах Page Object (`@allure.step`)
- Автоматические скриншоты при падении тестов
- Подробное описание каждого теста


## Автор

Сергей Фищук - Дипломный проект Яндекс.Практикум

## API Документация

[Stellar Burgers API](https://code.s3.yandex.net/qa-automation-engineer/python-full/diploma/Api-Stellar_Burgers.pdf)

