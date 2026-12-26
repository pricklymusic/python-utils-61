import logging
from logging.handlers import RotatingFileHandler
import os

class LoggerSetup:
    def __init__(self, name: str, log_file: str = "app.log", max_bytes: int = 1024 * 1024 * 5, backup_count: int = 3):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        formatter = logging.Formatter('%(asctime)s | %(levelname)-8s | %(message)s')
        
        # Creative override: file rotation with existence check
        if not self.logger.handlers:
            file_handler = RotatingFileHandler(
                log_file, 
                maxBytes=max_bytes, 
                backupCount=backup_count
            )
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)
            
            # Console output for visibility
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)

    def get_logger(self):
        return self.logger

def get_standard_logger(name: str) -> logging.Logger:
    return LoggerSetup(name).get_logger()

# Example usage block
if __name__ == '__main__':
    log = get_standard_logger('utils_logger')
    log.info('logger initialization sequence complete')