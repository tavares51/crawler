import logging
import os
from logging.handlers import RotatingFileHandler

os.makedirs("logs", exist_ok=True)

blogger_logger = logging.getLogger("BloggerLogger")
blogger_logger.setLevel(logging.INFO)

formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

file_handler = RotatingFileHandler(
    "logs/blogger.log", maxBytes=5*1024*1024, backupCount=5, encoding="utf-8"
)
file_handler.setFormatter(formatter)
blogger_logger.addHandler(file_handler)

console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
blogger_logger.addHandler(console_handler)
