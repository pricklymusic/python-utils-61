import collections.abc
from typing import Any, Dict, List, Union

def deep_flatten(data: Any, prefix: str = '', sep: str = '.') -> Dict[str, Any]:
    """Flattens nested dicts and lists into dot-notation keys."""
    items = {}
    if isinstance(data, dict):
        for key, value in data.items():
            new_key = f"{prefix}{sep}{key}" if prefix else key
            items.update(deep_flatten(value, new_key, sep))
    elif isinstance(data, (list, tuple)):
        for idx, value in enumerate(data):
            new_key = f"{prefix}[{idx}]"
            items.update(deep_flatten(value, new_key, sep))
    else:
        items[prefix] = data
    return items

def sanitize_payload(data: Any, sensitive_keys: List[str] = None) -> Any:
    """Recursively masks sensitive keys in data structures."""
    sensitive_keys = sensitive_keys or ['password', 'secret', 'token']
    if isinstance(data, dict):
        return {
            k: ('***' if k.lower() in sensitive_keys else sanitize_payload(v, sensitive_keys))
            for k, v in data.items()
        }
    if isinstance(data, list):
        return [sanitize_payload(i, sensitive_keys) for i in data]
    return data

def pluck(data: List[Dict], key: str, default: Any = None) -> List[Any]:
    """Extraction of specific values from list items."""
    return [d.get(key, default) for d in data if isinstance(d, dict)]