class BaseUtilityError(Exception):
    pass

class DataValidationError(BaseUtilityError):
    pass

class ConfigurationMissingError(BaseUtilityError):
    pass

def panic_if(condition, message, exception_cls=BaseUtilityError):
    if condition:
        raise exception_cls(message)

def silent_suppressor(*exceptions):
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exceptions:
                return None
        return wrapper
    return decorator

def retry_or_fail(max_attempts=3):
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_exc = None
            for _ in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
            raise last_exc
        return wrapper
    return decorator

class ExceptionSentinel:
    def __init__(self, default=None):
        self.default = default

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        return True