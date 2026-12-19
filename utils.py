import functools
from typing import Any, Callable, Dict, List

def flexible_data_mapper(data: Any, schema: Dict[str, Callable]) -> Dict[str, Any]:
    """Transmogrify data based on a provided schema of transformation callables."""
    result = {}
    for key, transform in schema.items():
        try:
            result[key] = transform(data.get(key) if isinstance(data, dict) else getattr(data, key, None))
        except (AttributeError, TypeError, KeyError):
            result[key] = None
    return result

def deep_freeze_dict(d: Dict) -> Dict:
    """Recursively convert dictionary contents into tuples to permit hashing."""
    def _freeze(v):
        if isinstance(v, dict):
            return tuple(sorted((k, _freeze(v_)) for k, v_ in v.items()))
        if isinstance(v, list):
            return tuple(_freeze(i) for i in v)
        return v
    return dict(_freeze(d))

def memoize_with_ttl(ttl: int = 300):
    """Cache function results with a simple time-to-live expiration strategy."""
    import time
    cache = {}
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            now = time.time()
            if key in cache and (now - cache[key]['ts'] < ttl):
                return cache[key]['val']
            res = func(*args, **kwargs)
            cache[key] = {'val': res, 'ts': now}
            return res
        return wrapper
    return decorator