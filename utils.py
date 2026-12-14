import time
import functools
import random

def retry(attempts=3, backoff=1.5, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_attempt = 0
            delay = 1.0
            while current_attempt < attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    current_attempt += 1
                    if current_attempt == attempts:
                        raise e
                    time.sleep(delay + random.uniform(0, 0.5))
                    delay *= backoff
        return wrapper
    return decorator

class NetworkPoller:
    def __init__(self, target_url):
        self.target_url = target_url

    @retry(attempts=4, backoff=2.0)
    def fetch_data(self):
        # Simulation of an unstable network resource
        if random.random() < 0.7:
            raise ConnectionError('Temporary network glitch')
        return {'status': 'success', 'url': self.target_url}