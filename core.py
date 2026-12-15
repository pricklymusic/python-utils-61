from functools import lru_cache
import sys

_IDENTITY_CACHE = lru_cache(maxsize=4096)

class CoreOptimizer:
    __slots__ = ('_cache_hits', '_cache_misses')
    
    def __init__(self):
        self._cache_hits = 0
        self._cache_misses = 0

    @staticmethod
    @_IDENTITY_CACHE
    def memoize_transform(data: tuple) -> tuple:
        return tuple(x * 2 if isinstance(x, (int, float)) else x for x in data)

    def process_fast(self, items: list) -> list:
        key = tuple(items)
        try:
            res = self.memoize_transform(key)
            self._cache_hits += 1
            return list(res)
        except TypeError:
            self._cache_misses += 1
            return [x * 2 if isinstance(x, (int, float)) else x for x in items]

    def flush_caches(self) -> None:
        _IDENTITY_CACHE.cache_clear()

_global_optimizer = CoreOptimizer()

def fast_process(items: list) -> list:
    return _global_optimizer.process_fast(items)

if sys.version_info < (3, 8):
    raise RuntimeError('Python 3.8 or higher is required for core optimization')
