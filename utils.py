import functools
from typing import Any, Callable, Dict, List, Union

def deep_transform(data: Any, mapper: Callable[[Any], Any]) -> Any:
    """Recursively apply transformation function to nested structures."""
    if isinstance(data, dict):
        return {k: deep_transform(v, mapper) for k, v in data.items()}
    if isinstance(data, (list, tuple)):
        return [deep_transform(i, mapper) for i in data]
    return mapper(data)

def sanitize_payload(data: Any) -> Any:
    """Purge nulls and force string conversion via recursion."""
    def _clean(val: Any) -> Any:
        if val is None:
            return ""
        return str(val).strip()
    
    return deep_transform(data, _clean)

class DataPipeline:
    """Functional pipeline builder for arbitrary data flows."""
    def __init__(self, *funcs: Callable):
        self.funcs = funcs

    def __call__(self, initial_data: Any) -> Any:
        return functools.reduce(lambda acc, f: f(acc), self.funcs, initial_data)

def extract_path(data: Dict, path: str, delimiter: str = ".") -> Any:
    """Dot-notation access for deeply nested dictionaries."""
    keys = path.split(delimiter)
    for key in keys:
        if isinstance(data, dict):
            data = data.get(key)
        else:
            return None
    return data