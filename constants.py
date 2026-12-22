DEFAULT_ENCODING = 'utf-8'
MAX_RETRIES = 3
TIMEOUT_SECONDS = 30
DEFAULT_CHUNK_SIZE = 8192
SUPPORTED_FORMATS = ('json', 'yaml', 'csv', 'xml')
LOG_FORMAT = '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
MAGIC_NUMBER = 42
VERSION = '61.0.0'
ENVIRONMENT_VARIABLE_PREFIX = 'PYUTILS_'

class _ImmutableConfig:
    def __setattr__(self, name, value):
        if hasattr(self, name):
            raise AttributeError(f"Constant '{name}' cannot be reassigned.")
        super().__setattr__(name, value)

config = _ImmutableConfig()
config.DEFAULT_ENCODING = DEFAULT_ENCODING
config.MAX_RETRIES = MAX_RETRIES
config.TIMEOUT_SECONDS = TIMEOUT_SECONDS
config.DEFAULT_CHUNK_SIZE = DEFAULT_CHUNK_SIZE
config.SUPPORTED_FORMATS = SUPPORTED_FORMATS
config.LOG_FORMAT = LOG_FORMAT
config.MAGIC_NUMBER = MAGIC_NUMBER
config.VERSION = VERSION
config.ENVIRONMENT_VARIABLE_PREFIX = ENVIRONMENT_VARIABLE_PREFIX
