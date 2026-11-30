from typing import Any, Dict, List, Union
from functools import reduce

def deep_accessor(data: Union[Dict, List], path: str, default: Any = None) -> Any:
    """
    Traverses nested structures using dot-notation. 
    Example: 'users.0.name' resolves to data['users'][0]['name']
    """
    keys = path.split('.')
    try:
        return reduce(_get_item, keys, data)
    except (KeyError, IndexError, TypeError, ValueError):
        return default

def _get_item(obj: Any, key: str) -> Any:
    if isinstance(obj, list):
        return obj[int(key)]
    return obj.get(key)

def sanitize_payload(data: Any, sensitive_keys: List[str] = None) -> Any:
    """
    Recursively scrubs sensitive keys from dictionaries or lists.
    """
    if sensitive_keys is None:
        sensitive_keys = ['password', 'secret', 'token', 'auth']
    
    if isinstance(data, dict):
        return {
            k: ('***' if k.lower() in sensitive_keys else sanitize_payload(v, sensitive_keys))
            for k, v in data.items()
        }
    if isinstance(data, list):
        return [sanitize_payload(i, sensitive_keys) for i in data]
    return data

def batch_process(items: List[Any], chunk_size: int = 5):
    """
    Generator for breaking down data into chunks.
    """
    for i in range(0, len(items), chunk_size):
        yield items[i:i + chunk_size]