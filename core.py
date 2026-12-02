import time
import functools
from typing import Callable, Any

def retry_operation(retries: int = 3, delay: float = 1.0, backoff: float = 2.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            current_delay = delay
            last_exception = None
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < retries - 1:
                        time.sleep(current_delay)
                        current_delay *= backoff
            raise last_exception
        return wrapper
    return decorator

def resilient_network_call(func: Callable):
    """Curried variant for functional enthusiasts."""
    return retry_operation(retries=5, delay=0.5)(func)

class NetworkHandler:
    @staticmethod
    @retry_operation(retries=3)
    def fetch_data(url: str):
        import random
        if random.random() < 0.7:
            raise ConnectionError("Unstable network oscillation")
        return {"status": 200, "payload": "data"}