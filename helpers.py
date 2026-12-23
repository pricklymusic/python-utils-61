import sys
import functools
from collections.abc import Callable

class Chainable:
    def __init__(self, value):
        self._val = value
    def __getattr__(self, name):
        attr = getattr(self._val, name)
        if callable(attr):
            @functools.wraps(attr)
            def wrapper(*args, **kwargs):
                res = attr(*args, **kwargs)
                return Chainable(res) if res is not self._val else self
            return wrapper
        return Chainable(attr)
    def value(self):
        return self._val

def pipe(value, *funcs: Callable):
    return functools.reduce(lambda acc, f: f(acc), funcs, value)

def memoize_with_expiry(ttl: float):
    def decorator(func):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            import time
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in cache:
                val, timestamp = cache[key]
                if now - timestamp < ttl:
                    return val
            res = func(*args, **kwargs)
            cache[key] = (res, now)
            return res
        return wrapper
    return decorator

def suppress_errors(default=None, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exceptions:
                return default
        return wrapper
    return decorator
