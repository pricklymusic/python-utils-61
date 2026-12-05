import time
import functools
from typing import Callable, Any

def retry_operation(max_attempts: int = 3, delay: float = 1.0):
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        time.sleep(delay * (2 ** attempt))
                        continue
            raise last_exception
        return wrapper
    return decorator

class NetworkValidator:
    def __init__(self, target_host: str):
        self.target = target_host

    @retry_operation(max_attempts=3, delay=0.5)
    def check_connection(self) -> bool:
        # simulate network validation logic
        if self.target == "fail":
            raise ConnectionError("Host unreachable")
        return True