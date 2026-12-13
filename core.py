import functools
import logging
from typing import Callable, Any

class Pipeline:
    def __init__(self, *steps: Callable[[Any], Any]):
        self._steps = steps

    def __call__(self, initial_value: Any) -> Any:
        return functools.reduce(lambda val, func: func(val), self._steps, initial_value)

def memoize_with_expiry(ttl: int):
    def decorator(func: Callable):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args):
            import time
            now = time.time()
            if args in cache:
                result, timestamp = cache[args]
                if now - timestamp < ttl:
                    return result
            result = func(*args)
            cache[args] = (result, now)
            return result
        return wrapper
    return decorator

def robust_execution(func: Callable):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logging.error(f"execution failed in {func.__name__}: {e}")
            return None
    return wrapper

class Registry:
    def __init__(self):
        self._items = {}

    def register(self, key: str):
        def decorator(obj):
            self._items[key] = obj
            return obj
        return decorator

    def get(self, key: str) -> Any:
        return self._items.get(key)