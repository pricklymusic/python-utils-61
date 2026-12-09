# python-utils-61

A comprehensive collection of production-ready Python utility functions designed to streamline daily development tasks. This library focuses on performance, type safety, and minimizing boilerplate code for common data manipulation and file-system operations.

## Features

*   **Robust File Operations:** Simplified wrappers for recursive directory traversal and intelligent file handling with automatic path resolution.
*   **Data Converters:** Optimized helpers for transforming complex JSON payloads into dataclasses or nested dictionary structures.
*   **Performance Decorators:** Built-in tools for easy execution timing and memoization to optimize computationally expensive routines.
*   **String Sanitization:** Comprehensive set of regex-powered cleaners for normalizing input data and handling unicode inconsistencies.

## Installation

Install the package directly via pip:

```bash
pip install python-utils-61
```

Or add it to your `requirements.txt`:

```text
python-utils-61>=1.0.0
```

## Basic Usage

Quickly leverage the utility decorators or file handlers in your project:

```python
from pyutils61.decorators import time_execution
from pyutils61.file_tools import list_files_by_extension

# Measure function performance
@time_execution
def process_data():
    return [x**2 for x in range(1000)]

# Retrieve all .log files in a directory
logs = list_files_by_extension('./logs', 'log')

print(f"Found {len(logs)} log files.")
process_data()
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request or open an issue for feature requests or bug reports. Ensure all new code maintains 100% test coverage using `pytest`.

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the terms of the MIT license.