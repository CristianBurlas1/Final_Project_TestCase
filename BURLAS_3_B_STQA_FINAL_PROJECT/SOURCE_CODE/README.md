# SauceDemo Automation Starter

A 53-test framework for SauceDemo using Python, Pytest, Selenium WebDriver, and the Page Object Model.

## Project structure

```text
SOURCE_CODE/
|-- config/config.py
|-- pages/
|   |-- base_page.py
|   |-- login_page.py
|   |-- inventory_page.py
|   |-- cart_page.py
|   |-- checkout_page.py
|   |-- overview_page.py
|   `-- product_details_page.py
|-- tests/
|   |-- test_login.py
|   |-- test_inventory.py
|   |-- test_logout.py
|   |-- test_cart.py
|   |-- test_checkout.py
|   `-- test_order.py
|-- utilities/helpers.py
|-- reports/
|-- screenshots/
|-- conftest.py
|-- pytest.ini
`-- requirements.txt
```

## Setup (Windows PowerShell)

```powershell
cd SOURCE_CODE
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Selenium Manager obtains the compatible ChromeDriver on first run. Google Chrome and internet access are required.

## Run the 53 tests

```powershell
pytest
```

Pytest writes an HTML report to `reports/test_report.html`. Failed-test screenshots are saved in `screenshots/` and added to the report; the logout test also attaches a screenshot of the successful login-page return.

## Slow demo mode

For a visible end-to-end demonstration, slow down actions with a configurable pause. This does not change `WebDriverWait`; it still waits for each page or element condition.

```powershell
$env:HEADLESS="false"
$env:DEMO_MODE="true"
$env:DEMO_DELAY_SECONDS="0.8"
pytest tests/test_order.py::test_order_totals_and_successful_completion -s
```

Increase or decrease `DEMO_DELAY_SECONDS` as needed. Unset `DEMO_MODE` (or set it to `false`) to run at normal speed.

To run Chrome headlessly:

```powershell
$env:HEADLESS="true"
pytest
```

The test accounts and password are the public SauceDemo demo credentials. Do not use real credentials in this project.
