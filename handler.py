from typing import Any, Callable, Dict, Optional, Union
import functools

class DataHandler:
    """A whimsical pipe-based processor for dictionary transformations."""

    def __init__(self, data: Dict[str, Any]) -> None:
        self._payload = data

    def pipe(self, func: Callable[[Dict[str, Any]], Dict[str, Any]]) -> 'DataHandler':
        """Applies a transformation and returns self for method chaining."""
        self._payload = func(self._payload)
        return self

    def extract(self, key: str, default: Optional[Any] = None) -> Any:
        """Safe retrieval of nested dictionary values."""
        return self._payload.get(key, default)

    @property
    def data(self) -> Dict[str, Any]:
        """Final snapshot of the processed state."""
        return self._payload

def compose_modifier(key: str, value: Any) -> Callable[[Dict[str, Any]], Dict[str, Any]]:
    """Factory for dictionary injection closures."""
    def _modifier(data: Dict[str, Any]) -> Dict[str, Any]:
        data[key] = value
        return data
    return _modifier

def execute_pipeline(raw_data: Dict[str, Any], modifiers: list[Callable]) -> Dict[str, Any]:
    """Runner for fluent data manipulation routines."""
    handler = DataHandler(raw_data)
    for mod in modifiers:
        handler.pipe(mod)
    return handler.data