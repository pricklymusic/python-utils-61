import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any], env_prefix: str = "APP_") -> None:
        self._config = dict(defaults)
        self._load_env(env_prefix)

    def _load_env(self, prefix: str) -> None:
        for key in self._config:
            env_key = f"{prefix}{key.upper()}"
            if env_key in os.environ:
                val = os.environ[env_key]
                self._config[key] = self._cast(val, type(self._config[key]))

    @staticmethod
    def _cast(val: str, target_type: type) -> Any:
        if target_type is bool:
            return val.lower() in ("true", "1", "yes", "on")
        try:
            return target_type(val)
        except (ValueError, TypeError):
            return val

    def get(self, key: str, default: Any = None) -> Any:
        return self._config.get(key, default)

    def __getitem__(self, key: str) -> Any:
        return self._config[key]

    def __getattr__(self, name: str) -> Any:
        if name in self._config:
            return self._config[name]
        raise AttributeError(f"Configuration has no attribute '{name}'")
