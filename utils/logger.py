"""
utils/logger.py
DexB4AI File Logger
"""

import logging
import os

from config.settings import ENABLE_LOG_FILE, LOG_FILE


def get_logger(name="DexB4AI"):

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    stream = logging.StreamHandler()
    stream.setFormatter(formatter)
    logger.addHandler(stream)

    if ENABLE_LOG_FILE:

        os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

        file_handler = logging.FileHandler(LOG_FILE)

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger
