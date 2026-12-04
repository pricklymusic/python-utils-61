import re
from typing import Any, Callable, Dict, Optional

def compose_validator(*validators: Callable[[Any], bool]) -> Callable[[Any], bool]:
    return lambda x: all(v(x) for v in validators)

def matches_regex(pattern: str) -> Callable[[str], bool]:
    compiled = re.compile(pattern)
    return lambda x: bool(compiled.fullmatch(str(x)))

def range_inclusive(low: float, high: float) -> Callable[[float], bool]:
    return lambda x: low <= float(x) <= high

class DataSchema:
    def __init__(self, rules: Dict[str, Callable[[Any], bool]]):
        self.rules = rules

    def validate(self, data: Dict[str, Any]) -> Dict[str, bool]:
        return {k: self.rules[k](data.get(k)) for k in self.rules}

def is_email(val: Any) -> bool:
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return matches_regex(pattern)(val)

def is_non_empty_string(val: Any) -> bool:
    return isinstance(val, str) and len(val.strip()) > 0

validation_registry = {
    'email': is_email,
    'text': is_non_empty_string,
    'age_adult': range_inclusive(18, 120)
}