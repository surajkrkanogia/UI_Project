from collections.abc import Iterator
import os

import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver


@pytest.fixture(scope="session")
def saucedemo_base_url() -> str:
    return os.getenv("SAUCEDEMO_BASE_URL", "https://www.saucedemo.com")


@pytest.fixture(scope="session")
def saucedemo_credentials() -> tuple[str, str]:
    return (
        os.getenv("SAUCEDEMO_USERNAME", "standard_user"),
        os.getenv("SAUCEDEMO_PASSWORD", "secret_sauce"),
    )


@pytest.fixture
def driver() -> Iterator[WebDriver]:
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
