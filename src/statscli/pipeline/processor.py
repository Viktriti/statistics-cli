"""Конвейер последовательной обработки числовых данных."""

import logging
from collections.abc import Callable

from ..analyzers import Dataset

logger = logging.getLogger(__name__)

class Pipeline:
    """Последовательно применяет преобразователи к данным."""

    def __init__(self, transforms: list[Callable]):
        self._transforms = list(transforms)

    def __len__(self) -> int:
        return len(self._transforms)

    def __iter__(self):
        return iter(self._transforms)

    def process(self, data: list[float]) -> Dataset:
        """Обрабатывает данные и возвращает объект Dataset."""

        dataset = Dataset(data)

        logger.info("Начало обработки: %d элементов", len(dataset))

        for transform in self._transforms:
            # Каждый следующий преобразователь получает
            # результат предыдущего шага.
            dataset(transform)

            logger.info(
                "Выполнен %s: осталось %d элементов",
                transform.__name__, len(dataset)
            )

            logger.debug(
                "Промежуточные данные: %s",
                dataset.data
            )

        logger.info("Обработка завершена")

        return dataset