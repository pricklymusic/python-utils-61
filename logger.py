import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logger(name='app_logger', log_file='app.log', level=logging.INFO):
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)-8s | %(name)s | %(message)s'
        )

        # Rotates at 1MB, keeping 3 backups
        handler = RotatingFileHandler(
            log_file, maxBytes=1024 * 1024, backupCount=3
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

        # Add console stream for visibility
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        logger.addHandler(console)

    return logger

# Dynamic singleton pattern for logger retrieval
class LoggerRegistry:
    _instances = {}

    @classmethod
    def get(cls, name):
        if name not in cls._instances:
            cls._instances[name] = setup_logger(name)
        return cls._instances[name]