# Boot Agent

A Python-based CLI chatbot that integrates with Google's GenAI API, featuring function calling capabilities for file operations and code execution.

## Overview

Boot Agent is a versatile command-line tool that demonstrates:

- **AI Function Calling**: Integration with Google's GenAI API for intelligent responses
- **File System Operations**: Secure file reading, writing, and directory listing
- **Code Execution**: Safe Python script execution with sandboxing
- **Calculator Example**: A simple expression evaluator demonstrating the system's capabilities

## Features

### Core Functionality

- **Natural Language Processing**: Understands and responds to user prompts intelligently
- **Function Calling Architecture**: Modular design with pluggable function tools
- **Secure File Operations**: Path validation to prevent directory traversal attacks
- **Multi-step Reasoning**: Can perform complex tasks through iterative function calls

### Available Tools

1. **`get_files_info`**: List files in directories with metadata
2. **`get_file_content`**: Read file contents with character limits
3. **`write_file`**: Write content to files with directory creation
4. **`run_python_file`**: Execute Python scripts with argument support

## Installation

### Prerequisites

- Python 3.10+
- Google GenAI API key
- Git

### Setup

```bash
# Clone the repository
git clone https://github.com/your-repo/boot-agent.git
cd boot-agent

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Add your Google GenAI API key to .env
```

### Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_google_genai_api_key_here
```

## Usage

### Basic Usage

```bash
# Run the chatbot with a prompt
python main.py "How does the calculator work?"

# Enable verbose output for debugging
python main.py "List files in pkg directory" --verbose
```

### Example Commands

```bash
# File operations
python main.py "List files in the current directory"
python main.py "Read the contents of main.py"
python main.py "Write 'hello world' to test.txt"

# Code execution
python main.py "Run the calculator tests"
python main.py "Execute main.py with arguments 3 + 5"

# Calculator-specific
python main.py "Fix the bug with 3 + 7 * 2"
python main.py "Explain how the calculator renders output"
```

## Project Structure

```
boot-agent/
├── calculator/                  # Example calculator application
│   ├── main.py                 # Calculator CLI entry point
│   ├── tests.py                # Calculator unit tests
│   ├── pkg/                    # Calculator package
│   │   ├── calculator.py       # Expression evaluation logic
│   │   ├── render.py           # Output formatting
│   │   └── morelorem.txt       # Sample file
│   └── lorem.txt               # Sample file
├── functions/                  # Core function implementations
│   ├── get_files_info.py       # Directory listing function
│   ├── get_file_content.py     # File reading function
│   ├── write_file.py           # File writing function
│   └── run_python_file.py     # Python execution function
├── call_function.py            # Function calling dispatcher
├── config.py                  # Configuration constants
├── main.py                    # Main CLI application
├── pyproject.toml             # Project configuration
├── README.md                  # Project documentation
└── tests/                     # Test files
    ├── test_get_files_info.py  # Directory function tests
    ├── test_get_file_content.py # File reading tests
    ├── test_write_file.py      # File writing tests
    └── test_run_python_file.py # Python execution tests
```

## Calculator Example

The calculator is a simple expression evaluator that demonstrates the system's capabilities:

### Features

- Basic arithmetic operations (+, -, *, /)
- Operator precedence handling
- Error handling for invalid expressions
- JSON output formatting

### Usage

```bash
# Run calculator with expression
python calculator/main.py "3 + 5 * 2"

# Expected output:
{
  "expression": "3 + 5 * 2",
  "result": 13
}

# Run calculator tests
python calculator/tests.py
```

## Development

### Running Tests

```bash
# Run all tests
python -m unittest discover

# Run specific test module
python -m unittest calculator.tests

# Run individual test files
python test_get_files_info.py
python test_get_file_content.py
python test_write_file.py
python test_run_python_file.py
```

### Adding New Functions

To add a new function:

1. Create a new file in the `functions/` directory
2. Define the function schema using `types.FunctionDeclaration`
3. Implement the function logic with proper error handling
4. Add the function to `call_function.py`
5. Create tests for the new function

### Code Style

- Follow PEP 8 guidelines
- Use Google-style docstrings
- Modern Python 3.10+ type hints
- Consistent naming conventions
- Comprehensive error handling

## Architecture

### Main Components

1. **CLI Interface** (`main.py`): Handles user input and output
2. **Function Dispatcher** (`call_function.py`): Routes function calls to implementations
3. **Function Tools** (`functions/`): Individual function implementations
4. **Calculator Example** (`calculator/`): Demonstrates system capabilities

### Function Calling Flow

1. User provides prompt via CLI
2. System analyzes prompt and determines required functions
3. Function calls are dispatched to appropriate implementations
4. Results are collected and formatted
5. Final response is returned to user

## Security

### Path Validation

All file operations include security checks:

- **Directory Traversal Prevention**: Uses `os.path.commonpath()` to validate paths
- **Working Directory Restriction**: Functions can only access files within specified working directories
- **File Type Validation**: Ensures only regular files are accessed

### Error Handling

- Specific exception handling for different error types
- Graceful degradation with informative error messages
- Timeout handling for subprocess operations

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch
3. Implement your changes with tests
4. Ensure all tests pass
5. Submit a pull request

### Contribution Areas

- Additional function tools
- Improved error handling
- Performance optimizations
- Enhanced documentation
- New example applications

## License

[MIT License](LICENSE)

## Support

For issues, questions, or suggestions:

- Open an issue on GitHub
- Check the documentation
- Review example usage patterns

## Roadmap

### Future Enhancements

- [ ] Async function support
- [ ] Additional file operation tools
- [ ] Enhanced error recovery
- [ ] More example applications
- [ ] Web interface option
- [ ] Plugin architecture for functions

## Acknowledgements

- Google GenAI for the underlying AI capabilities
- Python community for excellent libraries and tools
- Contributors who help improve this project

---

© 2023 Boot Agent. All rights reserved.