import os
from logging import getLogger, Formatter, StreamHandler
from logging.handlers import RotatingFileHandler

def setup_logger(name: str = 'utils61', log_file: str = 'app.log') -> object:
    logger = getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel('DEBUG')
    fmt = Formatter('%(asctime)s | %(levelname).1s | %(name)s | %(message)s', '%H:%M:%S')
    
    c_handler = StreamHandler()
    c_handler.setLevel('INFO')
    c_handler.setFormatter(fmt)
    
    os.makedirs(os.path.dirname(os.path.abspath(log_file)), exist_ok=True)
    f_handler = RotatingFileHandler(log_file, maxBytes=1024*1024*5, backupCount=3)
    f_handler.setLevel('DEBUG')
    f_handler.setFormatter(fmt)
    
    logger.addHandler(c_handler)
    logger.addHandler(f_handler)
    return logger

log = setup_logger()
