import logging
import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv


load_dotenv()


@dataclass
class AppConfig:
    database_url: str
    default_input_path: Optional[str]
    log_level: str


def load_config() -> AppConfig:
    database_url = os.getenv("DB_URL", "sqlite:///local.db")
    default_input_path = os.getenv("INPUT_PATH")
    log_level = os.getenv("LOG_LEVEL", "INFO")
    return AppConfig(database_url=database_url, default_input_path=default_input_path, log_level=log_level)


def get_logger(name: str, level: Optional[str] = None) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    level_to_set = (level or os.getenv("LOG_LEVEL", "INFO")).upper()
    logger.setLevel(level_to_set)
    return logger


