import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"

BASE_URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"
STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"

EXPLICIT_WAIT = 10
PAGE_LOAD_TIMEOUT = 30
HEADLESS = os.getenv("HEADLESS", "false").strip().lower() == "true"
DEMO_MODE = os.getenv("DEMO_MODE", "false").strip().lower() == "true"
DEMO_DELAY_SECONDS = float(os.getenv("DEMO_DELAY_SECONDS", "0.5"))
if DEMO_DELAY_SECONDS < 0:
    raise ValueError("DEMO_DELAY_SECONDS must be zero or greater")
WINDOW_SIZE = (1365, 900)

PRODUCTS = {
    "backpack": "Sauce Labs Backpack",
    "bike_light": "Sauce Labs Bike Light",
    "bolt_t_shirt": "Sauce Labs Bolt T-Shirt",
    "fleece_jacket": "Sauce Labs Fleece Jacket",
    "onesie": "Sauce Labs Onesie",
    "red_t_shirt": "Test.allTheThings() T-Shirt (Red)",
}

CHECKOUT_INFO = {
    "first_name": "Test",
    "last_name": "User",
    "postal_code": "6000",
}

MESSAGES = {
    "login_no_match": (
        "Epic sadface: Username and password do not match any user in this service"
    ),
    "login_locked_out": "Epic sadface: Sorry, this user has been locked out.",
    "checkout_first_name_required": "Error: First Name is required",
    "order_complete": "Thank you for your order!",
}
