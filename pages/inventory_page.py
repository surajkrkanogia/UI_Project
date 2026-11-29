from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as expected

from pages.base_page import BasePage
from pages.cart_page import CartPage


class InventoryPage(BasePage):
    _TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    _INVENTORY_ITEMS = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    _ITEM_NAME = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    _ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, '[data-test^="add-to-cart"]')
    _CART_LINK = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')

    def wait_until_loaded(self) -> None:
        self.find_visible(self._TITLE)
        self.wait_for_url("inventory.html")

    def get_title(self) -> str:
        return self.get_text(self._TITLE)

    def add_item_to_cart(self, name: str) -> None:
        items = self.wait.until(
            expected.presence_of_all_elements_located(self._INVENTORY_ITEMS)
        )
        for item in items:
            if self._get_item_name(item) == name:
                item.find_element(*self._ADD_TO_CART_BUTTON).click()
                return
        raise NoSuchElementException(f"Inventory item not found: {name}")

    def open_cart(self) -> CartPage:
        self.click(self._CART_LINK)
        self.wait_for_url("cart.html")
        return CartPage(self.driver)

    def _get_item_name(self, item: WebElement) -> str:
        return item.find_element(*self._ITEM_NAME).text
