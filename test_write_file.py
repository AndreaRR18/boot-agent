#!/usr/bin/env python3

"""
Unit tests for write_file function.

Tests cover file writing, directory creation, and security validation.
"""

import unittest
import os
from functions.write_file import write_file


class TestWriteFile(unittest.TestCase):
    """Test suite for write_file function."""

    def test_overwrite_existing_file(self) -> None:
        """Test overwriting an existing file (lorem.txt)."""
        original_content = "wait, this isn't lorem ipsum"
        result = write_file("calculator", "lorem.txt", original_content)

        # Should return success message
        self.assertTrue(result.startswith("Successfully wrote"))
        self.assertIn("lorem.txt", result)

        # Verify file was actually written
        with open("calculator/lorem.txt", 'r') as f:
            content = f.read()
        self.assertEqual(content, original_content)

    def test_create_new_file_in_subdirectory(self) -> None:
        """Test creating new file in subdirectory (pkg/morelorem.txt)."""
        content = "lorem ipsum dolor sit amet"
        result = write_file("calculator", "pkg/morelorem.txt", content)

        # Should return success message
        self.assertTrue(result.startswith("Successfully wrote"))
        self.assertIn("pkg/morelorem.txt", result)

        # Verify file was actually created and written
        with open("calculator/pkg/morelorem.txt", 'r') as f:
            file_content = f.read()
        self.assertEqual(file_content, content)

    def test_outside_directory_security(self) -> None:
        """Test security validation prevents writing to /tmp/temp.txt."""
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")

        # Should return error for file outside working directory
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("outside the permitted working directory", result)

        # Verify file was not created
        self.assertFalse(os.path.exists("/tmp/temp.txt"))

    def test_write_to_directory(self) -> None:
        """Test handling when trying to write to existing directory."""
        result = write_file("calculator", "pkg", "this should fail")

        # Should return error when trying to write to directory
        self.assertTrue(result.startswith("Error:"))
        self.assertIn("is a directory", result)

    def test_create_nested_directory_structure(self) -> None:
        """Test automatic creation of nested directory structure."""
        content = "test content in nested directory"
        result = write_file("calculator", "new/nested/directory/test.txt", content)

        # Should return success message and create directories
        self.assertTrue(result.startswith("Successfully wrote"))
        self.assertIn("new/nested/directory/test.txt", result)

        # Verify file was actually created in nested structure
        with open("calculator/new/nested/directory/test.txt", 'r') as f:
            file_content = f.read()
        self.assertEqual(file_content, content)

        # Clean up
        import shutil
        shutil.rmtree("calculator/new")


if __name__ == "__main__":
    unittest.main()
