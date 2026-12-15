import pytest

from config import config

pytestmark = pytest.mark.logout


@pytest.mark.screenshot
def test_logout_returns_to_login(login_page, inventory_page):
    inventory_page.logout()
    assert login_page.visible(login_page.LOGIN_BUTTON).is_displayed()
    assert "inventory.html" not in inventory_page.driver.current_url


def test_logout_returns_to_login_from_nonempty_cart(login_page, inventory_page):
    inventory_page.add_to_cart(config.PRODUCTS["backpack"])
    inventory_page.logout()

    assert login_page.visible(login_page.LOGIN_BUTTON).is_displayed()
    assert "inventory.html" not in login_page.driver.current_url
