import pytest
import allure

from calculator import add, subtract, multiply, divide


@allure.feature("Calculator")
class TestCalculator:

    @allure.title("Addition")
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (2, 3, 5),
            (-2, 3, 1),
            (0, 0, 0),
        ]
    )
    def test_add(self, a, b, expected):
        assert add(a, b) == expected

    @allure.title("Subtraction")
    def test_subtract(self):
        assert subtract(10, 4) == 6

    @allure.title("Multiplication")
    def test_multiply(self):
        assert multiply(3, 4) == 12

    @allure.title("Division")
    def test_divide(self):
        assert divide(10, 2) == 5

    @allure.title("Division by zero")
    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Division by zero"):
            divide(10, 0)