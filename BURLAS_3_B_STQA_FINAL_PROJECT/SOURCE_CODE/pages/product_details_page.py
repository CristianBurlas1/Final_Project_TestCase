from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    ITEM_NAME = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICE = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    BACK_BUTTON = (By.CSS_SELECTOR, "[data-test='back-to-products']")

    def is_loaded(self, expected_name):
        return self.has_text(self.ITEM_NAME, expected_name)

    def item_name(self):
        return self.text(self.ITEM_NAME)

    def item_price(self):
        return float(self.text(self.ITEM_PRICE).replace("$", ""))
