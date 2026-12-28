import os
from typing import Any, Dict

class AppConfig:
    def __init__(self, prefix: str = 'APP_'):
        self._store: Dict[str, Any] = {}
        self._prefix = prefix
        self._bootstrap()

    def _bootstrap(self) -> None:
        for key, value in os.environ.items():
            if key.startswith(self._prefix):
                clean_key = key[len(self._prefix):].lower()
                self._store[clean_key] = self._type_cast(value)

    def _type_cast(self, value: str) -> Any:
        if value.lower() in ('true', 'yes'): return True
        if value.lower() in ('false', 'no'): return False
        try:
            return int(value) if value.isdigit() else float(value)
        except ValueError:
            return value

    def get(self, key: str, default: Any = None) -> Any:
        return self._store.get(key.lower(), default)

    def __getattr__(self, name: str) -> Any:
        try:
            return self._store[name.lower()]
        except KeyError:
            raise AttributeError(f'Config item {name} not found')

settings = AppConfig()