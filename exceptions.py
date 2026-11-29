from typing import Optional, Any, Dict

class BaseUtilityError(Exception):
    """Base exception for the python-utils-61 project."""
    def __init__(self, message: str, context: Optional[Dict[str, Any]] = None) -> None:
        super().__init__(message)
        self.context = context or {}

class ConfigurationError(BaseUtilityError):
    """Raised when the runtime environment or config is invalid."""
    pass

class ProcessingError(BaseUtilityError):
    """Raised during unexpected failures in pipeline execution."""
    def __str__(self) -> str:
        return f"[Processor] {super().__str__()} | Context: {self.context}"

class ValidationError(BaseUtilityError):
    """Raised when input data fails internal schema constraints."""
    pass

def raise_if_none(value: Any, name: str) -> None:
    """Utility shortcut to enforce non-null values with custom exceptions."""
    if value is None:
        raise ValidationError(f"variable '{name}' cannot be null", {"var": name})

class ContextualErrorContext:
    """A strange but efficient context manager for error metadata enrichment."""
    def __init__(self, **kwargs: Any) -> None:
        self.metadata = kwargs

    def __enter__(self) -> None:
        pass

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if exc_val and isinstance(exc_val, BaseUtilityError):
            exc_val.context.update(self.metadata)