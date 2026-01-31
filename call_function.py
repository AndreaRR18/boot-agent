"""
Function Calling Dispatcher

Central dispatcher for AI agent function calls. This module handles the routing
and execution of various tool functions that the AI can call.

Available Functions:
- get_files_info: List files in directories
- get_file_content: Read file contents
- write_file: Write content to files
- run_python_file: Execute Python scripts
"""

from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.write_file import schema_write_file, write_file
from functions.run_python_file import schema_run_python_file, run_python_file
from google.genai import types

from main import MockFunctionCall

# List of available functions for the LLM
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ],
)

# Mapping of function names to actual functions
function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}

def call_function(function_call: MockFunctionCall, verbose: bool = False) -> types.Content:
    """Call one of the available functions and return its result.

    This function serves as the central dispatcher for all AI tool calls.
    It validates the function name, injects the working directory, executes
    the appropriate function, and formats the response for the AI.

    Args:
        function_call: types.FunctionCall object with name and args properties
        verbose: bool to enable verbose output for debugging

    Returns:
        types.Content object with function response in the format expected by the AI

    Raises:
        Exception: If function call result has no parts or invalid structure

    Example:
        >>> function_call = types.FunctionCall(
        ...     name="get_files_info",
        ...     args={"directory": "pkg"}
        ... )
        >>> result = call_function(function_call, verbose=True)
        >>> print(result.parts[0].function_response.response)
        '- calculator.py: file_size=1234 bytes, is_dir=False...'
    """
    # Extract function name, ensuring it's a string
    function_name = function_call.name or ""

    # Print function call information
    if verbose:
        print(f"Calling function: {function_name}({function_call.args})")
    else:
        print(f" - Calling function: {function_name}")

    # Check if function exists in our mapping
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    # Make a shallow copy of args and set working_directory
    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"

    # Call the function with error handling
    try:
        function_result = function_map[function_name](**args)

        # Validate the result structure
        if not function_result:
            raise ValueError("Function call returned empty result")

        if not isinstance(function_result, str):
            raise TypeError(f"Function call returned unexpected type: {type(function_result)}")

    except Exception as e:
        # Return error response in the required format
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Function execution failed: {str(e)}"},
                )
            ],
        )

    # Return the result in the required format
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )
