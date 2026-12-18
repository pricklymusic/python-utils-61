import logging
from logging.handlers import RotatingFileHandler
import sys

class CreativeFormatter(logging.Formatter):
    def format(self, record):
        record.msg = f"⚡ [{record.levelname}] → {record.msg}"
        return super().format(record)

def setup_logger(name='python-utils-61', log_file='app.log', max_bytes=1048576, backup_count=3):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    if logger.hasHandlers():
        logger.handlers.clear()
    
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(CreativeFormatter('%(asctime)s %(message)s', datefmt='%H:%M:%S'))
    
    file_handler = RotatingFileHandler(log_file, maxBytes=max_bytes, backupCount=backup_count)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter('%(asctime)s | %(levelname)s | %(name)s | %(message)s'))
    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    return logger

log = setup_logger()
