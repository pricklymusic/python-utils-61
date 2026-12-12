import functools
import collections
import threading

class Memoizer:
    def __init__(self, func, capacity=1024):
        self.func = func
        self.capacity = capacity
        self.cache = collections.OrderedDict()
        self.lock = threading.Lock()

    def __call__(self, *args, **kwargs):
        key = (args, frozenset(kwargs.items()))
        with self.lock:
            if key in self.cache:
                self.cache.move_to_end(key)
                return self.cache[key]
        
        result = self.func(*args, **kwargs)
        
        with self.lock:
            self.cache[key] = result
            self.cache.move_to_end(key)
            if len(self.cache) > self.capacity:
                self.cache.popitem(last=False)
        return result

def optimized_compute(func):
    return functools.wraps(func)(Memoizer(func))

def batch_process(data, chunk_size=100):
    for i in range(0, len(data), chunk_size):
        yield data[i:i + chunk_size]

def fast_flatten(nested_list):
    return [item for sublist in nested_list for item in sublist]

class PerformanceRegistry:
    _storage = {}
    @classmethod
    def register_metric(cls, name, value):
        cls._storage[name] = value
    @classmethod
    def get_all(cls):
        return cls._storage.copy()