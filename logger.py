import logging
from logging.handlers import RotatingFileHandler
import sys

class CreativeFormatter(logging.Formatter):
    EMOJIS = {logging.DEBUG: '\U0001f41e', logging.INFO: '\u2728', logging.WARNING: '\u26a0\ufe0f', logging.ERROR: '\U0001f4a5', logging.CRITICAL: '\U0001f480'}
    def format(self, record):
        record.emoji = self.EMOJIS.get(record.levelno, '\U0001f4ac')
        return super().format(record)

def setup_logger(name: str, log_file: str, max_bytes: int = 1048576, backup_count: int = 3) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    if logger.handlers:
        return logger
    file_handler = RotatingFileHandler(log_file, maxBytes=max_bytes, backupCount=backup_count)
    file_handler.setLevel(logging.DEBUG)
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setLevel(logging.INFO)
    fmt = '%(asctime)s | %(emoji)s | %(name)s | %(levelname)s | %(message)s'
    formatter = CreativeFormatter(fmt)
    file_handler.setFormatter(formatter)
    stream_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    return logger
