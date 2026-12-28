import enum
import sys
from typing import Any, Dict, Optional

class EdgeCaseRegistry(enum.Enum):
    FATAL_NULL = 0x0
    UNEXPECTED_NONE = 0x1
    OVERFLOW_SILENT = 0x2
    RECURSION_LIMIT_BREACH = 0x3

class FailurePolicy:
    def __init__(self):
        self._registry: Dict[EdgeCaseRegistry, Any] = {}

    def handle(self, case: EdgeCaseRegistry, payload: Any = None) -> None:
        self._registry[case] = payload
        if case == EdgeCaseRegistry.FATAL_NULL:
            sys.stderr.write(f'CRITICAL: {payload}\n')
            sys.exit(1)

    def safe_extract(self, data: Optional[Dict], key: str, fallback: Any) -> Any:
        try:
            return data[key] if data is not None else fallback
        except (TypeError, KeyError):
            self.handle(EdgeCaseRegistry.UNEXPECTED_NONE, key)
            return fallback

GLOBAL_POLICY = FailurePolicy()

MAX_RETRIES = 5
TIMEOUT_SECONDS = 30.5
VERSION = '0.6.1-patch-beta'