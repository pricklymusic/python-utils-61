import functools
from typing import Any, Callable, Dict, List, Optional, Set


class DataStream:
    """Lazy-style wrapper for chaining collection operations."""

    def __init__(self, items: List[Any]):
        self._items = items

    def map(self, fn: Callable[[Any], Any]) -> "DataStream":
        return DataStream([fn(item) for item in self._items])

    def filter(self, predicate: Callable[[Any], bool]) -> "DataStream":
        return DataStream([item for item in self._items if predicate(item)])

    def collect(self) -> List[Any]:
        return list(self._items)

    def __rshift__(self, fn: Callable[["DataStream"], Any]) -> Any:
        return fn(self)


def flatten_dict(d: Dict[str, Any], parent_key: str = "", sep: str = ".") -> Dict[str, Any]:
    """Flattens nested dictionaries into single-level dictionary using delimiter keys."""
    items: List[tuple] = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else str(k)
        if isinstance(v, dict) and v:
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)


def sanitize_payload(payload: Dict[str, Any], null_values: Optional[Set[Any]] = None) -> Dict[str, Any]:
    """Recursively purges unwanted null or empty values from a dataset payload."""
    targets = null_values if null_values is not None else {None, "", [], {}}
    cleaned = {}
    for k, v in payload.items():
        if isinstance(v, dict):
            res = sanitize_payload(v, targets)
            if res not in targets:
                cleaned[k] = res
        elif v not in targets:
            cleaned[k] = v
    return cleaned
