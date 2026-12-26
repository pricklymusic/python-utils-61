import os
import sys

DEFAULT_ENCODING: str = 'utf-8'
MAX_BUFFER_SIZE: int = 65536
TIMEOUT_SECONDS: float = 30.0

CACHE_DIR_NAME: str = '.pyutils_cache'
LOG_FORMAT_STRING: str = '%(asctime)s [%(levelname)s] %(name)s: %(message)s'

SUPPORTED_TYPES: tuple = (str, int, float, list, dict)

_ENV_PREFIX: str = 'PYUTILS61_'

def get_prefixed_env(key: str, default: str = '') -> str:
    return os.environ.get(f"{_ENV_PREFIX}{key.upper()}", default)

ACTIVE_TIMEOUT: float = float(get_prefixed_env('timeout', str(TIMEOUT_SECONDS)))
DEBUG_MODE: bool = get_prefixed_env('debug', 'false').lower() in ('true', '1', 'yes')
