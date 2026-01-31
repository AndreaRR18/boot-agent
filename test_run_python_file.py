#!/usr/bin/env python3

"""
Unit tests for run_python_file function.

Tests cover Python script execution, argument passing, and security validation.
"""

import unittest
from functions.run_python_file import run_python_file


class TestRunPythonFile(unittest.TestCase):
    """Test suite for run_python_file function."""

    def test_run_main_without_arguments(self) -> None:
        """Test running main.py without arguments (should show usage)."""
        result = run_python_file("calculator", "main.py")

        # Should not start with "Error:" for valid Python file
        self.assertFalse(result.startswith("Error:"))

        # Should contain usage information
        self.assertIn("Usage:", result)
        self.assertIn("Calculator App", result)

    def test_run_main_with_arguments(self) -> None:
        """Test running main.py with arguments (should calculate expression)."""
        result = run_python_file("calculator", "main.py", ["3 + 5"])

        # Should not start with "Error:" for valid execution
        self.assertFalse(result.startswith("Error:"))

        # Should contain JSON output with result
        self.assertIn("STDOUT:", result)
        self.assertIn('"result": 8', result)

    def test_run_tests(self) -> None:
        """Test running tests.py (should execute calculator tests)."""
        result = run_python_file("calculator", "tests.py")

        # Should not start with "Error:" for valid test execution
        self.assertFalse(result.startswith("Error:"))

        # Should contain test execution output (tests run via stderr)
        self.assertIn("STDERR:", result)
        self.assertIn("OK", result)

    def test_outside_directory_security(self) -> None:
        """Test security validation prevents running ../main.py."""
        result = run_python_file("calculator", "../main.py")

        # Should return error for file outside working directory
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("outside the permitted working directory", result)

    def test_nonexistent_file(self) -> None:
        """Test handling of nonexistent file."""
        result = run_python_file("calculator", "nonexistent.py")

        # Should return error for nonexistent file
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("does not exist", result)

    def test_non_python_file(self) -> None:
        """Test handling when trying to run non-Python file."""
        result = run_python_file("calculator", "lorem.txt")

        # Should return error for non-Python file
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("is not a Python file", result)

    def test_complex_expression(self) -> None:
        """Test running complex mathematical expression."""
        result = run_python_file("calculator", "main.py", ["2 * 3 + 4 * 5"])

        # Should not start with "Error:" for valid execution
        self.assertFalse(result.startswith("Error:"))

        # Should calculate correct result with proper precedence: 2*3 + 4*5 = 6 + 20 = 26
        self.assertIn('"result": 26', result)


if __name__ == "__main__":
    unittest.main()
