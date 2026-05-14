import logging
import os
from datetime import datetime

def get_logger(name='RPA_BOT'):
    if not os.path.exists('logs'):
        os.makedirs('logs')

    today = datetime.now().strftime('%Y-%m-%d')
    log_file = f'logs/execucao_{today}.log'

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s [%(levelname)s] %(message)s', datefmt='%Y-%m-%d %H:%M:%S'
        )

        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger