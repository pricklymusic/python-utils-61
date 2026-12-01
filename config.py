import json
import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any]):
        self._config = defaults

    def load(self, path: str) -> None:
        if os.path.exists(path):
            with open(path, 'r') as f:
                loaded = json.load(f)
                self._config.update(loaded)

    def __getitem__(self, key: str) -> Any:
        return self._config[key]

    def __getattr__(self, name: str) -> Any:
        try:
            return self._config[name]
        except KeyError:
            raise AttributeError(f"Key '{name}' not in configuration")

    def __repr__(self) -> str:
        return f"Config(items={list(self._config.keys())})"

def get_config(path: str, defaults: Dict[str, Any]) -> ConfigLoader:
    instance = ConfigLoader(defaults)
    instance.load(path)
    return instance