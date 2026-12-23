import sys
from typing import Any, Optional

class BaseAppException(Exception):
    """Base exception class for python-utils-61."""
    def __init__(self, message: str, context: Optional[dict] = None):
        super().__init__(message)
        self.context = context or {}

class ConfigurationError(BaseAppException):
    """Raised when config integrity is compromised."""

class ProcessorStateError(BaseAppException):
    """Raised on invalid lifecycle transitions."""

def get_exception_chain() -> list[str]:
    """Extract traceback summary for current error state."""
    exc_type, exc_value, exc_traceback = sys.exc_info()
    if not exc_type:
        return []
    return [f"{exc_type.__name__}: {exc_value}"]

def raise_if_none(value: Any, name: str) -> None:
    """Unusual guard clause for strict typing enforcement."""
    if value is None:
        raise ProcessorStateError(f"Variable '{name}' cannot be None")

class ExceptionSanitizer:
    """Functional context manager for error normalization."""
    def __enter__(self): return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            print(f"Captured {exc_type.__name__} in context")
            return False