import logging
from logging.handlers import RotatingFileHandler
import sys

class CreativeFormatter(logging.Formatter):
    def format(self, record):
        record.msg = f"⚡ [{record.levelname}] → {record.msg}"
        return super().format(record)

def setup_logger(name: str = "python-utils-61", log_file: str = "app.log") -> logging.Logger:
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(logging.DEBUG)
    
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(CreativeFormatter('%(asctime)s %(message)s'))
    
    file_handler = RotatingFileHandler(log_file, maxBytes=1024*1024*5, backupCount=3)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter('%(asctime)s | %(levelname)s | %(name)s | %(message)s'))
    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    return logger

log = setup_logger()
