import os
import json
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any] = None):
        self._config = defaults or {}

    def load_from_json(self, path: str) -> 'ConfigLoader':
        if os.path.exists(path):
            with open(path, 'r') as f:
                self._config.update(json.load(f))
        return self

    def load_from_env(self, prefix: str = 'APP_') -> 'ConfigLoader':
        for key, value in os.environ.items():
            if key.startswith(prefix):
                clean_key = key[len(prefix):].lower()
                self._config[clean_key] = value
        return self

    def get(self, key: str, fallback: Any = None) -> Any:
        return self._config.get(key, fallback)

    def __getitem__(self, key: str) -> Any:
        return self._config[key]

    def __repr__(self) -> str:
        return f"<ConfigLoader keys={list(self._config.keys())}>"