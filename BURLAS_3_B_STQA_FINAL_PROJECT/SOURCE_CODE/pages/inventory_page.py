from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from config import config
from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    ITEMS = (By.CSS_SELECTOR, "[data-test='inventory-item']")
    ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    RESET_LINK = (By.ID, "reset_sidebar_link")

    def is_loaded(self):
        return self.has_text(self.TITLE, "Products")

    def item_names(self):
        return [item.text for item in self.visible_all(self.ITEM_NAMES)]

    def item_prices(self):
        return [
            float(item.text.replace("$", ""))
            for item in self.visible_all(self.ITEM_PRICES)
        ]

    def cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def _product_button(self, product_name):
        cards = self.visible_all(self.ITEMS)
        for card in cards:
            name = card.find_element(*self.ITEM_NAMES).text
            if name == product_name:
                return card.find_element(By.TAG_NAME, "button")
        raise AssertionError(f"Product not found in inventory: {product_name}")

    def add_to_cart(self, product_name):
        button = self._product_button(product_name)
        previous_count = self.cart_count()
        change = -1 if button.text == "Remove" else 1
        button.click()
        expected_count = previous_count + change
        self.wait_for(
            lambda driver: self.cart_count() == expected_count,
            f"cart badge count to become {expected_count}",
        )
        self.demo_pause()

    def sort_by_price_low_to_high(self):
        Select(self.visible(self.SORT)).select_by_value("lohi")
        self.demo_pause()

    def sort_by(self, value):
        Select(self.visible(self.SORT)).select_by_value(value)
        self.demo_pause()

    def product_button_label(self, product_name):
        return self._product_button(product_name).text

    def open_product(self, product_name):
        cards = self.visible_all(self.ITEMS)
        for card in cards:
            name = card.find_element(*self.ITEM_NAMES)
            if name.text == product_name:
                name.click()
                self.wait_for_url("inventory-item.html")
                self.demo_pause()
                return
        raise AssertionError(f"Product not found in inventory: {product_name}")

    def open_menu(self):
        self.click(self.MENU_BUTTON)
        self.visible(self.LOGOUT_LINK)

        position = {"x": None, "stable_polls": 0}

        def menu_has_stopped_moving(driver):
            current_x = driver.find_element(*self.LOGOUT_LINK).rect["x"]
            if current_x == position["x"]:
                position["stable_polls"] += 1
            else:
                position["x"] = current_x
                position["stable_polls"] = 0
            return current_x >= 0 and position["stable_polls"] >= 2

        self.wait_for(
            menu_has_stopped_moving,
            "side menu to finish sliding into view",
        )

    def logout(self):
        self.open_menu()
        logout_link = self.clickable(self.LOGOUT_LINK)
        self.driver.execute_script("arguments[0].click();", logout_link)
        self.demo_pause()
        self.wait_for(
            lambda driver: driver.current_url.rstrip("/")
            == config.BASE_URL.rstrip("/"),
            "logout to return to the login page",
        )
        self.visible((By.ID, "login-button"))

    def reset_app_state(self):
        self.open_menu()
        self.click(self.RESET_LINK)
        self.visible(self.CART_LINK)

    def open_cart(self):
        self.click(self.CART_LINK)
        self.wait_for_url("cart.html")
