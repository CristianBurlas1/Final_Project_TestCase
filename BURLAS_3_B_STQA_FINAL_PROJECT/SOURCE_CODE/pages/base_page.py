import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import config


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def wait_for(self, condition, description, timeout=config.EXPLICIT_WAIT):
        try:
            return WebDriverWait(self.driver, timeout).until(condition)
        except TimeoutException as error:
            raise TimeoutException(
                f"Timed out waiting for {description}; current URL: "
                f"{self.driver.current_url}"
            ) from error

    def visible(self, locator):
        return self.wait_for(
            EC.visibility_of_element_located(locator),
            f"element {locator} to be visible",
        )

    def visible_all(self, locator):
        return self.wait_for(
            EC.visibility_of_all_elements_located(locator),
            f"elements {locator} to be visible",
        )

    def clickable(self, locator):
        return self.wait_for(
            EC.element_to_be_clickable(locator),
            f"element {locator} to be clickable",
        )

    def click(self, locator):
        self.clickable(locator).click()
        self.demo_pause()

    def enter_text(self, locator, value):
        field = self.visible(locator)
        field.clear()
        field.send_keys(value)
        self.demo_pause()

    @staticmethod
    def demo_pause():
        if config.DEMO_MODE and config.DEMO_DELAY_SECONDS:
            time.sleep(config.DEMO_DELAY_SECONDS)

    def text(self, locator):
        return self.visible(locator).text

    def has_text(self, locator, expected):
        return self.wait_for(
            lambda driver: driver.find_element(*locator).text == expected,
            f"element {locator} to contain the exact text {expected!r}",
        )

    def wait_for_url(self, url_fragment):
        self.wait_for(
            EC.url_contains(url_fragment),
            f"URL to contain {url_fragment!r}",
        )
