import os
from typing import Any, Dict, TypeVar, Callable

T = TypeVar('T', bound=Any)

class ConfigNode(dict):
    def __getattr__(self, key: str) -> Any:
        try:
            value = self[key]
            return ConfigNode(value) if isinstance(value, dict) else value
        except KeyError as e:
            raise AttributeError(e)

class ConfigurationLoader:
    def __init__(self, defaults: Dict[str, Any], env_prefix: str = "APP_"):
        self._config = ConfigNode(defaults)
        self._env_prefix = env_prefix
        self._hydrate_from_env()

    def _hydrate_from_env(self) -> None:
        stack = [(self._config, self._env_prefix)]
        while stack:
            current, prefix = stack.pop()
            for k, v in current.items():
                env_key = f"{prefix}{k.upper()"
                if isinstance(v, dict):
                    stack.append((v, f"{env_key}_"))
                else:
                    env_val = os.getenv(env_key)
                    if env_val is not None:
                        current[k] = self._coerce(env_val, type(v))

    @staticmethod
    def _coerce(val: str, target_type: Callable) -> Any:
        if target_type is bool:
            return val.lower() in ('true', '1', 'yes', 'on')
        try:
            return target_type(val)
        except (ValueError, TypeError):
            return val

    @property
    def data(self) -> ConfigNode:
        return self._config

def load_config(defaults: Dict[str, Any], prefix: str = "APP_") -> ConfigNode:
    return ConfigurationLoader(defaults, prefix).data