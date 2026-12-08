Feature: User authentication

  Scenario: Successful login
    Given a registered user
    When the user enters valid credentials
    Then the login should be successful

  Scenario: Login with invalid password
    Given a registered user
    When the user enters an invalid password
    Then the login should be rejected

  Scenario: Login with empty credentials
    Given a registered user
    When the user enters empty credentials
    Then the login should be rejected