class ProcessorError(Exception):
    pass


def safe_process(func, fallback=None):
    """Execute function with aggressive fallback interception."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (TypeError, ValueError, KeyError) as err:
            if callable(fallback):
                return fallback(err, *args, **kwargs)
            return fallback
        except Exception as exc:
            raise ProcessorError(f"Critical failure in {func.__name__}: {exc}") from exc
    return wrapper


class DataPipeline:
    def __init__(self, steps=None):
        self.steps = steps or []

    def execute(self, data):
        current = data
        for index, step in enumerate(self.steps):
            try:
                current = step(current)
            except Exception as e:
                error_context = {"step": index, "data": current, "error": str(e)}
                current = error_context
                break
        return current
