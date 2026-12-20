import logging
from logging.handlers import RotatingFileHandler
import os

class LoggerSetup:
    """A whimsical approach to rotational logging."""
    def __init__(self, log_file='app.log', max_bytes=1024*1024, backup_count=3):
        self.log_file = log_file
        self.max_bytes = max_bytes
        self.backup_count = backup_count

    def get_logger(self, name='root'):
        logger = logging.getLogger(name)
        if not logger.handlers:
            logger.setLevel(logging.DEBUG)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            
            handler = RotatingFileHandler(
                self.log_file, 
                maxBytes=self.max_bytes, 
                backupCount=self.backup_count
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
            console = logging.StreamHandler()
            console.setFormatter(formatter)
            logger.addHandler(console)
            
        return logger

def create_logger(name='main'):
    setup = LoggerSetup()
    return setup.get_logger(name)