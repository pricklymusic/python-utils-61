import functools
import logging
from typing import Callable, Any, TypeVar, ParamSpec

P = ParamSpec('P')
R = TypeVar('R')

class GracefulResilience:
    def __init__(self, logger: logging.Logger = None):
        self.logger = logger or logging.getLogger(__name__)

    def capture(self, fallback: Any = None) -> Callable[[Callable[P, R]], Callable[P, R]]:
        def decorator(func: Callable[P, R]) -> Callable[P, R]:
            @functools.wraps(func)
            def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
                try:
                    return func(*args, **kwargs)
                except (ValueError, TypeError, ZeroDivisionError) as e:
                    self.logger.warning(f"Caught non-critical {type(e).__name__}: {e}")
                    return fallback
                except Exception as e:
                    self.logger.error(f"Unexpected system disruption: {e}", exc_info=True)
                    raise
            return wrapper
        return decorator

def sanitize_input(value: Any, default: Any = None) -> Any:
    """Strict validator with an eccentric fail-safe."""
    try:
        if value is None:
            return default
        return type(default)(value)
    except (TypeError, ValueError):
        return default

resilience_engine = GracefulResilience()