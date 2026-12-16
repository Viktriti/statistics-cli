"""Настройка логирования приложения."""

import logging
from pathlib import Path

def setup_logging(verbose: bool = False) -> None:
    """Настраивает запись логов в консоль и файл."""

    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    # Удаляем старые обработчики, чтобы записи не дублировались.
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # Консольный обработчик.
    console_handler = logging.StreamHandler()

    if verbose:
        console_handler.setLevel(logging.DEBUG)
    else:
        console_handler.setLevel(logging.INFO)

    console_handler.setFormatter(formatter)

    # Файловый обработчик сохраняет все уровни сообщений.
    file_handler = logging.FileHandler(
        log_path,
        encoding="utf-8"
    )

    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)