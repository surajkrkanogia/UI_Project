from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_overview_page import CheckoutOverviewPage


class CheckoutInformationPage(BasePage):
    _FIRST_NAME = (By.CSS_SELECTOR, '[data-test="firstName"]')
    _LAST_NAME = (By.CSS_SELECTOR, '[data-test="lastName"]')
    _POSTAL_CODE = (By.CSS_SELECTOR, '[data-test="postalCode"]')
    _CONTINUE_BUTTON = (By.CSS_SELECTOR, '[data-test="continue"]')

    def submit_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> CheckoutOverviewPage:
        self.enter_text(self._FIRST_NAME, first_name)
        self.enter_text(self._LAST_NAME, last_name)
        self.enter_text(self._POSTAL_CODE, postal_code)
        self.click(self._CONTINUE_BUTTON)
        self.wait_for_url("checkout-step-two.html")
        return CheckoutOverviewPage(self.driver)
