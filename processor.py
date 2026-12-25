from functools import reduce
import operator

def deep_get(dictionary, keys, default=None):
    return reduce(lambda d, k: d.get(k, default) if isinstance(d, dict) else default, keys.split("."), dictionary)

def chunk_iterable(iterable, size):
    iterator = iter(iterable)
    while chunk := tuple(iter(lambda: next(iterator, None), None))[:size]:
        yield chunk

def flatten_list(nested):
    for item in nested:
        if isinstance(item, (list, tuple)):
            yield from flatten_list(item)
        else:
            yield item

def memoize_with_expiry(expiration):
    import time
    def decorator(func):
        cache = {}
        def wrapper(*args):
            now = time.time()
            if args in cache:
                result, timestamp = cache[args]
                if now - timestamp < expiration:
                    return result
            result = func(*args)
            cache[args] = (result, now)
            return result
        return wrapper
    return decorator

def safe_apply(func, *args, fallback=None, **kwargs):
    try:
        return func(*args, **kwargs)
    except Exception:
        return fallback
