"""Тестирование конвейера обработки данных."""

from src.statscli import (
    Pipeline,
    create_outlier_filter,
    create_normalizer,
    create_range_filter,
)

def test_pipeline_process():
    """Проверка последовательной обработки данных."""

    pipeline = Pipeline([
        create_outlier_filter(50),
        create_range_filter(10, 30),
        create_normalizer("minmax"),
    ])

    result = pipeline.process([5, 10, 20, 30, 100])

    assert result.data == [0.0, 0.5, 1.0]

    assert result.history() == [
        "outlier_filter",
        "range_filter",
        "normalizer",
    ]

def test_pipeline_magic_methods():
    """Проверка магических методов конвейера."""

    first = create_outlier_filter(50)
    second = create_normalizer("minmax")

    pipeline = Pipeline([first, second])

    assert len(pipeline) == 2
    assert list(pipeline) == [first, second]

def test_empty_pipeline():
    """Проверка конвейера без преобразователей."""
    pipeline = Pipeline([])
    original = [10, 20, 30]

    result = pipeline.process(original)

    assert result.data == original
    assert result.history() == []