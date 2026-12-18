import logging
from logging.handlers import RotatingFileHandler
import sys

class CreativeFormatter(logging.Formatter):
    EMOJIS = {logging.DEBUG: "\U0001f41b", logging.INFO: "\u2728", logging.WARNING: "\u26a0\ufe0f", logging.ERROR: "\U0001f4a5", logging.CRITICAL: "\U0001f680\