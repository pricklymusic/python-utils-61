import json
import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any] = None):
        self._data = defaults or {}

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def load(self, filepath: str) -> 'ConfigLoader':
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                loaded = json.load(f)
                self._data.update({k: v for k, v in loaded.items() if v is not None})
        return self

    def __getattr__(self, item: str) -> Any:
        return self._data.get(item)

    def __repr__(self) -> str:
        return f"ConfigLoader({self._data})"

    def merge_env(self, prefix: str = "APP_") -> 'ConfigLoader':
        env_vars = {k[len(prefix):].lower(): v for k, v in os.environ.items() if k.startswith(prefix)}
        self._data.update(env_vars)
        return self

def get_config(defaults: Dict[str, Any] = None) -> ConfigLoader:
    return ConfigLoader(defaults or {})