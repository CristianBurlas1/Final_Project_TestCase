"""Shared browser fixtures and failure-screenshot reporting."""
import base64
import os
import warnings

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options

from config import config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from utilities.helpers import screenshot_path


def _chrome_options():
    options = Options()
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )
    if config.HEADLESS:
        options.add_argument("--headless=new")
    width, height = config.WINDOW_SIZE
    options.add_argument(f"--window-size={width},{height}")
    options.add_argument("--disable-notifications")
    return options


@pytest.fixture
def driver():
    browser = webdriver.Chrome(options=_chrome_options())
    browser.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).load()


@pytest.fixture
def inventory_page(driver):
    LoginPage(driver).load().login(config.STANDARD_USER, config.PASSWORD)
    page = InventoryPage(driver)
    assert page.is_loaded(), "Inventory page did not load after login"
    return page


@pytest.fixture
def cart_page(inventory_page):
    inventory_page.add_to_cart(config.PRODUCTS["backpack"])
    inventory_page.open_cart()
    page = CartPage(inventory_page.driver)
    assert page.is_loaded(), "Shopping cart page did not load"
    return page


@pytest.fixture
def checkout_page(cart_page):
    cart_page.checkout()
    page = CheckoutPage(cart_page.driver)
    assert page.is_loaded(), "Checkout information page did not load"
    return page


@pytest.fixture
def overview_page(checkout_page):
    checkout_page.submit(**config.CHECKOUT_INFO)
    checkout_page.wait_for_url("checkout-step-two.html")
    page = OverviewPage(checkout_page.driver)
    assert page.is_loaded(), "Checkout overview page did not load"
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when not in ("setup", "call"):
        return
    success_evidence = (
        report.when == "call"
        and report.passed
        and item.get_closest_marker("screenshot") is not None
    )
    if not report.failed and not success_evidence:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    worker_id = os.getenv("PYTEST_XDIST_WORKER", "master")
    path = screenshot_path(config.SCREENSHOTS_DIR, item.nodeid, worker_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        saved = browser.save_screenshot(str(path))
    except WebDriverException as error:
        warnings.warn(f"Test screenshot could not be captured: {error}")
        return
    if not saved:
        warnings.warn(f"WebDriver did not save the test screenshot: {path}")
        return

    image = base64.b64encode(path.read_bytes()).decode("ascii")
    title = "Logout success screenshot" if success_evidence else "Failure screenshot"
    report.extras = getattr(report, "extras", []) + [
        extras.png(image, title)
    ]
