"""Tests for the calculator module."""

import pytest

from src.calculator import (
    add,
    divide,
    factorial,
    gcd,
    lcm,
    mean,
    median,
    multiply,
    power,
    sqrt,
    subtract,
)


class TestAdd:
    def test_add_integers(self):
        assert add(2, 3) == 5

    def test_add_floats(self):
        assert add(1.5, 2.5) == 4.0

    def test_add_negative(self):
        assert add(-1, 1) == 0


class TestSubtract:
    def test_subtract_integers(self):
        assert subtract(5, 3) == 2

    def test_subtract_negative_result(self):
        assert subtract(3, 5) == -2


class TestMultiply:
    def test_multiply_integers(self):
        assert multiply(3, 4) == 12

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0


class TestDivide:
    def test_divide_integers(self):
        assert divide(10, 2) == 5.0

    def test_divide_by_zero(self):
        with pytest.raises(ValueError):
            divide(10, 0)


class TestPower:
    def test_power_integer(self):
        assert power(2, 3) == 8

    def test_power_zero_exponent(self):
        assert power(5, 0) == 1

    def test_power_overflow(self):
        with pytest.raises(OverflowError, match="too large"):
            power(10.0, 1000)


class TestSqrt:
    def test_sqrt_positive(self):
        assert sqrt(16) == 4.0

    def test_sqrt_negative(self):
        with pytest.raises(ValueError):
            sqrt(-1)


class TestFactorial:
    def test_factorial_zero(self):
        assert factorial(0) == 1

    def test_factorial_positive(self):
        assert factorial(5) == 120

    def test_factorial_negative(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_factorial_non_integer(self):
        with pytest.raises(TypeError):
            factorial(3.5)


class TestMean:
    def test_mean_integers(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_mean_empty(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_median_odd(self):
        assert median([1, 3, 5]) == 3

    def test_median_even(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_median_empty(self):
        with pytest.raises(ValueError):
            median([])


class TestGcd:
    def test_gcd(self):
        assert gcd(12, 8) == 4

    def test_gcd_coprime(self):
        assert gcd(7, 13) == 1

    def test_gcd_non_integer_raises(self):
        with pytest.raises(TypeError, match="gcd requires integer arguments"):
            gcd(1.5, 3)


class TestLcm:
    def test_lcm(self):
        assert lcm(4, 6) == 12

    def test_lcm_zero(self):
        assert lcm(0, 5) == 0

    def test_lcm_non_integer_raises(self):
        with pytest.raises(TypeError, match="lcm requires integer arguments"):
            lcm(2.5, 5)
