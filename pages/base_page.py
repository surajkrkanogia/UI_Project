from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as expected
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_visible(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(expected.visibility_of_element_located(locator))

    def click(self, locator: tuple[str, str]) -> None:
        self.wait.until(expected.element_to_be_clickable(locator)).click()

    def enter_text(self, locator: tuple[str, str], value: str) -> None:
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(value)

    def get_text(self, locator: tuple[str, str]) -> str:
        return self.find_visible(locator).text

    def wait_for_url(self, url_fragment: str) -> None:
        self.wait.until(expected.url_contains(url_fragment))
