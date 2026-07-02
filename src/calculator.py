"""Mathematical operations module."""

import math
from typing import List, Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Add two numbers."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Subtract b from a."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Multiply two numbers."""
    return a * b


def divide(a: Number, b: Number) -> float:
    """Divide a by b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base: Number, exponent: Number) -> Number:
    """Raise base to the power of exponent."""
    try:
        result = base**exponent
    except OverflowError as e:
        raise OverflowError(f"Result of {base}**{exponent} is too large to represent") from e
    if isinstance(result, float) and (math.isinf(result) or math.isnan(result)):
        raise OverflowError(f"Result of {base}**{exponent} is too large to represent")
    return result


def sqrt(n: Number) -> float:
    """Return the square root of n. Raises ValueError if n is negative."""
    if n < 0:
        raise ValueError("Cannot compute square root of a negative number")
    return math.sqrt(n)


def factorial(n: int) -> int:
    """Return the factorial of n. Raises ValueError if n is negative."""
    if not isinstance(n, int):
        raise TypeError("Factorial is only defined for integers")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 1
    return n * factorial(n - 1)


def mean(numbers: List[Number]) -> float:
    """Return the arithmetic mean of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot compute mean of an empty list")
    return sum(numbers) / len(numbers)


def median(numbers: List[Number]) -> float:
    """Return the median of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot compute median of an empty list")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("gcd requires integer arguments")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of a and b."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("lcm requires integer arguments")
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)
