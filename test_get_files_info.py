#!/usr/bin/env python3

"""
Unit tests for get_files_info function.

Tests cover normal directory listing, subdirectory access, and security validation.
"""

import unittest
from functions.get_files_info import get_files_info


class TestGetFilesInfo(unittest.TestCase):
    """Test suite for get_files_info function."""
    
    def test_current_directory(self) -> None:
        """Test listing files in current directory."""
        result = get_files_info("calculator", ".")
        
        # Should not start with "Error:" for valid directory
        self.assertFalse(result.startswith("Error:"))
        
        # Should contain at least some file information
        lines = result.split('\n')
        self.assertGreater(len(lines), 0)
        
        # Each line should contain file info in expected format
        for line in lines:
            if line.strip():  # Skip empty lines
                self.assertTrue(line.startswith("-"))
                self.assertIn("file_size=", line)
                self.assertIn("is_dir=", line)

    def test_pkg_subdirectory(self) -> None:
        """Test listing files in pkg subdirectory."""
        result = get_files_info("calculator", "pkg")
        
        # Should not start with "Error:" for valid subdirectory
        self.assertFalse(result.startswith("Error:"))
        
        # Should contain calculator.py file
        self.assertIn("calculator.py", result)

    def test_outside_directory_security(self) -> None:
        """Test security validation prevents access to /bin directory."""
        result = get_files_info("calculator", "/bin")
        
        # Should return error for directory outside working directory
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("outside the permitted working directory", result)

    def test_parent_directory_security(self) -> None:
        """Test security validation prevents access to parent directory."""
        result = get_files_info("calculator", "../")
        
        # Should return error for parent directory access
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("outside the permitted working directory", result)

    def test_nonexistent_directory(self) -> None:
        """Test handling of nonexistent directory."""
        result = get_files_info("calculator", "nonexistent")
        
        # Should return error for nonexistent directory
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("does not exist", result)

    def test_file_not_directory(self) -> None:
        """Test handling when path is a file, not directory."""
        result = get_files_info("calculator", "main.py")
        
        # Should return error when path is not a directory
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("is not a directory", result)


if __name__ == "__main__":
    unittest.main()