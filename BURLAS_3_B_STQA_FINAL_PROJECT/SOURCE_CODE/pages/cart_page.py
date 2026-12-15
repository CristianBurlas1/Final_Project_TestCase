from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "[data-test='checkout']")
    CONTINUE_SHOPPING_BUTTON = (By.CSS_SELECTOR, "[data-test='continue-shopping']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")

    def is_loaded(self):
        return self.has_text(self.TITLE, "Your Cart")

    def item_names(self):
        return [
            item.text
            for item in self.driver.find_elements(*self.ITEM_NAMES)
            if item.is_displayed()
        ]

    def remove_product(self, product_name):
        for card in self.driver.find_elements(*self.ITEMS):
            if not card.is_displayed():
                continue
            name = card.find_element(*self.ITEM_NAMES).text
            if name == product_name:
                button = card.find_element(By.TAG_NAME, "button")
                self.driver.execute_script("arguments[0].click();", button)
                self.demo_pause()
                self.wait_for(
                    EC.invisibility_of_element(card),
                    f"{product_name!r} to be removed from the cart",
                )
                return
        raise AssertionError(f"Product not found in cart: {product_name}")

    def cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def continue_shopping(self):
        button = self.clickable(self.CONTINUE_SHOPPING_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)
        self.demo_pause()
        self.wait_for_url("inventory.html")

    def checkout(self):
        button = self.clickable(self.CHECKOUT_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)
        self.demo_pause()
        self.wait_for_url("checkout-step-one.html")
