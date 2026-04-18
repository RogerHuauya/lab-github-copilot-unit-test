import pytest
from Calculadora import add, subtract, multiply, divide, power, factorial


class TestAdd:
    def test_add_positive_numbers(self):
        assert add(5, 3) == 8

    def test_add_negative_numbers(self):
        assert add(-5, -3) == -8

    def test_add_mixed_numbers(self):
        assert add(10, -5) == 5

    def test_add_zero(self):
        assert add(0, 5) == 5

    def test_add_floats(self):
        assert add(3.5, 2.5) == 6.0


class TestSubtract:
    def test_subtract_positive_numbers(self):
        assert subtract(10, 3) == 7

    def test_subtract_negative_numbers(self):
        assert subtract(-5, -3) == -2

    def test_subtract_mixed_numbers(self):
        assert subtract(10, -5) == 15

    def test_subtract_zero(self):
        assert subtract(5, 0) == 5

    def test_subtract_equal_numbers(self):
        assert subtract(5, 5) == 0


class TestMultiply:
    def test_multiply_positive_numbers(self):
        assert multiply(5, 3) == 15

    def test_multiply_negative_numbers(self):
        assert multiply(-5, -3) == 15

    def test_multiply_mixed_signs(self):
        assert multiply(5, -3) == -15

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0

    def test_multiply_floats(self):
        assert multiply(2.5, 4) == 10.0


class TestDivide:
    def test_divide_positive_numbers(self):
        assert divide(10, 2) == 5

    def test_divide_negative_numbers(self):
        assert divide(-10, -2) == 5

    def test_divide_mixed_signs(self):
        assert divide(10, -2) == -5

    def test_divide_by_zero_raises_error(self):
        with pytest.raises(ValueError, match="No se puede dividir entre cero"):
            divide(10, 0)

    def test_divide_zero_by_number(self):
        assert divide(0, 5) == 0

    def test_divide_floats(self):
        assert divide(7.5, 2.5) == 3.0

    def test_divide_result_is_float(self):
        result = divide(5, 2)
        assert result == 2.5


class TestPower:
    def test_power_positive_exponent(self):
        assert power(2, 3) == 8

    def test_power_zero_exponent(self):
        assert power(5, 0) == 1

    def test_power_one_exponent(self):
        assert power(5, 1) == 5

    def test_power_negative_exponent(self):
        result = power(2, -2)
        assert result == 0.25

    def test_power_negative_base(self):
        assert power(-2, 3) == -8

    def test_power_negative_base_even_exponent(self):
        assert power(-2, 2) == 4

    def test_power_zero_base(self):
        assert power(0, 5) == 0

    def test_power_floats(self):
        result = power(2.5, 2)
        assert result == 6.25


class TestFactorial:
    def test_factorial_zero(self):
        assert factorial(0) == 1

    def test_factorial_one(self):
        assert factorial(1) == 1

    def test_factorial_positive_number(self):
        assert factorial(5) == 120

    def test_factorial_small_number(self):
        assert factorial(3) == 6

    def test_factorial_larger_number(self):
        assert factorial(10) == 3628800

    def test_factorial_negative_raises_error(self):
        with pytest.raises(ValueError, match="No existe factorial para negativos"):
            factorial(-1)

    def test_factorial_negative_larger_number_raises_error(self):
        with pytest.raises(ValueError, match="No existe factorial para negativos"):
            factorial(-5)
