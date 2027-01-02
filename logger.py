import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logger(name='app_logger', log_file='app.log', max_bytes=1024*1024, backup_count=3):
    class CreativeFormatter(logging.Formatter):
        def format(self, record):
            prefix = '>>>' if record.levelno < 30 else '!!!'
            return f'{prefix} [{record.levelname}] {record.msg}'

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        handler = RotatingFileHandler(
            log_file, 
            maxBytes=max_bytes, 
            backupCount=backup_count
        )
        handler.setFormatter(CreativeFormatter())
        logger.addHandler(handler)
        
        console = logging.StreamHandler()
        console.setFormatter(CreativeFormatter())
        logger.addHandler(console)

    return logger

if __name__ == '__main__':
    log = setup_logger()
    log.info('System initialization complete')