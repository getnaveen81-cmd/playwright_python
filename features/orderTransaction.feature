Feature: Order Transaction
    Tests related to order Transactions

  Scenario Outline: Verify order success message shown in details page
    Given place the order with <username> and <password>
    And the user is on the landing page
    When user login to portal with <username> and <password>
    And navigate to orders page
    And select orderId
    Then order message is successfully displayed
    Examples:
      | username          | password |
      | user321@gmail.com | User@321 |

