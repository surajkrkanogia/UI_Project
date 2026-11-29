Feature: SauceDemo shopping
  Customers can log in, manage a cart, and complete an order.

  Background:
    Given I am on the SauceDemo login page

  Scenario: Reject invalid login credentials
    When I log in with invalid credentials
    Then I see the invalid login error

  Scenario: Add a product to the cart
    When I log in as the standard user
    And I add the backpack to the cart
    And I open the cart
    Then the cart contains the backpack

  Scenario: Complete a purchase
    When I log in as the standard user
    And I add the backpack to the cart
    And I open the cart
    And I start checkout
    And I submit checkout information
    And I finish the order
    Then I see the successful order confirmation
