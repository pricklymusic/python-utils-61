import logging
from logging.handlers import RotatingFileHandler
import os

class LoggerSetup:
    def __init__(self, name='app', path='app.log', size=1024*1024, count=5):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(name)s | %(message)s'
        )

        # Creative wrapper to avoid duplicate handlers
        if not self.logger.handlers:
            file_handler = RotatingFileHandler(
                path, 
                maxBytes=size, 
                backupCount=count
            )
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)

            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)

    def get_logger(self):
        return self.logger

def setup_logging(name='root'):
    return LoggerSetup(name=name).get_logger()