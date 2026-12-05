import os
import json
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any]):
        self._data = defaults

    def load_from_env(self, prefix: str = 'APP_'):
        for key in self._data:
            env_val = os.getenv(f"{prefix}{key.upper()}")
            if env_val:
                self._data[key] = type(self._data[key])(env_val)

    def load_from_json(self, path: str):
        if os.path.exists(path):
            with open(path, 'r') as f:
                self._data.update(json.load(f))

    def __getitem__(self, key: str) -> Any:
        return self._data[key]

    def __getattr__(self, name: str) -> Any:
        return self._data.get(name)

def create_config(defaults: Dict[str, Any]) -> ConfigLoader:
    instance = ConfigLoader(defaults)
    return instance

if __name__ == '__main__':
    cfg = create_config({'host': '127.0.0.1', 'port': 8080})
    cfg.load_from_env()
    print(f"Active configuration: {cfg.host}:{cfg.port}")