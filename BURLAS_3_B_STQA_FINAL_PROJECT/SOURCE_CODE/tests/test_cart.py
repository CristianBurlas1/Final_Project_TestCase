import pytest

from config import config
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.cart


def test_cart_shows_selected_product(cart_page):
    assert cart_page.is_loaded()
    assert cart_page.item_names() == [config.PRODUCTS["backpack"]]


@pytest.mark.parametrize("product_name", config.PRODUCTS.values())
def test_cart_displays_each_selected_product(inventory_page, product_name):
    inventory_page.add_to_cart(product_name)
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.driver)

    assert cart_page.is_loaded()
    assert cart_page.item_names() == [product_name]


def test_removing_cart_item_leaves_cart_empty(cart_page):
    cart_page.remove_product(config.PRODUCTS["backpack"])
    assert cart_page.item_names() == []
    assert cart_page.cart_count() == 0


def test_continue_shopping_returns_to_inventory(cart_page):
    cart_page.continue_shopping()
    assert InventoryPage(cart_page.driver).is_loaded()


def test_cart_keeps_multiple_products_in_added_order(inventory_page):
    selected = list(config.PRODUCTS.values())[:2]
    for product_name in selected:
        inventory_page.add_to_cart(product_name)
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.driver)

    assert cart_page.is_loaded()
    assert cart_page.item_names() == selected


def test_removing_one_item_keeps_the_other_cart_item(inventory_page):
    selected = list(config.PRODUCTS.values())[:2]
    for product_name in selected:
        inventory_page.add_to_cart(product_name)
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.driver)

    assert cart_page.is_loaded()
    cart_page.remove_product(selected[0])
    assert cart_page.item_names() == [selected[1]]
    assert cart_page.cart_count() == 1
