import pytest

from config import config
from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.login


@pytest.mark.positive
def test_valid_credentials_open_inventory(login_page):
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    login_page.wait_for_url("inventory.html")
    assert InventoryPage(login_page.driver).is_loaded()


@pytest.mark.negative
@pytest.mark.parametrize(
    ("username", "password"),
    [
        ("unknown_user", config.PASSWORD),
        (config.STANDARD_USER, "wrong_password"),
    ],
    ids=("invalid-username", "invalid-password"),
)
def test_invalid_credentials_show_authentication_error(
    login_page, username, password
):
    login_page.login(username, password)
    assert login_page.error_message() == config.MESSAGES["login_no_match"]
    assert "inventory.html" not in login_page.driver.current_url


@pytest.mark.negative
def test_locked_out_account_is_rejected(login_page):
    login_page.login(config.LOCKED_OUT_USER, config.PASSWORD)
    assert login_page.error_message() == config.MESSAGES["login_locked_out"]
    assert "inventory.html" not in login_page.driver.current_url


@pytest.mark.negative
@pytest.mark.parametrize(
    ("username", "password", "expected_message"),
    [
        ("", config.PASSWORD, "Epic sadface: Username is required"),
        (config.STANDARD_USER, "", "Epic sadface: Password is required"),
        ("", "", "Epic sadface: Username is required"),
    ],
    ids=("missing-username", "missing-password", "missing-both"),
)
def test_missing_credentials_show_required_field_error(
    login_page, username, password, expected_message
):
    login_page.login(username, password)
    assert login_page.error_message() == expected_message
    assert "inventory.html" not in login_page.driver.current_url


def test_password_field_masks_entered_text(login_page):
    assert login_page.password_input_type() == "password"


@pytest.mark.positive
def test_valid_login_succeeds_after_an_invalid_attempt(login_page):
    login_page.login(config.STANDARD_USER, "wrong_password")
    assert login_page.error_message() == config.MESSAGES["login_no_match"]

    login_page.login(config.STANDARD_USER, config.PASSWORD)
    login_page.wait_for_url("inventory.html")
    assert InventoryPage(login_page.driver).is_loaded()


@pytest.mark.positive
def test_login_can_be_submitted_with_enter_key(login_page):
    login_page.login_with_enter(config.STANDARD_USER, config.PASSWORD)
    login_page.wait_for_url("inventory.html")
    assert InventoryPage(login_page.driver).is_loaded()


@pytest.mark.negative
def test_login_error_can_be_dismissed(login_page):
    login_page.login(config.STANDARD_USER, "wrong_password")
    assert login_page.error_message() == config.MESSAGES["login_no_match"]

    login_page.dismiss_error()
    assert not login_page.driver.find_elements(*login_page.ERROR_MESSAGE)
