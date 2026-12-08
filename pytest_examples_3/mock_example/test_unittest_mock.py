import unittest
import allure
import requests

from unittest.mock import patch
from api_service import get_user, get_user_name


@allure.feature("API Mock with Unittest")
class TestUnittestMock(unittest.TestCase):

    @allure.title("Get user successfully")
    @patch("api_service.requests.get")
    def test_get_user(self, mock_get):
        mock_get.return_value.json.return_value = {
            "id": 2,
            "name": "Jane Doe"
        }

        result = get_user(2)

        self.assertEqual(result["id"], 2)
        self.assertEqual(result["name"], "Jane Doe")

        mock_get.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/users/2",
            timeout=5
        )

        mock_get.return_value.raise_for_status.assert_called_once()

    @allure.title("Get user name")
    @patch("api_service.get_user")
    def test_get_user_name(self, mock_user):
        mock_user.return_value = {
            "id": 2,
            "name": "Jane Doe"
        }

        self.assertEqual(
            get_user_name(2),
            "Jane Doe"
        )

    @allure.title("API timeout")
    @patch("api_service.requests.get")
    def test_api_timeout(self, mock_get):
        mock_get.side_effect = requests.exceptions.Timeout

        with self.assertRaises(requests.exceptions.Timeout):
            get_user(2)


if __name__ == "__main__":
    unittest.main()