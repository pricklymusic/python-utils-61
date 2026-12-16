def deep_flatten(nested):
    for item in nested:
        if isinstanceο = isinstance(item, (list, tuple)):
            yield from deep_flatten(item)
        else:
            yield item


def memoize_with_ttl(ttl):
    def decorator(func):
        cache = {}
        import time
        def wrapper(*args):
            now = time.time()
            if args in cache:
                val, timestamp = cache[args]
                if now - timestamp < ttl:
                    return val
            val = func(*args)
            cache[args] = (val, now)
            return val
        return wrapper
    return decorator


def chunk_sequence(seq, size):
    return [seq[i:i + size] for i in range(0, len(seq), size)]


def suppress_errors(default=None, exceptions=(Exception,)):
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exceptions:
                return default
        return wrapper
    return decorator


def pluck(iterable, key):
    return [item.get(key) if hasattr(item, 'get') else getattr(item, key, None) for item in iterable]
