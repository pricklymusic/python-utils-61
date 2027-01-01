# python-utils-61

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/Developer/python-utils-61/graphs/commit-activity)

`python-utils-61` is a robust collection of lightweight, production-ready Python helper functions designed to streamline daily development tasks. It eliminates boilerplate code by offering optimized, well-tested solutions for common data manipulation and file-handling operations.

## Features

- **Advanced Dictionary Flattening**: Easily convert deeply nested JSON or dictionary structures into flat key-value pairs with customizable separator characters.
- **Concurrent File Processor**: Thread-pool enabled batch processing utility for reading, writing, and transforming large sets of text or CSV files efficiently.
- **Secure Config Manager**: Environment variable parser with built-in type casting, fallback defaults, and strict validation against schema definitions.
- **Robust Retry Decorator**: Configurable exponential backoff decorator designed to handle flaky network requests and transient database failures gracefully.

## Installation

Install the package directly from GitHub using pip:

```bash
pip install git+https://github.com/Developer/python-utils-61.git
```

Or add it to your `requirements.txt`:

```text
git+https://github.com/Developer/python-utils-61.git#egg=python-utils-61
```

## Basic Usage

Here is a quick example demonstrating how to flatten a nested dictionary and use the retry decorator:

```python
from utils_61 import flatten_dict, retry

# 1. Flatten a nested JSON-like structure
nested_data = {
    "user": {
        "id": 1042,
        "profile": {
            "name": "Jane Doe",
            "active": True
        }
    }
}

flat_data = flatten_dict(nested_data, separator=".")
print(flat_data)
# Output: {'user.id': 1042, 'user.profile.name': 'Jane Doe', 'user.profile.active': True}


# 2. Apply retry logic to an unstable operation
@retry(retries=3, delay=1, exceptions=(ConnectionError,))
pings = 0
def unstable_network_call():
    global pings
    pings += 1
    if pings < 3:
        raise ConnectionError("Network timeout")
    return "Success!"

result = unstable_network_call()
print(result)
# Output: Success!
```

## License

This project is licensed under the terms of the [MIT License](LICENSE).