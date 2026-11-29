from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from pages.base_page import BasePage
from pages.checkout_information_page import CheckoutInformationPage


class CartPage(BasePage):
    _CART_ITEMS = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    _ITEM_NAME = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    _CHECKOUT_BUTTON = (By.CSS_SELECTOR, '[data-test="checkout"]')

    def contains_item(self, name: str) -> bool:
        return self.wait.until(lambda _: self._contains_item(name))

    def checkout(self) -> CheckoutInformationPage:
        self.click(self._CHECKOUT_BUTTON)
        self.wait_for_url("checkout-step-one.html")
        return CheckoutInformationPage(self.driver)

    def _get_item_name(self, item: WebElement) -> str:
        return item.find_element(*self._ITEM_NAME).text

    def _contains_item(self, name: str) -> bool:
        try:
            return any(
                self._get_item_name(item) == name
                for item in self.driver.find_elements(*self._CART_ITEMS)
            )
        except StaleElementReferenceException:
            return False
