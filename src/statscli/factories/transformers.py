"""Фабрики преобразователей числовых данных."""

import math
from statistics import mean, pstdev
from collections.abc import Callable

def create_outlier_filter(threshold: float) -> Callable:
    """Создаёт фильтр выбросов по заданному порогу."""

    if not math.isfinite(threshold) or threshold <= 0:
        raise ValueError("Порог должен быть положительным числом")

    def outlier_filter(data: list[float]) -> list[float]:
        # Оставляем числа, модуль которых не превышает порог.
        return [value for value in data
                if abs(value) <= threshold]

    return outlier_filter

def create_normalizer(method: str) -> Callable:
    """Создаёт функцию нормализации числовых данных."""

    if method not in ("minmax", "zscore"):
        raise ValueError("Неизвестный метод нормализации")

    def normalizer(data: list[float]) -> list[float]:
        if not data:
            return []

        if method == "minmax":
            # Приводим значения к диапазону от 0 до 1.
            min_value = min(data)
            max_value = max(data)
            difference = max_value - min_value

            # Если все числа одинаковые, избегаем деления на ноль.
            if difference == 0:
                return [0.0 for value in data]

            return [(value - min_value) / difference
                    for value in data]

        # Z-score показывает отклонение числа от среднего
        # в единицах стандартного отклонения.
        average = mean(data)
        deviation = pstdev(data)

        if deviation == 0:
            return [0.0 for value in data]

        return [(value - average) / deviation
                for value in data]

    return normalizer

def create_range_filter(min_v: float, max_v: float) -> Callable:
    """Создаёт фильтр чисел по заданному диапазону."""

    if min_v > max_v:
        raise ValueError("Минимум не может быть больше максимума")

    def range_filter(data: list[float]) -> list[float]:
        return [value for value in data
                if min_v <= value <= max_v]

    return range_filter

def create_pipeline(transforms: list[Callable]) -> Callable:
    """Объединяет преобразователи в одну функцию."""

    # Сохраняем копию списка преобразователей в замыкании.
    transforms = list(transforms)

    def pipeline(data: list[float]) -> list[float]:
        result = list(data)

        # Результат каждого шага передаётся следующей функции.
        for transform in transforms:
            result = transform(result)

        return result

    return pipeline