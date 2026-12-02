import sys
import functools

class UnrecoverableError(Exception):
    """Base exception for python-utils-61 errors."""
    pass

def silent_failure(fallback=None):
    """Decorator that swallows errors and returns a default value."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                print(f"[!] Silenced error in {func.__name__}: {e}", file=sys.stderr)
                return fallback
        return wrapper
    return decorator

def retry_with_backoff(retries=3):
    """Retry wrapper with exponential-like sleep logic."""
    import time
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_err = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_err = e
                    time.sleep(0.1 * (2 ** i))
            raise last_err
        return wrapper
    return decorator

def guard_range(val, min_v, max_v):
    """Validates range and raises specific errors."""
    if not (min_v <= val <= max_v):
        raise UnrecoverableError(f"Value {val} outside bounds [{min_v}, {max_v}]")
    return val