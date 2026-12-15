from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from config import config
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE_BUTTON = (By.CSS_SELECTOR, "[data-test='error-button']")

    def load(self):
        self.driver.get(config.BASE_URL)
        self.visible(self.LOGIN_BUTTON)
        return self

    def login(self, username, password):
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def login_with_enter(self, username, password):
        self.enter_text(self.USERNAME, username)
        password_field = self.visible(self.PASSWORD)
        password_field.clear()
        password_field.send_keys(password, Keys.ENTER)
        self.demo_pause()

    def error_message(self):
        return self.text(self.ERROR_MESSAGE)

    def dismiss_error(self):
        self.click(self.ERROR_CLOSE_BUTTON)
        self.wait_for(
            EC.invisibility_of_element_located(self.ERROR_MESSAGE),
            "login validation error to be dismissed",
        )

    def password_input_type(self):
        return self.visible(self.PASSWORD).get_attribute("type")
