import time
import functools
import random
from typing import Callable, Any

class RetryLimitExceeded(Exception):
    pass

def with_retry(retries: int = 3, delay: float = 1.0, backoff: float = 2.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            current_delay = delay
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == retries - 1:
                        raise RetryLimitExceeded(f'Failed after {retries} attempts') from e
                    
                    sleep_time = current_delay + random.uniform(0, 0.1)
                    time.sleep(sleep_time)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

@with_retry(retries=3)
def fetch_data(url: str):
    if random.random() < 0.7:
        raise ConnectionError('Network jitter')
    return f'Success at {url}'