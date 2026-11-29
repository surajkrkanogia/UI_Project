from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.checkout_complete_page import CheckoutCompletePage


class CheckoutOverviewPage(BasePage):
    _FINISH_BUTTON = (By.CSS_SELECTOR, '[data-test="finish"]')

    def finish_order(self) -> CheckoutCompletePage:
        self.click(self._FINISH_BUTTON)
        self.wait_for_url("checkout-complete.html")
        return CheckoutCompletePage(self.driver)
