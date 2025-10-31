# Автотесты для Stellar Burgers

Автоматизированное тестирование веб-приложения [Stellar Burgers](https://stellarburgers.education-services.ru/) с использованием Selenium, pytest и Allure.

## Описание проекта

Проект содержит автоматизированные тесты для проверки основной функциональности приложения Stellar Burgers:
- Навигация по разделам (Конструктор, Лента заказов)
- Работа с ингредиентами (модальные окна, счётчики)
- Функциональность ленты заказов (счётчики, статусы заказов)

### Базовый запуск

По умолчанию тесты запускаются в Chrome:

```bash
pytest
```

### Запуск в конкретном браузере

**Chrome:**
```bash
pytest --browser-name=chrome
```

**Firefox:**
```bash
pytest --browser-name=firefox
```

### Запуск конкретного файла с тестами

```bash
pytest tests/test_main_functionality.py
pytest tests/test_order_feed.py
```

### Запуск конкретного теста

```bash
pytest tests/test_main_functionality.py::TestMainFunctionality::test_navigate_to_constructor
```

### Запуск с Allure отчётом

```bash
# Создать директорию для отчётов
mkdir -p reports/allure-results

# Запустить тесты с генерацией данных для Allure
pytest --browser-name=chrome --alluredir=reports/allure-results

# Открыть отчёт в браузере
allure serve reports/allure-results
```

### Запуск в нескольких браузерах

```bash
# Последовательно
pytest --browser-name=chrome --alluredir=reports/allure-results
pytest --browser-name=firefox --alluredir=reports/allure-results

# Просмотр общего отчёта
allure serve reports/allure-results
```

### Дополнительные опции

**Подробный вывод:**
```bash
pytest -v
```

**Показать print-вывод:**
```bash
pytest -s
```

**Остановка на первой ошибке:**
```bash
pytest -x
```

**Запуск последних упавших тестов:**
```bash
pytest --lf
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

Используется паттерн "Фабрика" для создания драйверов браузеров в `conftest.py`, что обеспечивает

### Drag-and-Drop через JavaScript

Для корректной работы в Firefox используется JavaScript для выполнения drag-and-drop операций.

### API для тестовых данных

Тестовые пользователи создаются через API перед тестом и автоматически удаляются после выполнения

### Поддержка ведущих нулей в номерах заказов

Метод `is_order_in_feed()` автоматически обрабатывает номера заказов с ведущими нулями:
- Если номер `12345`, пробует найти как `#012345` и `#12345`
- Использует `zfill(6)` для форматирования до 6 цифр
- Покрывает все варианты отображения номеров на странице

### Allure отчёты

- Декораторы `@allure.feature`, `@allure.story`, `@allure.title`
- Шаги в методах Page Object (`@allure.step`)
- Автоматические скриншоты при падении тестов
- Подробное описание каждого теста

## Возможные проблемы

### Тесты падают с TimeoutException
- Увеличьте время implicit_wait в conftest.py
- Проверьте скорость интернета

### Drag-and-drop не работает
- Убедитесь, что используется JavaScript для drag-and-drop (фикстура передается в тест)
- В Firefox это обязательное требование

### Локаторы не найдены
- Структура сайта могла измениться
- Проверьте актуальность локаторов через DevTools браузера

## Автор

Сергей - Дипломный проект Яндекс.Практикум

## API Документация

[Stellar Burgers API](https://code.s3.yandex.net/qa-automation-engineer/python-full/diploma/Api-Stellar_Burgers.pdf)

