"""
Project Configuration

Central configuration constants and settings for the Boot Agent project.
"""

# Maximum characters to read from a file
# This limit prevents excessively large file reads that could impact performance
# or memory usage when the AI agent reads file contents
MAX_FILE_CHARS: int = 10000
"""
File content character limit.

Default: 10000 characters
Purpose: Prevents memory issues with large files
Effect: Files larger than this limit will be truncated with a warning
"""
