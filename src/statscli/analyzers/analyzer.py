"""Класс набора данных и расчёт статистических показателей."""

import math
import logging
from pathlib import Path
from statistics import mean, median, pvariance, pstdev
from collections.abc import Callable

from ..decorators import log_calls, count_calls, measure_time

logger = logging.getLogger(__name__)

class Dataset:
    """Хранит и обрабатывает набор числовых данных."""

    def __init__(self, data: list[float]):
        self._data = [float(value) for value in data]
        self._history = []

        # Запрещаем бесконечность и неопределённые числа NaN.
        if not all(math.isfinite(value) for value in self._data):
            raise ValueError("Данные должны содержать конечные числа")

    @property
    def data(self) -> list[float]:
        """Возвращает копию текущих данных."""

        # Копия защищает внутренние данные от случайного изменения.
        return self._data.copy()

    @classmethod
    def from_file(cls, path: str | Path):
        """Создаёт объект из текстового файла."""

        text = Path(path).read_text(encoding="utf-8-sig")
        return cls.from_string(text)

    @classmethod
    def from_string(cls, text: str):
        """Создаёт объект из строки с числами."""

        # split разделяет числа по пробелам и переносам строк.
        values = [float(value) for value in text.split()]
        return cls(values)

    def __len__(self) -> int:
        return len(self._data)

    def __str__(self) -> str:
        if len(self._data) > 10:
            preview = f"{self._data[:5]} ..."
        else:
            preview = str(self._data)

        return f"Dataset: {len(self)} элементов, {preview}"

    def __getitem__(self, index):
        return self._data[index]

    def __call__(self, transformer: Callable):
        """Применяет преобразователь к текущим данным."""

        result = transformer(self.data)

        # Проверяем результат до изменения текущего объекта.
        new_dataset = self.__class__(result)
        self._data = new_dataset.data

        # Запоминаем имя применённого преобразователя.
        self._history.append(transformer.__name__)

        logger.debug(
            "Применён преобразователь %s",
            transformer.__name__
        )

        return self

    def history(self) -> list[str]:
        """Возвращает историю преобразований."""

        return self._history.copy()

    @count_calls
    @log_calls
    @measure_time
    def statistics(self) -> dict:
        """Рассчитывает основные статистические показатели."""

        if not self._data:
            raise ValueError("Невозможно анализировать пустые данные")

        values = self._data
        min_value = min(values)
        max_value = max(values)

        return {
            "count": len(values),
            "mean": mean(values),
            "median": median(values),
            "variance": pvariance(values),
            "std_dev": pstdev(values),
            "min": min_value,
            "max": max_value,
            "range": max_value - min_value,
        }