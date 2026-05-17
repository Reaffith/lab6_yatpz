"""Tests for the calculator module."""
import pytest
from src.calculator import add, subtract, multiply, divide, power, is_even, factorial


class TestAdd:
    def test_add_positive(self):
        assert add(2, 3) == 5

    def test_add_negative(self):
        assert add(-1, -2) == -3

    def test_add_zero(self):
        assert add(0, 5) == 5


class TestSubtract:
    def test_subtract_positive(self):
        assert subtract(10, 3) == 7

    def test_subtract_negative(self):
        assert subtract(-5, -2) == -3


class TestMultiply:
    def test_multiply_basic(self):
        assert multiply(3, 4) == 12

    def test_multiply_zero(self):
        assert multiply(5, 0) == 0


class TestDivide:
    def test_divide_basic(self):
        assert divide(10, 2) == 5.0

    def test_divide_by_zero(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)


class TestPower:
    def test_power_basic(self):
        assert power(2, 3) == 8

    def test_power_zero(self):
        assert power(5, 0) == 1


class TestIsEven:
    def test_even_number(self):
        assert is_even(4) is True

    def test_odd_number(self):
        assert is_even(7) is False


class TestFactorial:
    def test_factorial_basic(self):
        assert factorial(5) == 120

    def test_factorial_zero(self):
        assert factorial(0) == 1

    def test_factorial_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)
