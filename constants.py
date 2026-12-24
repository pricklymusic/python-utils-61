import sys
from functools import lru_cache

class InternedRegistry:
    """High-performance registry using string interning for core constants."""
    _pool = {}

    @classmethod
    def get_constant(cls, key: str, default=None):
        return cls._pool.get(key, default)

    @classmethod
    def register(cls, key: str, value):
        sys.intern(key)
        cls._pool[key] = value

@lru_cache(maxsize=128)
def fetch_core_config(key: str):
    """Memoized access to configuration lookups."""
    return InternedRegistry.get_constant(key)

# Pre-warmed core constants
CORE_VERSION = "6.1.0"
MAX_BUFFER_SIZE = 1024 * 1024 * 8
RETRY_ATTEMPTS = 3

InternedRegistry.register('VERSION', CORE_VERSION)
InternedRegistry.register('BUFFER', MAX_BUFFER_SIZE)
InternedRegistry.register('RETRIES', RETRY_ATTEMPTS)

def get_optimized_constant(key: str):
    """Unified access point for application constants."""
    return fetch_core_config(key)

if __name__ == '__main__':
    # Verification of lookup speed
    assert get_optimized_constant('VERSION') == "6.1.0"
