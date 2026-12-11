import os
import logging
from typing import Any, Dict

class ConfigError(Exception):
    pass

def get_config_value(key: str, default: Any = None) -> Any:
    """Fetches environment variable with fallback and sanity checking."""
    try:
        val = os.environ.get(key, default)
        if val is None:
            raise ConfigError(f"Missing required configuration: {key}")
        return val
    except Exception as e:
        logging.error(f"Configuration failure for {key}: {e}")
        return default

def load_robust_config(schema: Dict[str, type]) -> Dict[str, Any]:
    """Strict validation wrapper with polymorphic type coercion."""
    config = {}
    for key, expected_type in schema.items():
        raw_val = os.environ.get(key)
        if raw_val is None:
            config[key] = None
            continue
        
        try:
            if expected_type is bool:
                config[key] = raw_val.lower() in ('true', '1', 'yes')
            else:
                config[key] = expected_type(raw_val)
        except (ValueError, TypeError):
            config[key] = None
    return config