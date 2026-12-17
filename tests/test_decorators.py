"""Тестирование декораторов."""

import logging

from src.statscli.decorators import (
    log_calls,
    count_calls,
    measure_time,
)

def test_count_calls():
    """Проверка счётчика вызовов."""

    @count_calls
    def add(a, b):
        return a + b

    assert add.call_count == 0

    assert add(2, 3) == 5
    add(4, 5)

    assert add.call_count == 2

def test_log_calls(caplog):
    """Проверка записи вызова функции в журнал."""

    @log_calls
    def square(value):
        return value ** 2

    # caplog перехватывает сообщения логирования.
    with caplog.at_level(logging.DEBUG):
        assert square(4) == 16

    assert "Вызов square" in caplog.text
    assert "Результат square" in caplog.text

def test_measure_time(caplog):
    """Проверка логирования времени выполнения."""

    @measure_time
    def multiply(a, b):
        return a * b

    with caplog.at_level(logging.DEBUG):
        assert multiply(3, 4) == 12

    assert "Время выполнения multiply" in caplog.text

def test_wraps():
    """Проверка сохранения имени и документации функции."""

    @log_calls
    @count_calls
    @measure_time
    def example():
        """Тестовая функция."""
        return 10

    assert example.__name__ == "example"
    assert example.__doc__ == "Тестовая функция."
    assert example() == 10 