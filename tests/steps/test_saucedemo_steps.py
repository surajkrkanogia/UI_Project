from pytest_bdd import given, parsers, scenarios, then, when

from pages.cart_page import CartPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.checkout_information_page import CheckoutInformationPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


scenarios("saucedemo.feature")


@given("I am on the SauceDemo login page", target_fixture="login_page")
def open_saucedemo_login_page(
    driver,
    saucedemo_base_url: str,
) -> LoginPage:
    page = LoginPage(driver)
    page.open(saucedemo_base_url)
    return page


@when("I log in with invalid credentials")
def login_with_invalid_credentials(login_page: LoginPage) -> None:
    login_page.login("invalid_user", "invalid_password")


@when("I log in as the standard user", target_fixture="inventory_page")
def login_as_standard_user(
    login_page: LoginPage,
    saucedemo_credentials: tuple[str, str],
) -> InventoryPage:
    login_page.login(*saucedemo_credentials)
    page = InventoryPage(login_page.driver)
    page.wait_until_loaded()
    return page


@when(parsers.parse('I add "{item_name}" to the cart'))
def add_item_to_cart(inventory_page: InventoryPage, item_name: str) -> None:
    inventory_page.add_item_to_cart(item_name)


@when("I open the cart", target_fixture="cart_page")
def open_cart(inventory_page: InventoryPage) -> CartPage:
    return inventory_page.open_cart()


@when("I start checkout", target_fixture="checkout_information_page")
def start_checkout(cart_page: CartPage) -> CheckoutInformationPage:
    return cart_page.checkout()


@when("I submit checkout information", target_fixture="checkout_overview_page")
def submit_checkout_information(
    checkout_information_page: CheckoutInformationPage,
) -> CheckoutOverviewPage:
    return checkout_information_page.submit_information(
        first_name="Avery",
        last_name="Tester",
        postal_code="12345",
    )


@when("I finish the order", target_fixture="checkout_complete_page")
def finish_order(
    checkout_overview_page: CheckoutOverviewPage,
) -> CheckoutCompletePage:
    return checkout_overview_page.finish_order()


@then(parsers.parse('I see the login error "{message}"'))
def verify_login_error(login_page: LoginPage, message: str) -> None:
    assert login_page.get_error_message() == message


@then(parsers.parse('my cart contains "{item_name}"'))
def verify_cart_item(cart_page: CartPage, item_name: str) -> None:
    assert cart_page.contains_item(item_name)


@then(parsers.parse('I see the order confirmation "{message}"'))
def verify_order_confirmation(
    checkout_complete_page: CheckoutCompletePage,
    message: str,
) -> None:
    assert checkout_complete_page.get_confirmation_message() == message
