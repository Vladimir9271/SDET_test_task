"""Модуль автоматизированных тестов."""

import allure

from pages.form_page import FormPage
from data.user import NAME, PASSWORD, EMAIL


@allure.title("TC-001 — Успешная отправка формы")
@allure.tag("Positive")
@allure.description("Проверка заполнения и отправки формы")
@allure.feature("Form Fields")
@allure.severity(allure.severity_level.CRITICAL)
def test_form(driver):
    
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