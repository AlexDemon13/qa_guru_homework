import pytest
import allure


@allure.step("Login with email: {email}")
def login(email, password):
    print(f"Login attempt: {email}")

    return (
        email == "user@example.com"
        and password == "Password123"
    )


@allure.epic("User management")
@allure.feature("Authorization")
@allure.story("Successful login")
@allure.title("Login with valid credentials")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
@pytest.mark.positive
def test_successful_login(user):
    with allure.step("Authorize user"):
        result = login(user["email"], user["password"])

    with allure.step("Verify successful authorization"):
        assert result is True


@allure.epic("User management")
@allure.feature("Authorization")
@allure.story("Failed login")
@allure.title("Login with invalid credentials")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.regression
@pytest.mark.negative
@pytest.mark.parametrize(
    "email, password",
    [
        ("wrong@example.com", "Password123"),
        ("user@example.com", "wrong_password"),
        ("", "Password123"),
        ("user@example.com", ""),
        ("", ""),
    ],
    ids=[
        "invalid_email",
        "invalid_password",
        "empty_email",
        "empty_password",
        "empty_credentials",
    ],
)
def test_failed_login(email, password):
    with allure.step("Authorize with invalid credentials"):
        result = login(email, password)

    with allure.step("Verify authorization failure"):
        assert result is False

@allure.title("Login with blocked account")
@allure.description("Test is waiting for account blocking implementation")
@pytest.mark.skip(reason="Account blocking is not implemented")
def test_blocked_account():
    pass


@allure.title("Login with uppercase email")
@allure.description("Email should be case-insensitive")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.xfail(
    reason="Email normalization is not implemented",
    strict=True
)
def test_uppercase_email():
    assert login("USER@example.com", "Password123") is True


@allure.title("Authorization with attached test data")
@allure.tag("authorization", "smoke")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
def test_login_with_attachment(user):
    with allure.step("Attach test data"):
        allure.attach(
            user["email"],
            name="User email",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("Perform authorization"):
        result = login(user["email"], user["password"])

    with allure.step("Verify result"):
        assert result is True

@allure.epic("User management")
@allure.feature("Authorization")
@allure.story("Email validation")
@allure.title("Verify empty email validation")
@allure.description("Authorization must reject an empty email")
@allure.label("owner", "Aleksandr")
@allure.link(
    "https://github.com/AlexDemon13/qa_guru_homework",
    name="Project repository"
)
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.boundary
def test_empty_email_validation():
    allure.dynamic.parameter("email", "")

    with allure.step("Attempt login with empty email"):
        result = login("", "Password123")

    with allure.step("Verify authorization is rejected"):
        assert result is False