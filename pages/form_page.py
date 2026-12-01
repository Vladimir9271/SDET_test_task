from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from utils.page_factory import PageElement, PageElements


class FormPage(BasePage):

    URL = "https://practice-automation.com/form-fields/"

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

    def open_form(self):
        self.open(self.URL)
        return self

    def fill_name(self, name):
        self.type_text(self.NAME, name)
        return self

    def fill_password(self, password):
        self.type_text(self.PASSWORD, password)
        return self

    def select_drinks(self):
        for checkbox in (self.MILK, self.COFFEE):
            if not checkbox.is_selected():
                self.click(checkbox)
        return self

    def select_color(self):
        self.click(self.YELLOW)
        return self

    def select_automation(self, index):
        element = self.AUTOMATION
        self.scroll_to(element)
        Select(element).select_by_index(index)
        return self

    def fill_email(self, email):
        self.type_text(self.EMAIL, email)
        return self

    def get_tools(self):
        return [element.text for element in self.TOOLS]

    def fill_message_with_tools(self):
        tools = self.get_tools()

        count = len(tools)
        longest = max(tools, key=len)

        message = (
            f"Tools count: {count}\n"
            f"Longest tool: {longest}"
        )

        self.type_text(self.MESSAGE, message)
        return self

    def submit(self):
        self.click(self.SUBMIT)
        return self