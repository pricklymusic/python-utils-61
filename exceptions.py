class PythonUtilsError(Exception):
    pass

class DataHandlingError(PythonUtilsError):
    def __init__(self, message: str, payload: dict | None = None):
        super().__init__(message)
        self.payload = payload or {}

class ValidationError(PythonUtilsError):
    pass

class ConfigurationError(PythonUtilsError):
    pass

class TransformationError(PythonUtilsError):
    def __init__(self, key: str, reason: str):
        super().__init__(f"Failed to transform key '{key}': {reason}")
        self.key = key
        self.reason = reason

def guard(condition: bool, exception_cls: type[Exception] = PythonUtilsError, message: str = "Guard check failed") -> None:
    if not condition:
        raise exception_cls(message)

def handle_errors(default_return=None):
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except PythonUtilsError:
                raise
            except Exception as e:
                if default_return is not callable:
                    return default_return
                return default_return(e)
        return wrapper
    return decorator
