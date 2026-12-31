import functools
import logging
from typing import Callable, Any, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('python-utils-61')

class DataPipeline:
    def __init__(self):
        self._registry: Dict[str, Callable] = {}

    def register(self, key: str):
        def decorator(func: Callable):
            self._registry[key] = func
            return func
        return decorator

    def execute(self, key: str, *args, **kwargs) -> Any:
        func = self._registry.get(key)
        if not func:
            logger.error(f'no handler found for {key}')
            raise ValueError('invalid operation key')
        return func(*args, **kwargs)

    @staticmethod
    def async_wrapper(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            logger.info(f'invoking {func.__name__} with {args}')
            return func(*args, **kwargs)
        return wrapper

pipeline = DataPipeline()

@pipeline.register('transform')
@pipeline.async_wrapper
def transform_data(data: str) -> str:
    return data.strip().upper()

@pipeline.register('clean')
def clean_data(data: str) -> str:
    return ''.join(c for c in data if c.isalnum())

def process_request(key: str, payload: str) -> str:
    try:
        return pipeline.execute(key, payload)
    except Exception as e:
        logger.exception('pipeline failure')
        return str(e)