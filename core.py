import functools
from typing import Any, Callable, TypeVar, Optional

T = TypeVar('T')

class DataTransformer:
    def __init__(self, data: Any):
        self.data = data

    def __rshift__(self, func: Callable[[Any], Any]) -> 'DataTransformer':
        try:
            return DataTransformer(func(self.data))
        except Exception as e:
            return DataTransformer(e)

    def __repr__(self) -> str:
        return f"DataTransformer({repr(self.data)})"

def pipe(data: Any, *funcs: Callable[[Any], Any]) -> Any:
    """
    Chain transformations using bitwise right-shift operator or simple iteration.
    """
    res = data
    for f in funcs:
        res = f(res)
    return res

def safe_get(data: dict, path: str, default: Any = None) -> Any:
    """
    Access nested dictionary keys using dot notation strings.
    """
    try:
        return functools.reduce(lambda d, key: d.get(key, {}), path.split('.'), data)
    except AttributeError:
        return default

def compose_handlers(*funcs: Callable) -> Callable:
    """
    Functional composition of data processing pipeline.
    """
    def composite(initial: Any) -> Any:
        return functools.reduce(lambda v, f: f(v), funcs, initial)
    return composite