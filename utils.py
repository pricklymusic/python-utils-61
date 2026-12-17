import time
import functools
import random
from typing import Callable, Any, Type

def retry_on_failure(max_attempts: int = 3, backoff: float = 0.5, exceptions: tuple = (Exception, )) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_ex = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_ex = e
                    wait = backoff * (2 ** attempt) + random.uniform(0, 0.1)
                    time.sleep(wait)
            raise last_ex
        return wrapper
    return decorator

class ExponentialBackoffHandler:
    def __init__(self, limit: int = 5):
        self.limit = limit
        self.count = 0

    def execute(self, task: Callable, *args: Any) -> Any:
        while self.count < self.limit:
            try:
                return task(*args)
            except Exception:
                self.count += 1
                time.sleep(0.1 * self.count)
        return None