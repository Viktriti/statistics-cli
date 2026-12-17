"""Тестирование класса Dataset."""

import pytest

from src.statscli.analyzers import Dataset
from src.statscli.factories import create_outlier_filter

def test_from_string():
    """Проверка создания объекта из строки."""
    dataset = Dataset.from_string("10 20 30")
    assert dataset.data == [10.0, 20.0, 30.0]

def test_from_file(tmp_path):
    """Проверка загрузки данных из файла."""

    # Создаём временный файл, не изменяя данные проекта.
    path = tmp_path / "numbers.txt"
    path.write_text("10\n20\n30", encoding="utf-8")

    dataset = Dataset.from_file(path)
    assert dataset.data == [10.0, 20.0, 30.0]

def test_len():
    """Проверка магического метода __len__."""
    dataset = Dataset([10, 20, 30])
    assert len(dataset) == 3

def test_str():
    """Проверка магического метода __str__."""
    dataset = Dataset([10, 20])
    assert "2 элементов" in str(dataset)

def test_str_large_dataset():
    """Проверка отображения большого набора данных."""
    dataset = Dataset(list(range(20)))
    assert "..." in str(dataset)

def test_getitem():
    """Проверка обращения к элементам по индексу."""
    dataset = Dataset([10, 20, 30])

    assert dataset[0] == 10
    assert dataset[-1] == 30

def test_call():
    """Проверка применения преобразователя к объекту."""
    dataset = Dataset([10, 20, 100])

    dataset(create_outlier_filter(50))

    assert dataset.data == [10.0, 20.0]
    assert dataset.history() == ["outlier_filter"]

def test_statistics():
    """Проверка расчёта статистических показателей."""
    dataset = Dataset([10, 20, 30])
    result = dataset.statistics()

    assert result["count"] == 3
    assert result["mean"] == 20
    assert result["median"] == 20
    assert result["variance"] == pytest.approx(66.6666667)
    assert result["std_dev"] == pytest.approx(8.1649658)
    assert result["min"] == 10
    assert result["max"] == 30
    assert result["range"] == 20

def test_empty_dataset():
    """Проверка статистики пустого набора данных."""
    dataset = Dataset([])

    with pytest.raises(ValueError):
        dataset.statistics()

def test_invalid_number():
    """Проверка обработки некорректных данных."""
    with pytest.raises(ValueError):
        Dataset.from_string("10 abc 30")

def test_non_finite_number():
    """Проверка запрета бесконечных значений."""
    with pytest.raises(ValueError):
        Dataset([10, float("inf")])

def test_data_encapsulation():
    """Проверка защиты внутренних данных объекта."""
    dataset = Dataset([10, 20])
    values = dataset.data

    values.append(100)

    # Изменение копии не должно менять исходный объект.
    assert dataset.data == [10.0, 20.0]