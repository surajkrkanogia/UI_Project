# SauceDemo UI Automation

Browser-based UI tests for [SauceDemo](https://www.saucedemo.com/) using
Selenium, pytest, pytest-bdd, and the Page Object Model.

## Scenarios

The Gherkin feature in `features/saucedemo.feature` covers:

- Rejection of invalid login credentials
- Adding the Sauce Labs Backpack to the cart
- Completing checkout and verifying the order confirmation

## Project layout

```text
features/
  saucedemo.feature
pages/
  base_page.py
  login_page.py
  inventory_page.py
  cart_page.py
  checkout_information_page.py
  checkout_overview_page.py
  checkout_complete_page.py
tests/
  conftest.py
  steps/
    test_saucedemo_steps.py
pytest.ini
requirements.txt
```

Step definitions describe actions and assertions; page objects contain the
Selenium locators and page interactions.

## Prerequisites

- Python and Google Chrome
- Allure Commandline and Java to view the HTML report

Selenium Manager locates or downloads the matching Chrome driver when needed.
The tests use SauceDemo's public `standard_user` account by default
(`secret_sauce`).

## Setup on Windows

From the project directory, create and activate a virtual environment and
install dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The base URL and login credentials can be overridden with environment
variables:

```powershell
$env:SAUCEDEMO_BASE_URL = "https://www.saucedemo.com"
$env:SAUCEDEMO_USERNAME = "standard_user"
$env:SAUCEDEMO_PASSWORD = "secret_sauce"
```

## Run the tests

Run headlessly by default:

```powershell
python -m pytest
```

To display the Chrome window while the tests run:

```powershell
python -m pytest --headed
```

Pytest is configured to write fresh Allure results to `allure-results/` on
each run.

## View the Allure report

Install Allure Commandline using the
[official installation guide](https://allurereport.org/docs/install/), then
serve the report locally:

```powershell
allure serve allure-results
```

To generate a persistent HTML report instead:

```powershell
allure generate allure-results --clean -o allure-report
allure open allure-report
```
