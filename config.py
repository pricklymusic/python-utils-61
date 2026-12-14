import json
from typing import Any, Dict
from pathlib import Path

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any]):
        self._data = defaults

    def load(self, path: str) -> None:
        file = Path(path)
        if file.exists():
            with open(file, 'r') as f:
                loaded = json.load(f)
                self._recursive_update(self._data, loaded)

    def _recursive_update(self, base: Dict, patch: Dict) -> None:
        for key, value in patch.items():
            if isinstance(value, dict) and key in base and isinstance(base[key], dict):
                self._recursive_update(base[key], value)
            else:
                base[key] = value

    def __getattr__(self, name: str) -> Any:
        try:
            return self._data[name]
        except KeyError:
            raise AttributeError(f'Config option {name} not found')

    def __getitem__(self, name: str) -> Any:
        return self._data[name]

    def __repr__(self) -> str:
        return f'ConfigLoader({self._data})'