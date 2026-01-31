"""
Python File Execution Function

Provides secure Python script execution with timeout handling for the AI agent.
"""

import os
import subprocess
from google.genai import types

# Function declaration for LLM
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file relative to the working directory with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file path relative to the working directory to execute",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of arguments to pass to the Python script",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    """Run a Python file using subprocess with security validation and timeout handling.

    This function provides secure Python script execution with path traversal protection
    and enforces a 30-second timeout to prevent hanging processes.

    Args:
        working_directory: The base working directory path
        file_path: The target Python file path relative to working_directory
        args: Optional list of arguments to pass to the Python script

    Returns:
        str: Execution results or error message

    Returns format:
        For success: Multi-line string with stdout/stderr and return code (if non-zero)
        For error: Single line string starting with "Error:"

    Example:
        >>> run_python_file("calculator", "main.py", ["3 + 5"])
        'STDOUT:\n{"expression": "3 + 5", "result": 8}\n'

    Security:
        - Uses os.path.commonpath() to prevent directory traversal attacks
        - Validates that target file is within working directory
        - Checks that file exists, is regular file, and has .py extension
        - Enforces 30-second timeout for subprocess execution
        - Runs subprocess in the working directory context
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
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check if the file exists and is a regular file
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        # Check if the file is a Python file
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        # Build the command to run
        command = ["python", target_path]

        # Add any additional arguments
        if args:
            command.extend(args)

        # Run the subprocess
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        # Build the output string
        output_lines = []

        # Add return code information if non-zero
        if result.returncode != 0:
            output_lines.append(f"Process exited with code {result.returncode}")

        # Add stdout if present
        if result.stdout:
            output_lines.append(f"STDOUT:\n{result.stdout}")

        # Add stderr if present
        if result.stderr:
            output_lines.append(f"STDERR:\n{result.stderr}")

        # Add message if no output
        if not result.stdout and not result.stderr:
            output_lines.append("No output produced")

        return "\n".join(output_lines)

    except subprocess.TimeoutExpired:
        return "Error: executing Python file: process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"
