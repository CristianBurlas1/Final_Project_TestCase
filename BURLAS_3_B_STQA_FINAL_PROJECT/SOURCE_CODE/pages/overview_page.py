import re

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OverviewPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    SUBTOTAL = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
    TAX = (By.CSS_SELECTOR, "[data-test='tax-label']")
    TOTAL = (By.CSS_SELECTOR, "[data-test='total-label']")
    FINISH_BUTTON = (By.CSS_SELECTOR, "[data-test='finish']")
    COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")
    BACK_HOME_BUTTON = (By.CSS_SELECTOR, "[data-test='back-to-products']")

    @staticmethod
    def _amount(label):
        match = re.search(r"\$([0-9]+(?:\.[0-9]{2})?)", label)
        if match is None:
            raise ValueError(f"Could not parse currency amount from {label!r}")
        return float(match.group(1))

    def is_loaded(self):
        return self.has_text(self.TITLE, "Checkout: Overview")

    def item_names(self):
        return [item.text for item in self.visible_all(self.ITEM_NAMES)]

    def subtotal(self):
        return self._amount(self.text(self.SUBTOTAL))

    def tax(self):
        return self._amount(self.text(self.TAX))

    def total(self):
        return self._amount(self.text(self.TOTAL))

    def finish(self):
        self.click(self.FINISH_BUTTON)
        self.visible(self.COMPLETE_HEADER)

    def confirmation_message(self):
        return self.text(self.COMPLETE_HEADER)

    def back_home(self):
        self.click(self.BACK_HOME_BUTTON)
        self.wait_for_url("inventory.html")
