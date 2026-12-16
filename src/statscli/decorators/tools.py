"""Декораторы для логирования, подсчёта и измерения времени."""

import functools
import logging
import time

logger = logging.getLogger(__name__)

def log_calls(func):
    """Записывает информацию о вызове функции."""

    # wraps сохраняет имя и документацию исходной функции.
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug(
            "Вызов %s: args=%r, kwargs=%r",
            func.__name__, args, kwargs
        )

        result = func(*args, **kwargs)

        logger.debug(
            "Результат %s: %r",
            func.__name__, result
        )

        return result

    return wrapper

def count_calls(func):
    """Подсчитывает количество вызовов функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    # Счётчик создаётся один раз, а не при каждом вызове.
    wrapper.call_count = 0

    return wrapper

def measure_time(func):
    """Измеряет время выполнения функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            # finally выполняется даже при возникновении ошибки.
            elapsed = time.perf_counter() - start

            logger.debug(
                "Время выполнения %s: %.6f сек.",
                func.__name__, elapsed
            )

    return wrapper