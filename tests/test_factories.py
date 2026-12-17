"""Тестирование фабрик-замыканий."""

import pytest

from src.statscli.factories import (
    create_outlier_filter,
    create_normalizer,
    create_range_filter,
    create_pipeline,
)

def test_outlier_filter():
    """Проверка удаления выбросов."""
    transform = create_outlier_filter(50)
    assert transform([12.5, 100.0, 15.3]) == [12.5, 15.3]

def test_outlier_negative():
    """Проверка фильтрации отрицательных выбросов."""
    transform = create_outlier_filter(50)
    assert transform([-100, -10, 10]) == [-10, 10]

def test_outlier_invalid_threshold():
    """Проверка недопустимого порога."""
    with pytest.raises(ValueError):
        create_outlier_filter(-5)

def test_independent_closures():
    """Проверка независимости двух замыканий."""
    first = create_outlier_filter(10)
    second = create_outlier_filter(50)

    assert first([5, 20, 100]) == [5]
    assert second([5, 20, 100]) == [5, 20]

def test_range_filter():
    """Проверка фильтрации по диапазону."""
    transform = create_range_filter(10, 20)
    assert transform([5, 10, 15, 20, 25]) == [10, 15, 20]

def test_invalid_range():
    """Проверка неправильного диапазона."""
    with pytest.raises(ValueError):
        create_range_filter(20, 10)

def test_minmax_normalization():
    """Проверка нормализации Min-Max."""
    transform = create_normalizer("minmax")
    assert transform([10, 20, 30]) == [0.0, 0.5, 1.0]

def test_minmax_equal_values():
    """Проверка нормализации одинаковых чисел."""
    transform = create_normalizer("minmax")
    assert transform([5, 5, 5]) == [0.0, 0.0, 0.0]

def test_zscore_normalization():
    """Проверка нормализации Z-score."""
    transform = create_normalizer("zscore")
    result = transform([10, 20, 30])

    # Сравниваем дробные числа с допустимой погрешностью.
    assert result == pytest.approx(
        [-1.22474487, 0.0, 1.22474487]
    )

def test_zscore_equal_values():
    """Проверка Z-score для одинаковых чисел."""
    transform = create_normalizer("zscore")
    assert transform([5, 5]) == [0.0, 0.0]

def test_empty_normalization():
    """Проверка обработки пустого списка."""
    transform = create_normalizer("minmax")
    assert transform([]) == []

def test_invalid_normalization():
    """Проверка неизвестного метода нормализации."""
    with pytest.raises(ValueError):
        create_normalizer("unknown")

def test_create_pipeline():
    """Проверка последовательного применения функций."""
    pipeline = create_pipeline([
        create_outlier_filter(50),
        create_normalizer("minmax"),
    ])

    assert pipeline([10, 20, 30, 100]) == [0.0, 0.5, 1.0]