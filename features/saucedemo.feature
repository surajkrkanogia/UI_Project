Feature: SauceDemo shopping
  Customers can log in, manage a cart, and complete an order.

  Background:
    Given I am on the SauceDemo login page

  Scenario: Reject invalid login credentials
    When I log in with invalid credentials
    Then I see the login error "Epic sadface: Username and password do not match any user in this service"

  Scenario: Add a product to the cart
    When I log in as the standard user
    And I add "Sauce Labs Backpack" to the cart
    And I open the cart
    Then my cart contains "Sauce Labs Backpack"

  Scenario: Complete a purchase
    When I log in as the standard user
    And I add "Sauce Labs Backpack" to the cart
    And I open the cart
    And I start checkout
    And I submit checkout information
    And I finish the order
    Then I see the order confirmation "Thank you for your order!"
