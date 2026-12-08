import pytest
import allure


@pytest.fixture(scope="session", autouse=True)
def test_environment():
    with allure.step("Initialize test environment"):
        print("Environment initialized")

    yield

    with allure.step("Clean up test environment"):
        print("Environment cleaned")


@pytest.fixture(scope="function")
def user():
    with allure.step("Prepare test user"):
        test_user = {
            "email": "user@example.com",
            "password": "Password123"
        }

    yield test_user

    with allure.step("Clean up test user"):
        print("Test user cleaned")