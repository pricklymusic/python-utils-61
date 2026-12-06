import sys
import datetime
from typing import Any, NoReturn

def log_event(message: str, level: str = 'INFO') -> None:
    """
    Broadcasts messages to stderr with a timestamped header.

    :param message: The primary content string to display.
    :param level: The severity tag for the log entry.
    """
    timestamp = datetime.datetime.now().isoformat(sep=' ', timespec='seconds')
    prefix = f"[{timestamp}] [{level.upper()}]"
    print(f"{prefix: <30} {message}", file=sys.stderr)

def fatal_crash(reason: str) -> NoReturn:
    """
    Triggers an immediate program termination with error logging.

    :param reason: The error explanation to raise before exiting.
    """
    log_event(reason, 'FATAL')
    sys.exit(1)

class StreamLogger:
    """
    Context manager for redirecting output to a specialized logger.
    """
    def __init__(self, tag: str = 'SYSTEM') -> None:
        self.tag = tag

    def __enter__(self) -> 'StreamLogger':
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        if exc_val:
            log_event(f"Failure detected: {exc_val}", self.tag)

    def write(self, data: str) -> None:
        if data.strip():
            log_event(data.strip(), self.tag)