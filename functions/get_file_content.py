"""
File Content Reader Function

Provides secure file reading functionality with character limits for the AI agent.
"""

import os
from config import MAX_FILE_CHARS
from google.genai import types

# Function declaration for LLM
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of a file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path relative to the working directory to read the contents from",
            ),
        },
    ),
)

def get_file_content(working_directory: str, file_path: str) -> str:
    """Get the contents of a file with security validation and character limits.

    This function provides secure file reading with path traversal protection
    and enforces a maximum character limit to prevent excessively large file reads.

    Args:
        working_directory: The base working directory path
        file_path: The target file path relative to working_directory

    Returns:
        str: File contents or error message

    Returns format:
        For success: File contents as string (may be truncated)
        For error: Single line string starting with "Error:"

    Example:
        >>> get_file_content("calculator", "main.py")
        '# calculator/main.py\n\nimport sys\n...'

    Security:
        - Uses os.path.commonpath() to prevent directory traversal attacks
        - Validates that target file is within working directory
        - Checks that path exists and is a regular file
        - Enforces maximum character limit (config.MAX_FILE_CHARS)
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
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if the file exists and is a regular file
        if not os.path.exists(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read the file contents with character limit
        with open(target_path, 'r', encoding='utf-8') as f:
            content = f.read(MAX_FILE_CHARS)

            # Check if file was truncated
            if f.read(1):  # Try to read one more character
                content += f'[...File "{file_path}" truncated at {MAX_FILE_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {str(e)}"
