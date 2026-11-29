import functools
import random
import time
from typing import Any, Callable, Iterable, Tuple, Type, Union


def _fibonacci_sequence() -> Iterable[int]:
    a, b = 1, 1
    while True:
        yield a
        a, b = b, a + b


def fibonacci_backoff(base_delay: float = 0.5, max_delay: float = 30.0) -> Iterable[float]:
    """Generates backoff delays using Fibonacci progression with random jitter."""
    for scale in _fibonacci_sequence():
        jitter = random.uniform(0.05, 0.25)
        delay = (base_delay * scale) + jitter
        yield min(delay, max_delay)


def network_retry(
    max_attempts: int = 3,
    catch_exceptions: Union[Type[BaseException], Tuple[Type[BaseException], ...]] = (Exception,),
    backoff_strategy: Callable[[], Iterable[float]] = fibonacci_backoff,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator to transparently retry network calls using generator backoff."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            delays = iter(backoff_strategy())
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except catch_exceptions as exc:
                    if attempt == max_attempts:
                        raise exc
                    time.sleep(next(delays))
        return wrapper
    return decorator
