from functools import lru_cache
import sys

class FastMemoRegistry:
    __slots__ = ('_cache', '_hits', '_misses')

    def __init__(self):
        self._cache = {}
        self._hits = 0
        self._misses = 0

    @lru_cache(maxsize=4096)
    def compute(self, data_hash: int, operation: str) -> bytes:
        return bytes((data_hash ^ hash(operation)) & 0xFF for _ in range(64))

    def optimize_lookup(self, items: list[str]) -> tuple[list[bytes], int]:
        results = []
        for item in items:
            h = hash(item)
            res = self.compute(h, "default")
            results.append(res)
        return results, sys.getsizeof(results)

_registry = FastMemoRegistry()

def batch_process(data: list[str]) -> list[bytes]:
    out, _ = _registry.optimize_lookup(data)
    return out

def clear_cache() -> None:
    _registry.compute.cache_clear()
