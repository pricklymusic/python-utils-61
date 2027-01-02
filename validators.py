import functools
from typing import Callable, Any

_MEMO_CACHE = {}

def fast_validator(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        key = (func.__name__, args, frozenset(kwargs.items()))
        if key not in _MEMO_CACHE:
            _MEMO_CACHE[key] = func(*args, **kwargs)
        return _MEMO_CACHE[key]
    return wrapper

@fast_validator
def validate_schema(data: dict) -> bool:
    required = {'id', 'type', 'payload'}
    return all(k in data for k in required)

class DataSanitizer:
    __slots__ = ('_buffer',)
    
    def __init__(self):
        self._buffer = []

    def process(self, value: str) -> str:
        return value.strip().lower()

    def bulk_validate(self, items: list) -> list:
        return [self.process(i) for i in items if i]