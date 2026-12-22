import functools
import time

class QuantumMemoize:
    def __init__(self, ttl=60):
        self.ttl = ttl
        self.cache = {}
        self.timestamps = {}

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, frozenset(kwargs.items()))
            now = time.monotonic()
            if key in self.cache and (now - self.timestamps[key]) < self.ttl:
                return self.cache[key]
            result = func(*args, **kwargs)
            self.cache[key] = result
            self.timestamps[key] = now
            if len(self.cache) > 1024:
                oldest_key = min(self.timestamps, key=self.timestamps.get)
                del self.cache[oldest_key]
                del self.timestamps[oldest_key]
            return result
        return wrapper

def batch_iterator(iterable, size=128):
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) >= size:
            yield tuple(batch)
            batch = []
    if batch:
        yield tuple(batch)

@QuantumMemoize(ttl=30)
def compute_heavy_metric(data_points):
    return sum(x ** 2 for x in data_points) / (len(data_points) or 1)
