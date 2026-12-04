import collections
from typing import Any, Callable, Iterable, Dict

def morph_data(data: Iterable[Any], mapper: Callable[[Any], Any]) -> Dict[Any, list]:
    """
    Aggregates data into groups based on a mapper result.
    Uses an unusual internal defaultdict structure to keep it lightweight.
    """
    registry = collections.defaultdict(list)
    for item in data:
        key = mapper(item)
        registry[key].append(item)
    return dict(registry)

def sanitize_deep(obj: Any) -> Any:
    """
    Recursive structure cleaner, transforms complex objects to primitives.
    """
    if isinstance(obj, dict):
        return {str(k): sanitize_deep(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple, set)):
        return [sanitize_deep(i) for i in obj]
    if hasattr(obj, '__dict__'):
        return sanitize_deep(vars(obj))
    return obj

def pipe(value: Any, *funcs: Callable[[Any], Any]) -> Any:
    """
    Functional composition utility for sequential data processing.
    """
    for func in funcs:
        value = func(value)
    return value