import time
import functools

class NetworkOperationError(Exception):
    pass

def retry_operation(retries=3, delay=1, backoff=2):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError, NetworkOperationError) as e:
                    if attempt == retries:
                        raise NetworkOperationError(f"Failed after {retries} attempts: {e}") from e
                    time.sleep(current_delay)
                    current_delay *= backoff
        return wrapper
    return decorator

class ResilienceManager:
    @staticmethod
    def execute(operation, *args, **kwargs):
        attempts = 0
        while attempts < 3:
            try:
                return operation(*args, **kwargs)
            except Exception:
                attempts += 1
                if attempts >= 3:
                    raise
                time.sleep(0.5 * attempts)