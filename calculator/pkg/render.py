"""
JSON Output Formatting

Utilities for formatting calculator results as JSON strings.
"""

import json


def format_json_output(expression: str, result: float, indent: int = 2) -> str:
    """Format calculator result as a JSON string.

    Args:
        expression: The original mathematical expression
        result: The result of the evaluation
        indent: Number of spaces for JSON indentation (default: 2)

    Returns:
        Formatted JSON string containing expression and result

    Example:
        >>> format_json_output("3 + 5", 8)
        '{\n  "expression": "3 + 5",\n  "result": 8\n}'
    """
    if isinstance(result, float) and result.is_integer():
        result_to_dump = int(result)
    else:
        result_to_dump = result

    output_data = {
        "expression": expression,
        "result": result_to_dump,
    }
    return json.dumps(output_data, indent=indent)
