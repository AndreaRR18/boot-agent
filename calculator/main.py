"""
Calculator CLI Application

A simple command-line calculator that evaluates mathematical expressions
and outputs results in JSON format.
"""

import sys

from pkg.calculator import Calculator
from pkg.render import format_json_output


def addit(a: float, b: float) -> float:
    """Add two numbers together.

    Args:
        a: First number to add
        b: Second number to add

    Returns:
        The sum of a and b
    """
    return a + b


def main() -> None:
    """Main entry point for the calculator CLI application.

    Parses command line arguments, evaluates the mathematical expression,
    and prints the result in JSON format.

    Usage:
        python main.py "<expression>"

    Example:
        python main.py "3 + 5 * 2"
    """
    calculator = Calculator()

    if len(sys.argv) <= 1:
        print("Calculator App")
        print('Usage: python main.py "<expression>"')
        print('Example: python main.py "3 + 5"')
        return

    expression = " ".join(sys.argv[1:])
    try:
        result = calculator.evaluate(expression)
        if result is not None:
            to_print = format_json_output(expression, result)
            print(to_print)
        else:
            print("Error: Expression is empty or contains only whitespace.")
    except ValueError as e:
        print(f"Error: Invalid expression - {e}")
        sys.exit(1)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed")
        sys.exit(1)
    except Exception as e:
        print(f"Error: Unexpected error - {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
