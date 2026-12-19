import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

class LoggerSetup:
    def __init__(self, name='app_logger', log_file='app.log'):
        self.name = name
        self.log_file = Path(log_file)

    def get_logger(self, max_bytes=1048576, backup_count=3):
        logger = logging.getLogger(self.name)
        logger.setLevel(logging.DEBUG)
        
        if not logger.handlers:
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            
            handler = RotatingFileHandler(
                self.log_file, 
                maxBytes=max_bytes, 
                backupCount=backup_count
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
            console = logging.StreamHandler()
            console.setFormatter(formatter)
            logger.addHandler(console)
            
        return logger

if __name__ == '__main__':
    setup = LoggerSetup()
    log = setup.get_logger()
    log.info('logger initialization sequence complete')