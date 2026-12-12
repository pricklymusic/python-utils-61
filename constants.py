import enum
import os
from typing import Final

class AppStatus(enum.IntEnum):
    IDLE = 0
    ACTIVE = 1
    ERROR = 2
    SHUTDOWN = 3

class EnvironmentConfig:
    def __init__(self):
        self.LOG_LEVEL: Final = os.getenv('LOG_LEVEL', 'INFO')
        self.MAX_RETRIES: Final = int(os.getenv('MAX_RETRIES', '3'))
        self.TIMEOUT: Final = float(os.getenv('TIMEOUT', '30.0'))

# Dynamic registry pattern for utility instances
class Registry:
    _data = {}

    @classmethod
    def register(cls, key, value):
        cls._data[key] = value

    @classmethod
    def get(cls, key, default=None):
        return cls._data.get(key, default)

# Singleton-like configuration exposure
config = EnvironmentConfig()

def get_app_identity():
    return {
        'name': 'python-utils-61',
        'version': '1.0.4',
        'protocol': 'v2-internal'
    }