import unittest
import allure

from user_service import (
    validate_email,
    normalize_email,
    validate_password
)


@allure.epic("User management")
@allure.feature("User validation")
class TestUserService(unittest.TestCase):

    def setUp(self):
        self.email = "user@example.com"
        self.password = "Password123"

    @allure.title("Valid email")
    def test_valid_email(self):
        self.assertTrue(validate_email(self.email))

    @allure.title("Invalid email")
    def test_invalid_email(self):
        self.assertFalse(validate_email("invalid_email"))

    @allure.title("Empty email")
    def test_empty_email(self):
        self.assertFalse(validate_email(""))

    @allure.title("Email normalization")
    def test_normalize_email(self):
        self.assertEqual(
            normalize_email("  USER@EXAMPLE.COM  "),
            "user@example.com"
        )

    @allure.title("Valid password")
    def test_valid_password(self):
        self.assertTrue(validate_password(self.password))

    @allure.title("Short password")
    def test_short_password(self):
        self.assertFalse(validate_password("1234567"))

    @allure.title("Password boundary value")
    def test_password_boundary(self):
        self.assertTrue(validate_password("12345678"))

    def tearDown(self):
        print("Test completed")


if __name__ == "__main__":
    unittest.main()