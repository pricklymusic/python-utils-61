import enum
from typing import Final, Dict, Any

class ErrorCategory(enum.IntEnum):
    RETRYABLE = 503
    FATAL = 500
    USER_ERROR = 400
    UNKNOWN = 999

    @classmethod
    def classify(cls, exception: Exception) -> 'ErrorCategory':
        mapping = {
            ConnectionError: cls.RETRYABLE,
            TimeoutError: cls.RETRYABLE,
            ValueError: cls.USER_ERROR,
            KeyError: cls.USER_ERROR,
        }
        return mapping.get(type(exception), cls.UNKNOWN)

DEFAULT_RETRY_LIMIT: Final[int] = 3
EXIT_SIGNAL_CODES: Final[set] = {0, 1, 130, 137, 143}

SAFE_DEFAULTS: Final[Dict[str, Any]] = {
    "timeout": 30,
    "retries": DEFAULT_RETRY_LIMIT,
    "log_level": "INFO",
    "fallback_mode": True
}

def get_safe_config(key: str) -> Any:
    try:
        return SAFE_DEFAULTS[key]
    except KeyError:
        return None

class SystemStatus(enum.StrEnum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    CRITICAL = "critical"
    OFFLINE = "offline"