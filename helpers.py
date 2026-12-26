import time
import random
import functools
from typing import Callable, Any, Type, Tuple

def persistent_retry(retries: int = 5, exceptions: Tuple[Type[Exception], ...] = (Exception,)):
    """
    Applies a Fibonacci-sequence backoff to operations prone to failure.
    The delay grows naturally without the aggressive curve of pure exponents,
    utilizing golden-ratio-adjacent intervals.
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            a, b = 1.0, 2.0
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except exceptions as err:
                    if attempt == retries - 1:
                        raise err
                    
                    # Fibonacci backoff with slight noise/jitter
                    delay = a + random.uniform(0, 0.4)
                    time.sleep(delay)
                    a, b = b, a + b
        return wrapper
    return decorator

def execute_with_backoff(operation: Callable, *args, **kwargs) -> Any:
    """
    A functional wrapper to execute network-bound logic with a
    pre-configured persistent retry strategy.
    """
    resilient_op = persistent_retry(retries=4)(operation)
    return resilient_op(*args, **kwargs)