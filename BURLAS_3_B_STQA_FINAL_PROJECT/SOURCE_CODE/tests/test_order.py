import pytest

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.overview_page import OverviewPage

pytestmark = pytest.mark.order


@pytest.mark.positive
def test_order_totals_and_successful_completion(overview_page):
    assert overview_page.item_names() == [config.PRODUCTS["backpack"]]
    assert overview_page.subtotal() == pytest.approx(29.99)
    assert overview_page.tax() == pytest.approx(2.40)
    assert overview_page.total() == pytest.approx(
        overview_page.subtotal() + overview_page.tax()
    )

    overview_page.finish()
    assert overview_page.confirmation_message() == config.MESSAGES["order_complete"]


def _open_overview_for_products(inventory_page, product_names):
    for product_name in product_names:
        inventory_page.add_to_cart(product_name)
    inventory_page.open_cart()
    cart_page = CartPage(inventory_page.driver)
    cart_page.checkout()
    checkout_page = CheckoutPage(inventory_page.driver)
    checkout_page.submit(**config.CHECKOUT_INFO)
    checkout_page.wait_for_url("checkout-step-two.html")
    return OverviewPage(inventory_page.driver)


def test_overview_lists_two_selected_products(inventory_page):
    selected = list(config.PRODUCTS.values())[:2]
    overview_page = _open_overview_for_products(inventory_page, selected)
    assert overview_page.item_names() == selected


def test_overview_lists_all_selected_products(inventory_page):
    selected = list(config.PRODUCTS.values())
    overview_page = _open_overview_for_products(inventory_page, selected)
    assert overview_page.item_names() == selected


def test_two_product_order_totals_match_line_item_prices(inventory_page):
    selected = list(config.PRODUCTS.values())[:2]
    expected_subtotal = sum(
        price
        for name, price in zip(inventory_page.item_names(), inventory_page.item_prices())
        if name in selected
    )
    overview_page = _open_overview_for_products(inventory_page, selected)

    assert overview_page.subtotal() == pytest.approx(expected_subtotal)
    assert overview_page.total() == pytest.approx(
        overview_page.subtotal() + overview_page.tax()
    )


def test_all_product_order_totals_match_line_item_prices(inventory_page):
    selected = list(config.PRODUCTS.values())
    expected_subtotal = sum(inventory_page.item_prices())
    overview_page = _open_overview_for_products(inventory_page, selected)

    assert overview_page.subtotal() == pytest.approx(expected_subtotal)
    assert overview_page.total() == pytest.approx(
        overview_page.subtotal() + overview_page.tax()
    )


def test_six_product_order_tax_matches_eight_percent(inventory_page):
    selected = list(config.PRODUCTS.values())
    overview_page = _open_overview_for_products(inventory_page, selected)

    assert overview_page.tax() == pytest.approx(
        round(overview_page.subtotal() * 0.08, 2)
    )


def test_multi_product_order_can_be_completed(inventory_page):
    selected = list(config.PRODUCTS.values())[:2]
    overview_page = _open_overview_for_products(inventory_page, selected)

    overview_page.finish()
    assert overview_page.confirmation_message() == config.MESSAGES["order_complete"]


def test_back_home_returns_to_inventory_after_order(overview_page):
    overview_page.finish()
    overview_page.back_home()
    assert InventoryPage(overview_page.driver).is_loaded()


def test_completed_order_clears_cart(overview_page):
    overview_page.finish()
    overview_page.back_home()
    assert InventoryPage(overview_page.driver).cart_count() == 0
