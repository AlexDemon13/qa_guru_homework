import pytest
import allure
import requests

from api_service import get_user, get_user_name


@allure.feature("API Mock with Pytest")
class TestPytestMock:

    @allure.title("Get user successfully")
    def test_get_user(self, mocker):
        mock_get = mocker.patch(
            "api_service.requests.get"
        )

        mock_get.return_value.json.return_value = {
            "id": 1,
            "name": "John Doe"
        }

        result = get_user(1)

        assert result["id"] == 1
        assert result["name"] == "John Doe"

        mock_get.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/users/1",
            timeout=5
        )

        mock_get.return_value.raise_for_status.assert_called_once()

    @allure.title("Get user name")
    def test_get_user_name(self, mocker):
        mocker.patch(
            "api_service.get_user",
            return_value={
                "id": 1,
                "name": "John Doe"
            }
        )

        assert get_user_name(1) == "John Doe"

    @allure.title("API timeout")
    def test_api_timeout(self, mocker):
        mocker.patch(
            "api_service.requests.get",
            side_effect=requests.exceptions.Timeout
        )

        with pytest.raises(requests.exceptions.Timeout):
            get_user(1)