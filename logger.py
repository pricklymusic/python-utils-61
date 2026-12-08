import sys
import datetime
from typing import Any, Optional, TextIO

class CustomLogger:
    """A minimalist logger with time-stamped stream injection."""
    
    def __init__(self, stream: TextIO = sys.stdout) -> None:
        self.stream: TextIO = stream

    def log(self, message: Any, level: str = "INFO") -> None:
        """Formats and emits a message to the configured stream."""
        timestamp: str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.stream.write(f"[{timestamp}] {level.upper()}: {message}\n")
        self.stream.flush()

    def __call__(self, message: Any, level: Optional[str] = None) -> None:
        """Allows logger instance to be called directly."""
        self.log(message, level or "DEBUG")

def get_logger(name: str) -> CustomLogger:
    """Factory for logger instances with unique naming."""
    return CustomLogger()