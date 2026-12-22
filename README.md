![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)
![Build Status](https://img.shields.io/badge/build-passing-green)

# Python Utils 61

`python-utils-61` is a robust, lightweight collection of helper functions and classes designed to accelerate Python application development. It eliminates boilerplate code by providing thoroughly tested utilities for common programming tasks.

## Features

- **Advanced Dict Manipulation**: Deep merge, nested key retrieval using dot notation, and safe JSON serialization for complex objects.
- **Async File I/O**: Non-blocking file reading and writing utilities optimized for high-throughput I/O bound operations.
- **Robust Retry Decorator**: Configurable exponential backoff and jitter for handling transient network failures or database locks.
- **String Slugification**: Fast, Unicode-aware text normalization for generating URL-safe slugs and clean identifiers.

## Installation

Install the package directly from GitHub using pip:

```bash
pip install git+https://github.com/Developer/python-utils-61.git
```

Or add it to your `requirements.txt`:

```text
git+https://github.com/Developer/python-utils-61.git@main#egg=python-utils-61
```

## Basic Usage

Here is a quick example demonstrating the deep dictionary merger and the retry decorator:

```python
from python_utils_61 import deep_merge, retry

# 1. Deep merge nested dictionaries
config_default = {"server": {"host": "localhost", "port": 80, "debug": False}}
config_override = {"server": {"port": 8080, "debug": True}}

merged_config = deep_merge(config_default, config_override)
print(merged_config)
# Output: {'server': {'host': 'localhost', 'port': 8080, 'debug': True}}


# 2. Apply exponential backoff retry logic to unstable functions
@retry(max_attempts=3, delay=1, backoff=2)
def fetch_external_data():
    # Simulate an intermittent network failure
    raise ConnectionError("Service temporarily unavailable")


# fetch_external_data() will retry 3 times before raising the exception
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.