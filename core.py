import functools
import time

class Memoizer:
    def __init__(self, ttl=60):
        self.cache = {}
        self.ttl = ttl

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            now = time.time()
            if key in self.cache:
                val, timestamp = self.cache[key]
                if now - timestamp < self.ttl:
                    return val
            result = func(*args, **kwargs)
            self.cache[key] = (result, now)
            return result
        return wrapper

@Memoizer(ttl=300)
def compute_heavy_metrics(data_points):
    return sum(x ** 2 for x in data_points) / len(data_points)

def batch_process(items, chunk_size=1000):
    for i in range(0, len(items), chunk_size):
        yield items[i:i + chunk_size]

def optimized_reducer(data):
    # Unusual approach: using identity dispatch for flattening
    return functools.reduce(lambda a, b: a + b, data, [])