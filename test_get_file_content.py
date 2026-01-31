#!/usr/bin/env python3

"""
Unit tests for get_file_content function.

Tests cover file reading, truncation, and security validation.
"""

import unittest
from functions.get_file_content import get_file_content


class TestGetFileContent(unittest.TestCase):
    """Test suite for get_file_content function."""
    
    def test_read_small_file(self) -> None:
        """Test reading a small file (lorem.txt)."""
        result = get_file_content("calculator", "lorem.txt")
        
        # Should not start with "Error:" for valid file
        self.assertFalse(result.startswith("Error:"))
        
        # Should contain some content
        self.assertGreater(len(result), 0)
        
        # Should not be truncated (lorem.txt is small)
        self.assertNotIn("[...File", result)

    def test_read_python_file(self) -> None:
        """Test reading a Python file (main.py)."""
        result = get_file_content("calculator", "main.py")
        
        # Should not start with "Error:" for valid file
        self.assertFalse(result.startswith("Error:"))
        
        # Should contain Python code
        self.assertIn("import", result)
        self.assertIn("def", result)

    def test_read_subdirectory_file(self) -> None:
        """Test reading file from subdirectory (pkg/calculator.py)."""
        result = get_file_content("calculator", "pkg/calculator.py")
        
        # Should not start with "Error:" for valid file
        self.assertFalse(result.startswith("Error:"))
        
        # Should contain calculator class definition
        self.assertIn("class Calculator", result)

    def test_outside_directory_security(self) -> None:
        """Test security validation prevents reading /bin/cat."""
        result = get_file_content("calculator", "/bin/cat")
        
        # Should return error for file outside working directory
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("outside the permitted working directory", result)

    def test_nonexistent_file(self) -> None:
        """Test handling of nonexistent file."""
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        
        # Should return error for nonexistent file
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("File not found", result)

    def test_directory_not_file(self) -> None:
        """Test handling when path is a directory, not file."""
        result = get_file_content("calculator", "pkg")
        
        # Should return error when path is not a regular file
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("File not found or is not a regular file", result)


if __name__ == "__main__":
    unittest.main()