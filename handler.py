import functools
import time
from typing import Callable, Any, Dict

class MemoizedHandler:
    def __init__(self, ttl: int = 300):
        self.ttl = ttl
        self.cache: Dict[tuple, tuple] = {}

    def __call__(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = (func.__name__, args, frozenset(kwargs.items()))
            now = time.time()
            
            if key in self.cache:
                result, timestamp = self.cache[key]
                if now - timestamp < self.ttl:
                    return result
            
            result = func(*args, **kwargs)
            self.cache[key] = (result, now)
            
            if len(self.cache) > 1000:
                self.cache.clear()
                
            return result
        return wrapper

@MemoizedHandler(ttl=60)
def intensive_computation(data: int) -> int:
    # Simulate complex logic
    time.sleep(0.1)
    return data * data

def process_data(items: list) -> list:
    return [intensive_computation(i) for i in items]