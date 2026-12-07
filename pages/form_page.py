"""Модуль для взаимодействия с формой тестового сайта.

Содержит класс страницы и методы для заполнения полей,
выбора элементов, отправки формы и проверки её состояния.
"""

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
    """Представляет страницу формы тестового сайта.
    
    Реализует взаимодействие с элементами страницы
    с использованием паттерна Page Object Model.
    """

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
        """Открывает страницу тестовой формы в браузере."""
        self.open(FORM_URL)
        return self

    @allure.step("Заполнение имени")
    def fill_name(self, name):
        """Заполняет поле имени пользователя.
        
        Args:
            name (str): Имя пользователя для ввода.
        """
        self.type_text(self.NAME, name)
        return self

    @allure.step("Заполнение пароля")
    def fill_password(self, password):
        """Заполняет поле пароля пользователя.
        
        Args:
            password (str): Пароль для ввода.
        """
        self.type_text(self.PASSWORD, password)
        return self

    @allure.step("Выбор напитков Milk и Coffee")
    def select_drinks(self):
        """Выбирает поля Milk и Coffee."""
        for checkbox in (self.MILK, self.COFFEE):
            if not checkbox.is_selected():
                self.click(checkbox)
        return self

    @allure.step("Выбор цвета Yellow")
    def select_color(self):
        """Выбирает поле Yellow."""
        self.click(self.YELLOW)
        return self

    @allure.step("Выбор варианта автоматизации")
    def select_automation(self, index):
        """Выбирает указанный вариант.
        
        Args:
            index (int): Индекс варианта.
        """
        element = self.AUTOMATION
        self.scroll_to(element)
        Select(element).select_by_index(index)
        return self

    @allure.step("Заполнение Email")
    def fill_email(self, email):
        """Заполняет поле почты пользователя.
        
        Args:
            email (str): Почта для ввода.
        """
        self.type_text(self.EMAIL, email)
        return self

    def get_tools(self):
        """Получает список названий инструментов автоматизации."""
        
        return [element.text for element in self.TOOLS]

    @allure.step("Формирование и заполнение сообщения")
    def fill_message_with_tools(self):
        """Формирует и заполняет сообщение об инструментах.

        Получает список инструментов автоматизации, определяет
        их количество и инструмент с самым длинным названием.

        Прикрепляет результаты вычислений к отчёту Allure
        и записывает сформированное сообщение в поле Message.
        """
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
        """Отправляет форму нажатием на кнопку Submit."""
        
        self.click(self.SUBMIT)
        return self
    
    @allure.step("Проверка валидности имени")
    def is_name_valid(self):
        """Проверяет валидность поля имени пользователя."""
        return self.NAME.get_property("validity")["valid"]
    
    def is_alert_present(self):
        """Проверяет наличие диалогового окна браузера.

        Ожидает появления диалогового окна в течение трёх секунд.
        Если время ожидания истекло, возвращает False.
        """
        
        try:
            WebDriverWait(self.driver, 3).until(
                EC.alert_is_present()
            )
            return True
        except TimeoutException:
            return False