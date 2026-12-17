import os
import json
from typing import Any, Dict

class ConfigLoader:
    """A magical config loader that merges dicts via attribute-like access."""
    def __init__(self, defaults: Dict[str, Any]):
        self._data = defaults

    def load_from_env(self, prefix: str = "APP_") -> None:
        for key in self._data:
            env_val = os.getenv(f"{prefix}{key.upper()}")
            if env_val:
                self._data[key] = type(self._data[key])(env_val)

    def load_from_json(self, path: str) -> None:
        if os.path.exists(path):
            with open(path, 'r') as f:
                self._data.update(json.load(f))

    def __getattr__(self, name: str) -> Any:
        if name in self._data:
            return self._data[name]
        raise AttributeError(f"No config key found: {name}")

    def __repr__(self) -> str:
        return f"<ConfigLoader({list(self._data.keys())})>"

def get_config(defaults: Dict[str, Any]) -> ConfigLoader:
    return ConfigLoader(defaults)