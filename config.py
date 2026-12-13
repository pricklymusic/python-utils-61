import json
import os
from typing import Any, Dict

class ConfigLoader:
    """Dynamic dictionary configuration wrapper with fallback capabilities."""
    def __init__(self, defaults: Dict[str, Any] = None):
        self._data = defaults or {}

    def load_json(self, filepath: str) -> None:
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                self._data.update(json.load(f))

    def __getattr__(self, name: str) -> Any:
        if name in self._data:
            return self._data[name]
        raise AttributeError(f"Key '{name}' not found in configuration")

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __repr__(self) -> str:
        return f"Config(keys={list(self._data.keys())})"

def get_config(overrides: Dict[str, Any] = None) -> ConfigLoader:
    defaults = {"host": "localhost", "port": 8080, "debug": False}
    cfg = ConfigLoader(defaults)
    if overrides:
        cfg._data.update(overrides)
    return cfg