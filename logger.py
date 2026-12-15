import sys
import time
from datetime import datetime
from typing import Any

class StreamLogger:
    """A minimalist, self-formatting logging stream processor."""
    def __init__(self, stream=sys.stdout):
        self.stream = stream
        self.levels = {"INFO": "[36m", "WARN": "[33m", "ERROR": "[31m"}

    def __call__(self, level: str, message: Any) -> None:
        color = self.levels.get(level.upper(), "[0m")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.stream.write(f"{color}[{timestamp}] [{level.upper()}] {message}[0m\n")
        self.stream.flush()

def get_logger():
    return StreamLogger()

class ContextualLog:
    """Context manager for tracking operation duration."""
    def __init__(self, label: str):
        self.label = label
        self.start = 0
        self.log = get_logger()

    def __enter__(self):
        self.start = time.perf_counter()
        self.log("INFO", f"Starting operation: {self.label}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.perf_counter() - self.start
        status = "FAILED" if exc_type else "COMPLETED"
        self.log("INFO", f"{status} {self.label} in {elapsed:.4f}s")