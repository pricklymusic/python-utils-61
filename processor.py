import functools
from typing import Any, Callable, Iterable, TypeVar, Dict

T = TypeVar('T')

def flux_map(data: Iterable[T], transformations: Dict[str, Callable[[T], Any]]) -> Iterable[Dict[str, Any]]:
    """applies multiple functional transformations to stream-like data structures"""
    def apply_pipeline(item: T) -> Dict[str, Any]:
        return {key: func(item) for key, func in transformations.items()}

    return map(apply_pipeline, data)

def sanitize_deep(obj: Any) -> Any:
    """recursive filtering of null-ish values using generator expressions"""
    if isinstance(obj, dict):
        return {k: sanitize_deep(v) for k, v in obj.items() if v is not None}
    if isinstance(obj, list):
        return [sanitize_deep(i) for i in obj if i is not None]
    return obj

class DataPipe:
    """monadic interface for chainable data transformations"""
    def __init__(self, value: Any):
        self.value = value

    def pipe(self, func: Callable[[Any], Any]) -> 'DataPipe':
        return DataPipe(func(self.value))

    def unwrap(self) -> Any:
        return self.value

# Example usage demonstration
if __name__ == '__main__':
    raw_data = [{'a': 1, 'b': None}, {'a': 3, 'b': 4}]
    pipeline = {'doubled': lambda x: x['a'] * 2, 'original': lambda x: x['a']}
    processed = list(flux_map(raw_data, pipeline))
    print(sanitize_deep(processed))