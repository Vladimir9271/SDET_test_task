"""Модуль автоматизированных тестов веб-формы.

Содержит позитивный сценарий отправки формы
и негативный сценарий проверки обязательного поля Name.
"""
import allure

from pages.form_page import FormPage
from test_data import NAME, PASSWORD, EMAIL


@allure.title("TC-001 — Успешная отправка формы")
@allure.tag("Positive")
@allure.description("Проверка заполнения и отправки формы")
@allure.feature("Form Fields")
@allure.severity(allure.severity_level.CRITICAL)
def test_form(driver):
    """Проверяет успешную отправку корректно заполненной формы.

    Заполняет поля формы тестовыми данными, отправляет форму
    и проверяет текст появившегося диалогового окна.

    Args:
        driver (WebDriver): Веб-драйвер, предоставляемый фикстурой.
    """
    page = FormPage(driver)

    (
        page.open_form()
        .fill_name(NAME)
        .fill_password(PASSWORD)
        .select_drinks()
        .select_color()
        .select_automation(1)
        .fill_email(EMAIL)
        .fill_message_with_tools()
        .submit()
    )

    with allure.step("Проверка сообщения об успешной отправке"):
        alert = page.get_alert()
        actual_text = alert.text
        alert.accept()

        assert actual_text == "Message received!", (
            f"Unexpected alert: {actual_text}"
        )
        

@allure.title("TC-002 — Отправка формы с пустым именем")
@allure.tag("Negative")        
@allure.description("Проверка обязательности поля Name")
@allure.feature("Form Fields")
@allure.severity(allure.severity_level.NORMAL)
def test_invalid_name(driver):
    """Проверяет блокировку отправки формы с пустым именем.

    Заполняет остальные поля корректными данными, пытается
    отправить форму и проверяет отсутствие диалогового окна
    и состояние HTML-валидации поля Name.

    Args:
        driver (WebDriver): Веб-драйвер, предоставляемый фикстурой.
    """
    page = FormPage(driver)

    (
        page.open_form()
        .fill_name("")
        .fill_password(PASSWORD)
        .select_drinks()
        .select_color()
        .select_automation(1)
        .fill_email(EMAIL)
        .fill_message_with_tools()
        .submit()
    )

    with allure.step("Проверка блокировки отправки формы"):
        assert not page.is_alert_present(), (
            "Форма отправлена с пустым именем"
        )

        assert not page.is_name_valid(), (
            "Пустое имя прошло валидацию"
        )