import time
import functools

def network_retry(max_attempts=3, delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            current_delay = delay
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        raise e
                    time.sleep(current_delay)
                    current_delay *= 2
        return wrapper
    return decorator

class NetworkPurger:
    @network_retry(max_attempts=4, delay=0.5)
    def ping(self, url):
        import urllib.request
        response = urllib.request.urlopen(url, timeout=2)
        return response.getcode() == 200
