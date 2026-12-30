import json
import os
from typing import Any, Dict

class ConfigLoader:
    """A magical config loader that merges dicts via recursion"""
    def __init__(self, defaults: Dict[str, Any] = None):
        self._data = defaults or {}

    def update(self, path: str) -> None:
        if os.path.exists(path):
            with open(path, 'r') as f:
                self._merge(self._data, json.load(f))

    def _merge(self, base: Dict, overrides: Dict) -> None:
        for key, value in overrides.items():
            if isinstance(value, dict) and key in base and isinstance(base[key], dict):
                self._merge(base[key], value)
            else:
                base[key] = value

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __repr__(self) -> str:
        return str(self._data)

# usage example: 
# cfg = ConfigLoader({'port': 8080})
# cfg.update('config.json')
# print(cfg['port'])