import functools
import logging

class UtilityError(Exception):
    """Base exception for the python-utils-61 package."""
    pass

class ConfigurationError(UtilityError):
    """Raised when config validation fails."""
    pass

def silent_fail(default=None):
    """Decorator that swallows exceptions and returns a default."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logging.error(f"Silent failure in {func.__name__}: {e}")
                return default
        return wrapper
    return decorator

def enforce_type(expected_type):
    """Runtime type check decorator for function outputs."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            if not isinstance(result, expected_type):
                raise UtilityError(f"Expected {expected_type}, got {type(result)}")
            return result
        return wrapper
    return decorator

def retry_on_failure(retries=3):
    """Simple retry logic for unstable operations."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_err = None
            for _ in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_err = e
            raise last_err
        return wrapper
    return decorator