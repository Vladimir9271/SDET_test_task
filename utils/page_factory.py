from selenium.webdriver.support import expected_conditions as EC


class PageElement:

    def __init__(self, by, value):
        self.locator = (by, value)

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.wait.until(
            EC.visibility_of_element_located(self.locator)
        )


class PageElements:

    def __init__(self, by, value):
        self.locator = (by, value)

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.wait.until(
            EC.visibility_of_all_elements_located(self.locator)
        )