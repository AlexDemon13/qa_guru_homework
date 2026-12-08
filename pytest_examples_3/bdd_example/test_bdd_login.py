import allure
from pytest_bdd import scenarios, given, when, then

from auth_service import login


scenarios("features/login.feature")


@given("a registered user", target_fixture="user")
def registered_user():
    return {
        "email": "user@example.com",
        "password": "Password123"
    }


@when(
    "the user enters valid credentials",
    target_fixture="result"
)
@allure.step("Enter valid credentials")
def valid_credentials(user):
    return login(user["email"], user["password"])


@when(
    "the user enters an invalid password",
    target_fixture="result"
)
@allure.step("Enter invalid password")
def invalid_password(user):
    return login(user["email"], "wrong_password")


@when(
    "the user enters empty credentials",
    target_fixture="result"
)
@allure.step("Enter empty credentials")
def empty_credentials():
    return login("", "")


@then("the login should be successful")
@allure.step("Verify successful login")
def successful_login(result):
    assert result is True


@then("the login should be rejected")
@allure.step("Verify rejected login")
def rejected_login(result):
    assert result is False