import pytest

from config import config
from pages.inventory_page import InventoryPage
from pages.product_details_page import ProductDetailsPage

pytestmark = pytest.mark.inventory


def test_inventory_displays_six_products(inventory_page):
    names = inventory_page.item_names()
    assert len(names) == 6
    assert names[0] == config.PRODUCTS["backpack"]
    assert all(names)


def test_sort_products_by_price_low_to_high(inventory_page):
    inventory_page.sort_by_price_low_to_high()
    prices = inventory_page.item_prices()
    assert prices == sorted(prices)


def test_add_product_updates_cart_badge(inventory_page):
    inventory_page.add_to_cart(config.PRODUCTS["backpack"])
    assert inventory_page.cart_count() == 1


@pytest.mark.parametrize(
    ("sort_value", "expected_order"),
    [
        ("az", "ascending"),
        ("za", "descending"),
        ("hilo", "price-descending"),
    ],
    ids=("name-a-to-z", "name-z-to-a", "price-high-to-low"),
)
def test_inventory_sorting_options(inventory_page, sort_value, expected_order):
    inventory_page.sort_by(sort_value)
    if expected_order == "ascending":
        names = inventory_page.item_names()
        assert names == sorted(names)
    elif expected_order == "descending":
        names = inventory_page.item_names()
        assert names == sorted(names, reverse=True)
    else:
        prices = inventory_page.item_prices()
        assert prices == sorted(prices, reverse=True)


@pytest.mark.parametrize("product_name", config.PRODUCTS.values())
def test_inventory_add_remove_button_toggles_for_each_product(
    inventory_page, product_name
):
    inventory_page.add_to_cart(product_name)
    assert inventory_page.product_button_label(product_name) == "Remove"
    assert inventory_page.cart_count() == 1

    inventory_page.add_to_cart(product_name)
    assert inventory_page.product_button_label(product_name) == "Add to cart"
    assert inventory_page.cart_count() == 0


@pytest.mark.parametrize("product_name", config.PRODUCTS.values())
def test_each_product_opens_its_matching_details_page(inventory_page, product_name):
    inventory_page.open_product(product_name)
    details_page = ProductDetailsPage(inventory_page.driver)
    assert details_page.is_loaded(product_name)
    assert details_page.item_name() == product_name


def test_reset_app_state_clears_the_cart(inventory_page):
    inventory_page.add_to_cart(config.PRODUCTS["backpack"])
    assert inventory_page.cart_count() == 1

    inventory_page.reset_app_state()
    assert inventory_page.cart_count() == 0
