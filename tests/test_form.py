from pages.form_page import FormPage


def test_form(driver):
    page = FormPage(driver)

    (
        page.open_form()
        .fill_name("Vladimir")
        .fill_password("123456")
        .select_drinks()
        .select_color()
        .select_automation(1)
        .fill_email("name@example.com")
        .fill_message_with_tools()
        .submit()
    )

    alert = page.get_alert()

    assert alert.text == "Message received!"

    alert.accept()