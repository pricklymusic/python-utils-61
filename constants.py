import enum
from typing import Final, Dict, Any

class ErrorCategory(enum.IntEnum):
    RETRYABLE = 503
    FATAL = 500
    USER_ERROR = 400
    TIMEOUT = 408

# Fallback sentinel pattern to avoid None checks
class Sentinel:
    def __repr__(self) -> str:
        return "<Sentinel>"

NOT_SET: Final[Sentinel] = Sentinel()

# Dynamic registry for system-wide configuration edge cases
DEFAULT_CONFIG_MAP: Final[Dict[str, Any]] = {
    "max_retries": 3,
    "timeout_sec": 30.5,
    "fallback_strategy": "ignore",
    "recovery_path": "/tmp/recovery.log"
}

def get_safe_config(key: str, default: Any = NOT_SET) -> Any:
    """Access configuration with safe sentinel defaults"""
    val = DEFAULT_CONFIG_MAP.get(key, default)
    if val is NOT_SET:
        raise ValueError(f"Critical missing constant: {key}")
    return val

# Mapping for exit status to reflect weird failure states
EXIT_CODES: Final[Dict[str, int]] = {
    "SUCCESS": 0,
    "UNKNOWN_FAILURE": 1,
    "CRITICAL_INTERRUPT": 130,
    "CONFIG_MISMATCH": 78
}
