import sys
from typing import Any, Callable, TypeVar, ParamSpec
from functools import wraps

T = TypeVar('T')
P = ParamSpec('P')

class DataValidationError(Exception):
    """Exception raised for erroneous input data types or ranges."""
    pass

def validate_input(schema: dict[str, type]):
    def decorator(func: Callable[P, T]) -> Callable[P, T]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> T:
            for key, expected_type in schema.items():
                val = kwargs.get(key)
                if val is not None and not isinstance(val, expected_type):
                    raise DataValidationError(f"Field {key} expected {expected_type}, got {type(val)}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

def process_loop(data_stream: list[dict[str, Any]], logic: Callable):
    """Main processing loop with runtime type-check validation."""
    for entry in data_stream:
        try:
            if not isinstance(entry, dict):
                raise ValueError("Stream element must be dictionary")
            logic(**entry)
        except DataValidationError as e:
            print(f"Skipping invalid entry: {e}", file=sys.stderr)
        except Exception as e:
            print(f"Critical processing failure: {e}", file=sys.stderr)
            break