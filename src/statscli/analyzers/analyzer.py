"""Класс набора данных и расчёт статистических показателей."""

import math
import logging
from pathlib import Path
from statistics import mean, median, pvariance
from collections.abc import Callable

from ..decorators import log_calls, count_calls, measure_time

# Создаём логгер для записи событий данного модуля.
logger = logging.getLogger(__name__)

class Dataset:
    """Хранит и обрабатывает набор числовых данных."""

    def __init__(self, data: list[float]):
        self._data = [float(value) for value in data]

        self._history = []

        # Проверяем, что все числа конечные.
        # Запрещаем бесконечность и неопределённые значения NaN.
        if not all(math.isfinite(value) for value in self._data):
            raise ValueError("Данные должны содержать конечные числа")

    @property
    def data(self) -> list[float]:
        # Свойство позволяет получать данные без вызова метода.
        return self._data.copy()

    @classmethod
    def from_file(cls, path: str | Path):
        # Альтернативный способ создания объекта из файла.
        # utf-8-sig позволяет читать UTF-8 с BOM и без него.
        text = Path(path).read_text(encoding="utf-8-sig")
        return cls.from_string(text)

    @classmethod
    def from_string(cls, text: str):
        values = [float(value) for value in text.split()]

        # cls создаём экземпляр текущего класса Dataset.
        return cls(values)

    def __len__(self) -> int:
        # Магический метод позволяет использовать len(dataset).
        return len(self._data)

    def __str__(self) -> str:
        if len(self._data) > 10:
            preview = f"{self._data[:5]} ..."
        else:
            preview = str(self._data)

        return f"Dataset: {len(self)} элементов, {preview}"

    def __getitem__(self, index):
        # Позволяет обращаться к данным по индексу: dataset[0].
        return self._data[index]

    def __call__(self, transformer: Callable):
        # Позволяет вызывать объект как функцию.
        # transformer — функция преобразования данных,
        result = transformer(self.data)

        # Создаём временный объект для проверки новых данных. Если данные некорректны, исходный объект не изменится.
        new_dataset = self.__class__(result)
        self._data = new_dataset.data

        self._history.append(transformer.__name__)

        # Записываем информацию о преобразовании в журнал.
        logger.debug(
            "Применён преобразователь %s",
            transformer.__name__
        )

        return self

    def history(self) -> list[str]:
        # Возвращаем копию истории преобразований.
        return self._history.copy()

    # count_calls — подсчитывает количество вызовов
    # log_calls — записывает вызовы и результаты в журнал
    # measure_time — измеряет время выполнения метода
    @count_calls
    @log_calls
    @measure_time
    def statistics(self) -> dict:
        """Рассчитывает основные статистические показатели."""

        # Для пустого набора вычислить статистику невозможно.
        if not self._data:
            raise ValueError("Невозможно анализировать пустые данные")

        values = self._data

        # Сохраняем минимальное и максимальное значения,
        min_value = min(values)
        max_value = max(values)

        # ОПТИМИЗАЦИЯ:
        variance = pvariance(values)

        # Стандартное отклонение равно квадратному корню
        # из дисперсии. Используем уже полученный результат,
        # чтобы избежать повторной обработки списка чисел.
        std_dev = math.sqrt(variance)

        # Возвращаем статистические показатели в словаре.
        return {
            "count": len(values),
            "mean": mean(values),
            "median": median(values),
            "variance": variance,       # Дисперсия
            "std_dev": std_dev,     #Стандартное отклонение
            "min": min_value,
            "max": max_value,
            "range": max_value - min_value,  # Размах
        }