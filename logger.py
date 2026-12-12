import sys
import logging
from typing import Any, Callable

class DataValidator:
    def __init__(self, schema: dict):
        self.schema = schema

    def validate(self, item: Any) -> bool:
        return all(isinstance(item.get(k), v) for k, v in self.schema.items())

def process_stream(data_source: list, schema: dict):
    logger = logging.getLogger('python-utils-61')
    handler = logging.StreamHandler(sys.stdout)
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    
    validator = DataValidator(schema)
    
    for entry in data_source:
        try:
            if not isinstance(entry, dict) or not validator.validate(entry):
                raise ValueError(f'Invalid payload structure: {entry}')
            
            logger.info(f'Processing valid record: {entry.get("id")}')
            
        except Exception as e:
            logger.error(f'Validation interruption: {e}')

if __name__ == '__main__':
    mock_data = [{'id': 1, 'active': True}, 'corrupted', {'id': 2, 'active': False}]
    process_stream(mock_data, {'id': int, 'active': bool})