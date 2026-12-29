import os
import logging
from logging.handlers import RotatingFileHandler

class CreativeLogFormatter(logging.Formatter):
    def format(self, record):
        record.msg = f"✨ [{record.levelname}] → {record.msg}"
        return super().format(record)

def setup_rotating_logger(name: str, log_path: str = "app.log", max_bytes: int = 5000, backup_count: int = 3) -> logging.Logger:
    os.makedirs(os.path.dirname(os.path.abspath(log_path)), exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    if not logger.handlers:
        handler = RotatingFileHandler(log_path, maxBytes=max_bytes, backupCount=backup_count)
        handler.setLevel(logging.DEBUG)
        handler.setFormatter(CreativeLogFormatter('%(asctime)s | %(message)s'))
        logger.addHandler(handler)
        
        console = logging.StreamHandler()
        console.setLevel(logging.INFO)
        console.setFormatter(CreativeLogFormatter('%(message)s'))
        logger.addHandler(console)
        
    return logger
