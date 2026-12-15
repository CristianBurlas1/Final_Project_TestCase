from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.NAME, "postalCode")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE_BUTTON = (By.CSS_SELECTOR, "[data-test='error-button']")
    CANCEL_BUTTON = (By.CSS_SELECTOR, "[data-test='cancel']")

    def is_loaded(self):
        return self.has_text(self.TITLE, "Checkout: Your Information")

    def submit(self, first_name, last_name, postal_code):
        self.enter_text(self.FIRST_NAME, first_name)
        self.enter_text(self.LAST_NAME, last_name)
        self.enter_text(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE_BUTTON)

    def error_message(self):
        return self.text(self.ERROR_MESSAGE)

    def field_value(self, locator):
        return self.visible(locator).get_attribute("value")

    def dismiss_error(self):
        self.click(self.ERROR_CLOSE_BUTTON)
        self.wait_for(
            EC.invisibility_of_element_located(self.ERROR_MESSAGE),
            "checkout validation error to be dismissed",
        )

    def cancel(self):
        self.click(self.CANCEL_BUTTON)
        self.wait_for_url("cart.html")
