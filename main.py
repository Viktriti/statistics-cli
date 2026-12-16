"""Точка входа консольного калькулятора статистики."""

import argparse
import logging
import math
from pathlib import Path

from src.statscli import (
    Dataset,
    Pipeline,
    create_outlier_filter,
    create_range_filter,
    create_normalizer,
)

from src.statscli.logger import setup_logging

logger = logging.getLogger(__name__)

def parse_args():
    """Создаёт интерфейс командной строки."""

    parser = argparse.ArgumentParser(
        description="Калькулятор статистических показателей"
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        type=Path,
        help="Путь к файлу с числами"
    )

    parser.add_argument(
        "-o", "--output",
        required=True,
        type=Path,
        help="Путь к файлу результата"
    )

    parser.add_argument(
        "--mode",
        required=True,
        choices=["process", "analyze", "stats"],
        help="Режим работы программы"
    )

    parser.add_argument(
        "--min-value",
        type=float,
        help="Минимальное допустимое значение"
    )

    parser.add_argument(
        "--max-value",
        type=float,
        help="Максимальное допустимое значение"
    )

    parser.add_argument(
        "--outlier-threshold",
        type=float,
        help="Порог удаления выбросов"
    )

    parser.add_argument(
        "--normalize",
        choices=["minmax", "zscore"],
        help="Метод нормализации"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Подробное логирование"
    )

    return parser.parse_args()

def build_transforms(args):
    """Создаёт список преобразователей по аргументам CLI."""

    transforms = []

    # Проверяем, что переданные параметры являются числами.
    for value in (
        args.min_value,
        args.max_value,
        args.outlier_threshold,
    ):
        if value is not None and not math.isfinite(value):
            raise ValueError("Параметры должны быть конечными числами")

    if args.outlier_threshold is not None:
        transforms.append(
            create_outlier_filter(args.outlier_threshold)
        )

    # Если одна из границ не задана, диапазон не ограничен
    # с соответствующей стороны.
    if args.min_value is not None or args.max_value is not None:
        min_value = (
            args.min_value
            if args.min_value is not None
            else -math.inf
        )

        max_value = (
            args.max_value
            if args.max_value is not None
            else math.inf
        )

        transforms.append(
            create_range_filter(min_value, max_value)
        )

    if args.normalize is not None:
        transforms.append(
            create_normalizer(args.normalize)
        )

    return transforms

def format_statistics(stats: dict) -> str:
    """Преобразует словарь статистики в читаемый текст."""

    names = {
        "count": "Количество",
        "mean": "Среднее арифметическое",
        "median": "Медиана",
        "variance": "Дисперсия",
        "std_dev": "Стандартное отклонение",
        "min": "Минимум",
        "max": "Максимум",
        "range": "Размах",
    }

    lines = []

    for key, value in stats.items():
        lines.append(f"{names[key]}: {value:.6g}")

    return "\n".join(lines)

def main() -> int:
    """Запускает программу и возвращает код завершения."""

    args = parse_args()

    try:
        setup_logging(args.verbose)

        logger.info("Запуск программы. Режим: %s", args.mode)

        # Защищаем исходные данные от случайной перезаписи.
        if args.input.resolve() == args.output.resolve():
            raise ValueError(
                "Входной и выходной файлы должны различаться"
            )

        dataset = Dataset.from_file(args.input)
        logger.info("Загружено чисел: %d", len(dataset))

        if not dataset:
            raise ValueError("Входной файл не содержит чисел")

        transforms = build_transforms(args)

        if args.mode == "stats":
            # В режиме stats анализируются исходные данные.
            if transforms:
                raise ValueError(
                    "Для фильтрации используйте process или analyze"
                )

            result = format_statistics(dataset.statistics())

        else:
            pipeline = Pipeline(transforms)
            processed = pipeline.process(dataset.data)

            if len(processed) < len(dataset):
                logger.warning(
                    "Удалено элементов: %d",
                    len(dataset) - len(processed)
                )

            if not processed:
                raise ValueError("После фильтрации не осталось данных")

            if args.mode == "process":
                # Сохраняем обработанные числовые значения.
                result = "\n".join(
                    str(value) for value in processed.data
                )

            else:
                # Анализируем данные после преобразований.
                result = format_statistics(processed.statistics())

        # Создаём выходную папку, если она отсутствует.
        args.output.parent.mkdir(parents=True, exist_ok=True)

        args.output.write_text(
            result + "\n",
            encoding="utf-8"
        )

        print(result)

        logger.info("Результат сохранён в %s", args.output)

        return 0

    except FileNotFoundError as error:
        logger.error("Файл не найден: %s", error)
        return 1

    except ValueError as error:
        logger.error("Ошибка данных или параметров: %s", error)
        return 2

    except OSError as error:
        logger.error("Ошибка работы с файлами: %s", error)
        return 3

if __name__ == "__main__":
    raise SystemExit(main())