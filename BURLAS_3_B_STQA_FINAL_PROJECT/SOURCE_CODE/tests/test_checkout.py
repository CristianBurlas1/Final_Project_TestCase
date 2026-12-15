import pytest

from config import config

pytestmark = pytest.mark.checkout


@pytest.mark.negative
def test_empty_first_name_shows_required_field_error(checkout_page):
    checkout_page.submit(
        "",
        config.CHECKOUT_INFO["last_name"],
        config.CHECKOUT_INFO["postal_code"],
    )
    assert checkout_page.error_message() == config.MESSAGES[
        "checkout_first_name_required"
    ]
    assert "checkout-step-one.html" in checkout_page.driver.current_url
