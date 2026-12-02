
from unittest.mock import Mock

import pytest

from text_box_page import TextBoxPage


@pytest.fixture
def mock_driver():
    """Create a mock Selenium WebDriver."""
    return Mock()


@pytest.mark.integration
def test_driver_dependency_injection(mock_driver):
    page = TextBoxPage(mock_driver)

    assert page.driver is mock_driver


@pytest.mark.integration
def test_open_page_with_mock(mock_driver):
    page = TextBoxPage(mock_driver)

    result = page.open()

    mock_driver.get.assert_called_once_with(TextBoxPage.URL)
    assert result is page


@pytest.mark.negative
def test_driver_exception(mock_driver):
    mock_driver.get.side_effect = RuntimeError("Connection failed")

    page = TextBoxPage(mock_driver)

    with pytest.raises(RuntimeError, match="Connection failed"):
        page.open()
