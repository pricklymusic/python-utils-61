import functools
import collections

class Memoizer:
    def __init__(self, limit=128):
        self.cache = collections.OrderedDict()
        self.limit = limit

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            key = (args, tuple(sorted(kwargs.items())))
            if key in self.cache:
                self.cache.move_to_end(key)
                return self.cache[key]
            result = func(*args, **kwargs)
            self.cache[key] = result
            if len(self.cache) > self.limit:
                self.cache.popitem(last=False)
            return result
        return wrapper

@Memoizer(limit=256)
def heavy_computation(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

def batch_process(data, func):
    # Using list comprehension for C-level optimization
    return [func(x) for x in data]

class DataStream:
    def __init__(self, items):
        self._items = items

    def __iter__(self):
        return (self._transform(x) for x in self._items)

    @staticmethod
    def _transform(x):
        return x * 2