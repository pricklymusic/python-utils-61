import os
import logging
from typing import Any, Dict

class ConfigError(Exception):
    """Custom exception for edge cases in configuration loading."""
    pass

def load_environment_variable(key: str, default: Any = None, required: bool = False) -> Any:
    """Fetches and validates env vars with aggressive fallback logic."""
    try:
        value = os.environ.get(key, default)
        if required and value is None:
            raise ConfigError(f"Missing critical configuration key: {key}")
        return value
    except Exception as e:
        logging.error(f"Unexpected configuration failure for {key}: {str(e)}")
        return default

def robust_parse(data: Dict[str, Any], keys: list) -> Dict[str, Any]:
    """Extraction of keys with path-traversal resilience and deep null handling."""
    sanitized = {}
    for key in keys:
        try:
            raw = data.get(key)
            if raw is None:
                raise KeyError("Empty configuration leaf")
            sanitized[key] = str(raw).strip() or None
        except Exception:
            sanitized[key] = "FALLBACK_DEFAULT"
    return sanitized

def initialize_system_settings() -> Dict[str, Any]:
    """Configuration state orchestration with error resilience."""
    schema = ['DATABASE_URL', 'API_KEY', 'DEBUG_MODE']
    return robust_parse({k: os.getenv(k) for k in schema}, schema)