"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""
    git
    push
    origin
    master
    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 15

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # TODO: Implement
        # Arrange
        calc = Calculator()
        a = 6
        b = 3
        expected = 2

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected


class TestExceptions:
    """Tests for exception handling."""

    def test_input_above_maximum(self):
        """Test input greater than 1,000,000."""
        # Arrange
        calc = Calculator()
        a = 1000001
        b = 1

        # Act and Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_input_below_minimum(self):
        """Test input less than -1,000,000."""
        # Arrange
        calc = Calculator()
        a = -1000001
        b = 1

        # Act and Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_divide_by_zero(self):
        """Test division by zero."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 0

        # Act and Assert
        with pytest.raises(ValueError):
            calc.divide(a, b)


class TestMutation:
    """Additional tests for mutation testing."""

    def test_maximum_boundary(self):
        # Arrange
        calc = Calculator()

        # Act and Assert
        assert calc.add(1000000, 0) == 1000000

    def test_minimum_boundary(self):
        calc = Calculator()
        assert calc.add(-1000000, 0) == -1000000

    def test_add_invalid_second_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.add(5, 1000001)

    def test_subtract_invalid_first_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(1000001, 5)

    def test_subtract_invalid_second_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.subtract(5, -1000001)

    def test_multiply_invalid_first_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.multiply(1000001, 5)

    def test_multiply_invalid_second_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.multiply(5, -1000001)

    def test_divide_invalid_first_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.divide(1000001, 5)

    def test_divide_invalid_second_input(self):
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.divide(5, -1000001)

    def test_invalid_input_message(self):
        calc = Calculator()

        with pytest.raises(InvalidInputException) as exc_info:
            calc.add(1000001, 1)

        assert str(exc_info.value) == ("Input value is outside the acceptable range.")

    def test_division_error_message(self):
        calc = Calculator()

        with pytest.raises(ValueError) as exc_info:
            calc.divide(10, 0)

        assert str(exc_info.value) == "Cannot divide by zero"

    def test_divide_by_one(self):
        calc = Calculator()
        assert calc.divide(10, 1) == 10

    def test_divide_fraction(self):
        calc = Calculator()
        assert calc.divide(5, 2) == pytest.approx(2.5)

    def test_divide_negative(self):
        calc = Calculator()
        assert calc.divide(-10, 2) == -5

    def test_divide_zero_numerator(self):
        calc = Calculator()
        assert calc.divide(0, 5) == 0

    def test_divide_negative_denominator(self):
        calc = Calculator()
        assert calc.divide(10, -2) == -5
