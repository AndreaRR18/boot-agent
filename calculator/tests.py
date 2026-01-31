"""
Calculator Unit Tests

Comprehensive test suite for the calculator expression evaluator.
Tests cover basic operations, operator precedence, error handling, and edge cases.
"""

import unittest
from pkg.calculator import Calculator


class TestCalculator(unittest.TestCase):
    """Test suite for the Calculator class."""

    def setUp(self) -> None:
        """Set up test fixtures."""
        self.calculator = Calculator()

    def test_addition(self) -> None:
        """Test basic addition operation."""
        result = self.calculator.evaluate("3 + 5")
        self.assertEqual(result, 8)

    def test_subtraction(self) -> None:
        """Test basic subtraction operation."""
        result = self.calculator.evaluate("10 - 4")
        self.assertEqual(result, 6)

    def test_multiplication(self) -> None:
        """Test basic multiplication operation."""
        result = self.calculator.evaluate("3 * 4")
        self.assertEqual(result, 12)

    def test_division(self) -> None:
        """Test basic division operation."""
        result = self.calculator.evaluate("10 / 2")
        self.assertEqual(result, 5)

    def test_operator_precedence_multiplication_over_addition(self) -> None:
        """Test that multiplication has higher precedence than addition."""
        result = self.calculator.evaluate("3 + 7 * 2")
        self.assertEqual(result, 17)  # Should be 3 + (7 * 2) = 17, not (3 + 7) * 2 = 20

    def test_nested_expression(self) -> None:
        """Test expression with multiple operations and precedence."""
        result = self.calculator.evaluate("3 * 4 + 5")
        self.assertEqual(result, 17)

    def test_complex_expression(self) -> None:
        """Test complex expression with multiple operations."""
        result = self.calculator.evaluate("2 * 3 - 8 / 2 + 5")
        self.assertEqual(result, 7)

    def test_empty_expression(self) -> None:
        """Test handling of empty expression."""
        result = self.calculator.evaluate("")
        self.assertIsNone(result)

    def test_whitespace_only_expression(self) -> None:
        """Test handling of whitespace-only expression."""
        result = self.calculator.evaluate("   ")
        self.assertIsNone(result)

    def test_invalid_operator(self) -> None:
        """Test handling of invalid operator."""
        with self.assertRaises(ValueError):
            self.calculator.evaluate("$ 3 5")

    def test_not_enough_operands(self) -> None:
        """Test handling of expression with insufficient operands."""
        with self.assertRaises(ValueError):
            self.calculator.evaluate("+ 3")

    def test_division_by_zero(self) -> None:
        """Test handling of division by zero."""
        with self.assertRaises(ZeroDivisionError):
            self.calculator.evaluate("5 / 0")

    def test_floating_point_operations(self) -> None:
        """Test operations with floating point numbers."""
        result = self.calculator.evaluate("3.5 + 2.1")
        self.assertIsNotNone(result, "Floating point operation should not return None")
        self.assertEqual(result, 5.6)

    def test_mixed_operations_precedence(self) -> None:
        """Test mixed operations with proper precedence."""
        result = self.calculator.evaluate("10 - 3 * 2 + 5")
        self.assertEqual(result, 9)  # 10 - (3 * 2) + 5 = 10 - 6 + 5 = 9

    def test_associativity(self) -> None:
        """Test left-to-right associativity for operators with same precedence."""
        result = self.calculator.evaluate("10 - 3 - 2")
        self.assertEqual(result, 5)  # (10 - 3) - 2 = 7 - 2 = 5


if __name__ == "__main__":
    unittest.main()
