import functools
import os
import threading

class ConfigCache:
    _storage = {}
    _lock = threading.Lock()

    @classmethod
    def get_optimized(cls, key, default=None):
        if key in cls._storage:
            return cls._storage[key]
        
        with cls._lock:
            if key not in cls._storage:
                value = os.getenv(key, default)
                cls._storage[key] = value
            return cls._storage[key]

class LazyConfig:
    def __init__(self):
        self._data = {}
        self._memo = {}

    def __getattr__(self, name):
        if name not in self._memo:
            self._memo[name] = ConfigCache.get_optimized(name.upper())
        return self._memo[name]

    def invalidate(self):
        with ConfigCache._lock:
            ConfigCache._storage.clear()
        self._memo.clear()

config = LazyConfig()

def memoize_config(func):
    cache = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper