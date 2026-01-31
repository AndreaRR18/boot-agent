"""
File System Information Function

Provides secure directory listing functionality for the AI agent.
"""

import os
from google.genai import types

# Function declaration for LLM
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_files_info(working_directory: str, directory: str = ".") -> str:
    """Get information about files in a directory with security validation.

    This function provides secure directory listing with path traversal protection.
    It validates that the target directory is within the permitted working directory
    before listing any files.

    Args:
        working_directory: The base working directory path
        directory: The target directory relative to working_directory (default: ".")

    Returns:
        str: Formatted string with file information or error message

    Returns format:
        For success: Multi-line string with file info (name, size, directory status)
        For error: Single line string starting with "Error:"

    Example:
        >>> get_files_info("calculator", "pkg")
        '- calculator.py: file_size=1234 bytes, is_dir=False\n- render.py: file_size=567 bytes, is_dir=False'

    Security:
        - Uses os.path.commonpath() to prevent directory traversal attacks
        - Validates that target directory is within working directory
        - Checks that path exists and is actually a directory
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Construct and normalize the target directory path
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Validate that the target directory is within the working directory
        # Using os.path.commonpath() for secure path validation
        common_path = os.path.commonpath([working_dir_abs, target_dir])
        if common_path != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if the directory exists
        if not os.path.exists(target_dir):
            return f'Error: "{directory}" does not exist'

        # Check if the path is actually a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # Gather file information and build output string
        output_lines = []

        for item_name in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item_name)

            # Get file stats
            stat = os.stat(item_path)
            file_size = stat.st_size
            is_dir = os.path.isdir(item_path)

            output_lines.append(f"- {item_name}: file_size={file_size} bytes, is_dir={is_dir}")

        return "\n".join(output_lines)

    except Exception as e:
        return f"Error: {str(e)}"
