import pytest
from math_utils import generate_fibonacci, factorial


class TestGenerateFibonacci:
    def test_fibonacci_zero(self):
        """Edge case: generate 0 Fibonacci numbers."""
        assert generate_fibonacci(0) == []

    def test_fibonacci_one(self):
        """Edge case: generate 1 Fibonacci number."""
        assert generate_fibonacci(1) == [0]

    def test_fibonacci_two(self):
        """Edge case: generate 2 Fibonacci numbers."""
        assert generate_fibonacci(2) == [0, 1]

    def test_fibonacci_five(self):
        """Valid input: generate first 5 Fibonacci numbers."""
        assert generate_fibonacci(5) == [0, 1, 1, 2, 3]

    def test_fibonacci_ten(self):
        """Valid input: generate first 10 Fibonacci numbers."""
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        assert generate_fibonacci(10) == expected

    def test_fibonacci_large_n(self):
        """Valid input: generate large sequence."""
        result = generate_fibonacci(15)
        assert len(result) == 15
        assert result[0] == 0
        assert result[1] == 1
        assert result[-1] == 377  # 15th Fibonacci number

    def test_fibonacci_negative_raises_error(self):
        """Invalid input: negative number should raise ValueError."""
        with pytest.raises(ValueError, match="Input must be a non-negative integer"):
            generate_fibonacci(-1)

    def test_fibonacci_negative_large_raises_error(self):
        """Invalid input: large negative number should raise ValueError."""
        with pytest.raises(ValueError, match="Input must be a non-negative integer"):
            generate_fibonacci(-10)

    def test_fibonacci_sequence_validity(self):
        """Valid input: verify Fibonacci property (each number is sum of previous two)."""
        result = generate_fibonacci(10)
        for i in range(2, len(result)):
            assert result[i] == result[i-1] + result[i-2]


class TestFactorial:
    def test_factorial_zero(self):
        """Edge case: factorial of 0 is 1."""
        assert factorial(0) == 1

    def test_factorial_one(self):
        """Edge case: factorial of 1 is 1."""
        assert factorial(1) == 1

    def test_factorial_two(self):
        """Valid input: factorial of 2."""
        assert factorial(2) == 2

    def test_factorial_three(self):
        """Valid input: factorial of 3."""
        assert factorial(3) == 6

    def test_factorial_five(self):
        """Valid input: factorial of 5."""
        assert factorial(5) == 120

    def test_factorial_ten(self):
        """Valid input: factorial of 10."""
        assert factorial(10) == 3628800

    def test_factorial_large_number(self):
        """Valid input: factorial of large number."""
        result = factorial(15)
        assert result == 1307674368000

    def test_factorial_negative_one_raises_error(self):
        """Invalid input: negative number should raise ValueError."""
        with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
            factorial(-1)

    def test_factorial_negative_five_raises_error(self):
        """Invalid input: large negative number should raise ValueError."""
        with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
            factorial(-5)

    def test_factorial_negative_hundred_raises_error(self):
        """Invalid input: very large negative number should raise ValueError."""
        with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
            factorial(-100)

    def test_factorial_sequential_property(self):
        """Valid input: verify factorial sequential property n! = n * (n-1)!"""
        for n in range(1, 8):
            assert factorial(n) == n * factorial(n - 1)
