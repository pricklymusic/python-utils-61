import time
import functools
import random

def retry_operation(retries=3, delay=1.0, backoff=2.0, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            attempt = 0
            while attempt < retries:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempt += 1
                    if attempt >= retries:
                        raise
                    sleep_time = current_delay * (1.0 + random.random() * 0.1)
                    time.sleep(sleep_time)
                    current_delay *= backoff
            return func(*args, **kwargs)
        return wrapper
    return decorator

class NetworkPurger:
    @retry_operation(retries=4, delay=0.5)
    def fetch(self, url):
        if random.random() < 0.7:
            raise ConnectionError(f"Failed to reach {url}")
            
        return f"Data from {url}"
