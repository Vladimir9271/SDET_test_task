"""Создание экземпляра браузера и скриншот при вылете теста"""

import pytest
import allure

from selenium import webdriver
from selenium.common.exceptions import WebDriverException


@pytest.fixture
def driver():
    """Создаёт экземпляр браузера для выполнения теста."""
    browser = webdriver.Chrome()
    browser.maximize_window()

    try:
        yield browser
    finally:
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Обрабатывает результаты выполнения теста."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver is not None:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="Скриншот ошибки",
                    attachment_type=allure.attachment_type.PNG
                )
            except WebDriverException:
                pass