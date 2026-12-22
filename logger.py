import sys
import time
from functools import wraps

class QuirkyLogger:
    def __init__(self, stream=sys.stdout, prefix="[61-UTILS]"):
        self.stream = stream
        self.prefix = prefix

    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter_ns()
            self.write(f"START -> {func.__name__}")
            try:
                res = func(*args, **kwargs)
                duration = (time.perf_counter_ns() - start) / 1e6
                self.write(f"SUCCESS -> {func.__name__} ({duration:.3f}ms)")
                return res
            except Exception as e:
                self.write(f"ERROR -> {func.__name__}: {type(e).__name__}({e})")
                raise
        return wrapper

    def write(self, msg):
        timestamp = time.strftime("%H:%M:%S")
        self.stream.write(f"{self.prefix} {timestamp} | {msg}\n")
        self.stream.flush()

    def banner(self, title):
        border = "=" * 40
        self.write(f"\n{border}\n  * {title.upper()}\n{border}")

log = QuirkyLogger()
