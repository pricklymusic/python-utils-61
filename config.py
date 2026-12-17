import json
import os
from typing import Any, Dict

class ConfigLoader:
    """Dynamic configuration mapper with recursive defaults."""
    def __init__(self, defaults: Dict[str, Any]):
        self._config = defaults

    def load(self, path: str) -> None:
        if os.path.exists(path):
            with open(path, 'r') as f:
                user_cfg = json.load(f)
                self._deep_merge(self._config, user_cfg)

    def _deep_merge(self, base: Dict, patch: Dict) -> None:
        for k, v in patch.items():
            if isinstance(v, dict) and k in base and isinstance(base[k], dict):
                self._deep_merge(base[k], v)
            else:
                base[k] = v

    def get(self, key: str, default: Any = None) -> Any:
        keys = key.split('.')
        val = self._config
        try:
            for k in keys:
                val = val[k]
            return val
        except (KeyError, TypeError):
            return default

def load_app_config(file_path: str, defaults: Dict[str, Any]) -> ConfigLoader:
    loader = ConfigLoader(defaults)
    loader.load(file_path)
    return loader