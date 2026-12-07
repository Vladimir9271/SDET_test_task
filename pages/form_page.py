from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import allure

from pages.base_page import BasePage
from utils.page_factory import PageElement, PageElements

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import FORM_URL


class FormPage(BasePage):
    """Представление страницы в виде класса с методами для взаимодействия с ней."""

    NAME = PageElement(By.ID, "name-input")
    PASSWORD = PageElement(By.CSS_SELECTOR, "input[type='password']")

    MILK = PageElement(By.ID, "drink2")
    COFFEE = PageElement(By.ID, "drink3")
    YELLOW = PageElement(By.ID, "color3")

    AUTOMATION = PageElement(By.ID, "automation")
    EMAIL = PageElement(By.ID, "email")
    MESSAGE = PageElement(By.ID, "message")

    TOOLS = PageElements(By.CSS_SELECTOR, "ul li")
    SUBMIT = PageElement(By.XPATH, "//*[@id='submit-btn']")

    @allure.step("Открытие страницы")
    def open_form(self):
        self.open(FORM_URL)
        return self

    @allure.step("Заполнение имени")
    def fill_name(self, name):
        self.type_text(self.NAME, name)
        return self

    @allure.step("Заполнение пароля")
    def fill_password(self, password):
        self.type_text(self.PASSWORD, password)
        return self

    @allure.step("Выбор напитков Milk и Coffee")
    def select_drinks(self):
        for checkbox in (self.MILK, self.COFFEE):
            if not checkbox.is_selected():
                self.click(checkbox)
        return self

    @allure.step("Выбор цвета Yellow")
    def select_color(self):
        self.click(self.YELLOW)
        return self

    @allure.step("Выбор варианта автоматизации")
    def select_automation(self, index):
        element = self.AUTOMATION
        self.scroll_to(element)
        Select(element).select_by_index(index)
        return self

    @allure.step("Заполнение Email")
    def fill_email(self, email):
        self.type_text(self.EMAIL, email)
        return self

    def get_tools(self):
        """Получает список названий инструментов автоматизации."""
        
        return [element.text for element in self.TOOLS]

    @allure.step("Формирование и заполнение сообщения")
    def fill_message_with_tools(self):
        
        tools = self.get_tools()

        count = len(tools)
        longest = max(tools, key=len)

        message = (
            f"Tools count: {count}\n"
            f"Longest tool: {longest}"
        )

        allure.attach(
            message,
            name="Результаты вычислений",
            attachment_type=allure.attachment_type.TEXT
        )

        self.type_text(self.MESSAGE, message)
        return self

    @allure.step("Отправка формы")
    def submit(self):
        
        self.click(self.SUBMIT)
        return self
    
    @allure.step("Проверка валидности имени")
    def is_name_valid(self):
        
        return self.NAME.get_property("validity")["valid"]
    
    def is_alert_present(self):
        """Проверяет наличие диалогового окна браузера."""
        
        try:
            WebDriverWait(self.driver, 3).until(
                EC.alert_is_present()
            )
            return True
        except TimeoutException:
            return False