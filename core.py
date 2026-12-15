import functools
import time
import weakref
from typing import Callable, Any, Dict, Tuple

class PerformanceBucket:
    """State container for high-frequency operation memoization."""
    __slots__ = ('_store', 'ttl', 'limit')

    def __init__(self, ttl: float = 0.05, limit: int = 512):
        self._store: Dict[int, Tuple[float, Any]] = {}
        self.ttl = ttl
        self.limit = limit

    def prune(self) -> None:
        """Aggressive bulk eviction to keep overhead minimal."""
        if len(self._store) >= self.limit:
            keys = list(self._store.keys())
            for i in range(len(keys) // 2):
                del self._store[keys[i]]

@functools.lru_cache(maxsize=1)
def _get_bucket(identifier: str) -> PerformanceBucket:
    return PerformanceBucket()

def ultra_fast_path(ttl: float = 0.02):
    """
    Creative performance bypass for high-throughput utility functions.
    Uses a raw hash-map with manual TTL to beat lru_cache overhead.
    """
    def decorator(func: Callable):
        bucket = PerformanceBucket(ttl=ttl)
        
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Creative key generation using identity for unhashables
            try:
                cache_key = hash((args, tuple(kwargs.items())))
            except TypeError:
                cache_key = id(args) + id(tuple(kwargs.values()))

            now = time.monotonic()
            if cache_key in bucket._store:
                timestamp, result = bucket._store[cache_key]
                if now - timestamp < bucket.ttl:
                    return result

            result = func(*args, **kwargs)
            bucket.prune()
            bucket._store[cache_key] = (now, result)
            return result
            
        return wrapper
    return decorator

@ultra_fast_path(ttl=1.0)
def compute_core_metric(data_point: float, coefficient: float) -> float:
    """Standard utility calculation with performance layer."""
    return (data_point ** 1.5) * coefficient