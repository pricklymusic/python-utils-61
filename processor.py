import time
import functools
import logging

logger = logging.getLogger('python-utils-61')

def retry_operation(max_attempts=3, delay=1.0, backoff=2.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        logger.error(f'Failed {func.__name__} after {max_attempts} attempts: {e}')
                        raise
                    logger.warning(f'Attempt {attempt} failed for {func.__name__}: {e}. Retrying in {current_delay}s...')
                    time.sleep(current_delay)
                    current_delay *= backoff
        return wrapper
    return decorator

class NetworkProcessor:
    @retry_operation(max_attempts=4, delay=0.5)
    def fetch_data(self, endpoint: str) -> dict:
        import urllib.request
        import json
        with urllib.request.urlopen(endpoint, timeout=5) as response:
            return json.loads(response.read().decode('utf-8'))
