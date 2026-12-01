from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self, url):
        self.driver.get(url)

    def scroll_to(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
            element
        )

    def click(self, element):
        self.scroll_to(element)

        self.wait.until(
            EC.element_to_be_clickable(element)
        ).click()

    def type_text(self, element, text):
        self.scroll_to(element)
        element.send_keys(text)

    def get_alert(self):
        return self.wait.until(EC.alert_is_present())