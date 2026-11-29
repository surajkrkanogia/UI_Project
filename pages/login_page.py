from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    _USERNAME = (By.CSS_SELECTOR, '[data-test="username"]')
    _PASSWORD = (By.CSS_SELECTOR, '[data-test="password"]')
    _LOGIN_BUTTON = (By.CSS_SELECTOR, '[data-test="login-button"]')
    _ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    def open(self, base_url: str) -> None:
        self.driver.get(base_url.rstrip("/") + "/")

    def login(self, username: str, password: str) -> None:
        self.enter_text(self._USERNAME, username)
        self.enter_text(self._PASSWORD, password)
        self.click(self._LOGIN_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self._ERROR_MESSAGE)
