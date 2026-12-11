import sys
import time
from functools import lru_cache

class FastLogger:
    """High-throughput logging via buffered string aggregation"""
    def __init__(self, flush_interval=0.5):
        self._buffer = []
        self._last_flush = time.time()
        self._interval = flush_interval

    @lru_cache(maxsize=128)
    def _format_level(self, level: str) -> str:
        return f"[{level.upper()}] "

    def log(self, level: str, message: str):
        formatted = f"{self._format_level(level)}{time.strftime('%H:%M:%S')} - {message}\n"
        self._buffer.append(formatted)
        
        if time.time() - self._last_flush > self._interval:
            self.flush()

    def flush(self):
        if not self._buffer:
            return
        sys.stdout.write("".join(self._buffer))
        sys.stdout.flush()
        self._buffer.clear()
        self._last_flush = time.time()

    def __del__(self):
        self.flush()

logger = FastLogger()