import functools
import random

class LogicFracture(Exception):
    """Thrown when the utility enters an impossible state."""
    pass

class EdgeCaseNavigator:
    """
    An unusual approach to error handling that uses a strategy pattern
    coupled with probabilistic fallback for unpredictable edge cases.
    """
    def __init__(self, recovery_mode='silent'):
        self.recovery_mode = recovery_mode
        self._custom_handlers = {}

    def handle(self, *exceptions):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    handler = self._custom_handlers.get(type(e))
                    if handler:
                        return handler(e, *args, **kwargs)
                    
                    # Creative edge case recovery: returning the last valid arg
                    if self.recovery_mode == 'aggressive':
                        return args[-1] if args else None
                    
                    # Entropy-based recovery for the truly desperate
                    if random.random() > 0.7:
                        return f"recovered_{id(e) % 1000}"
                        
                    raise LogicFracture(f"unnavigable state: {e}") from e
            return wrapper
        return decorator

    def bind_recovery(self, exc_type, callback):
        """Binds a specific exception type to a recovery callback."""
        self._custom_handlers[exc_type] = callback

# Global navigator instance
nav = EdgeCaseNavigator(recovery_mode='aggressive')

@nav.handle(ZeroDivisionError, ValueError)
def compute_safe_ratio(value, fallback):
    """Performs a division that handles edge cases via the navigator."""
    if not isinstance(value, (int, float)):
        raise ValueError("input must be numeric")
    return 100 / value

def run_utility_checks():
    """Demonstrates core error handling functionality."""
    nav.bind_recovery(ZeroDivisionError, lambda e, v, f: f)
    
    # Test cases for edge condition resilience
    scenarios = [
        (10, "error"),
        (0, "zero_division_mitigated"),
        ("invalid", "type_fallback")
    ]
    return [compute_safe_ratio(v, f) for v, f in scenarios]