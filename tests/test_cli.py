"""Тестирование интерфейса командной строки."""

import sys
import logging

import pytest

from main import main
from src.statscli import logger

@pytest.fixture
def input_file(tmp_path):
    """Создаёт временный файл с входными данными."""
    path = tmp_path / "values.txt"
    path.write_text("10\n20\n30\n100\n", encoding="utf-8")
    return path

@pytest.fixture
def run_cli(monkeypatch, tmp_path):
    """Подготавливает аргументы командной строки."""

    # Изолируем тесты от рабочих файлов проекта.
    monkeypatch.chdir(tmp_path)

    # Сохраняем обработчики логирования pytest.
    root = logging.getLogger()
    handlers = root.handlers[:]
    level = root.level

    def run(*args):
        monkeypatch.setattr(sys, "argv", ["main.py", *args])
        return main()

    yield run

    # Восстанавливаем настройки логирования после теста.
    for handler in root.handlers[:]:
        root.removeHandler(handler)
        if handler not in handlers:
            handler.close()

    for handler in handlers:
        root.addHandler(handler)

    root.setLevel(level)

def test_process(run_cli, input_file, tmp_path):
    output = tmp_path / "output.txt"

    result = run_cli(
        "-i", str(input_file),
        "-o", str(output),
        "--mode", "process",
        "--min-value", "10",
        "--max-value", "30",
    )

    assert result == 0
    assert output.read_text(encoding="utf-8").split() == [
        "10.0", "20.0", "30.0"
    ]

def test_analyze(run_cli, input_file, tmp_path):
    output = tmp_path / "output.txt"

    result = run_cli(
        "-i", str(input_file),
        "-o", str(output),
        "--mode", "analyze",
        "--outlier-threshold", "50",
        "--normalize", "minmax",
        "--verbose",
    )

    assert result == 0
    assert "Количество: 3" in output.read_text(encoding="utf-8")

def test_stats(run_cli, input_file, tmp_path):
    output = tmp_path / "output.txt"

    result = run_cli(
        "-i", str(input_file),
        "-o", str(output),
        "--mode", "stats",
    )

    assert result == 0
    assert "Количество: 4" in output.read_text(encoding="utf-8")

def test_missing_file(run_cli):
    result = run_cli(
        "-i", "missing.txt",
        "-o", "output.txt",
        "--mode", "stats",
    )

    assert result == 1

def test_invalid_range(run_cli, input_file):
    result = run_cli(
        "-i", str(input_file),
        "-o", "output.txt",
        "--mode", "process",
        "--min-value", "30",
        "--max-value", "10",
    )

    assert result == 2

def test_empty_result(run_cli, input_file):
    result = run_cli(
        "-i", str(input_file),
        "-o", "output.txt",
        "--mode", "process",
        "--outlier-threshold", "1",
    )

    assert result == 2

def test_same_file(run_cli, input_file):
    result = run_cli(
        "-i", str(input_file),
        "-o", str(input_file),
        "--mode", "stats",
    )

    assert result == 2

def test_log_file(run_cli, input_file, tmp_path):
    result = run_cli(
        "-i", str(input_file),
        "-o", "output.txt",
        "--mode", "stats",
        "--verbose",
    )

    log_file = tmp_path / "data" / "app.log"

    assert result == 0
    assert log_file.exists()
    assert "INFO" in log_file.read_text(encoding="utf-8")
    assert "DEBUG" in log_file.read_text(encoding="utf-8")