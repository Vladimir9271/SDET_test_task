# SDET Test Task

Тестируемая страница: https://practice-automation.com/form-fields/

## Стек технологий

- Python
- Selenium WebDriver
- PyTest
- Allure

## Архитектура

В проекте реализованы следующие подходы:

- **Page Object Model**
- **Page Factory**

Для поиска веб-элементов используются ID, CSS Selector и XPath.

## Структура проекта

- `pages/base_page.py` — базовые методы.
- `pages/form_page.py` — описание тестируемой страницы.
- `utils/page_factory.py` — реализация Page Factory.
- `tests/test_form.py` — тест.
- `conftest.py` — фикстуры PyTest.

## Установка и запуск
 
### Запуск тестирования

```
python -m pytest
```

### Формирование отчёта allure

```
python -m pytest -v --alluredir=allure-results --clean-alluredir
```

### Открытие отчёта:

```
allure serve allure-results
```