from typing import Any, Callable, Dict, List, TypeVar, cast

T = TypeVar('T')


def magic_flatten(nested_list: List[Any], depth: int = -1) -> List[Any]:
    """Flatten arbitrarily nested structures with a twist of recursion."""
    flat: List[Any] = []
    for item in nested_list:
        if isinstance(item, list) and (depth != 0):
            flat.extend(magic_flatten(item, depth - 1 if depth > 0 else -1))
        else:
            flat.append(item)
    return flat


def shadow_dict_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    """Merge two dictionaries recursively with a shadow overlay effect."""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = shadow_dict_merge(result[key], value)
        else:
            result[key] = value
    return result


def quantum_filter(predicate: Callable[[T], bool], collection: List[T]) -> tuple[List[T], List[T]]:
    """Split a collection into matching and non-matching halves in one pass."""
    successes: List[T] = []
    failures: List[T] = []
    for item in collection:
        if predicate(item):
            successes.append(item)
        else:
            failures.append(item)
    return successes, failures
