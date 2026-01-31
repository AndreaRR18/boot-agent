"""
File Writer Function

Provides secure file writing functionality with automatic directory creation for the AI agent.
"""

import os
from google.genai import types

# Function declaration for LLM
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file relative to the working directory, creating parent directories if needed",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory to write to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    """Write content to a file with security validation and automatic directory creation.

    This function provides secure file writing with path traversal protection
    and automatically creates parent directories as needed.

    Args:
        working_directory: The base working directory path
        file_path: The target file path relative to working_directory
        content: The content to write to the file

    Returns:
        str: Success message or error message

    Returns format:
        For success: Success message with character count
        For error: Single line string starting with "Error:"

    Example:
        >>> write_file("calculator", "test.txt", "Hello World")
        'Successfully wrote to "test.txt" (11 characters written)'

    Security:
        - Uses os.path.commonpath() to prevent directory traversal attacks
        - Validates that target file is within working directory
        - Prevents writing to existing directories
        - Creates parent directories only within permitted working directory
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Construct and normalize the target file path
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Validate that the target file is within the working directory
        # Using os.path.commonpath() for secure path validation
        common_path = os.path.commonpath([working_dir_abs, target_path])
        if common_path != working_dir_abs:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # Check if the target path is an existing directory
        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Create parent directories if they don't exist
        parent_dir = os.path.dirname(target_path)
        if parent_dir:  # Only try to create if there is a parent directory
            os.makedirs(parent_dir, exist_ok=True)

        # Write the content to the file
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"
