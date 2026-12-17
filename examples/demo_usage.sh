#!/usr/bin/env bash

set -e

# Переходим в корневую папку проекта.
cd "$(dirname "$0")/.."

# Фильтрация по диапазону.
python main.py -i data/values.txt -o data/output.txt --mode process --min-value 10 --max-value 20

# Анализ после удаления выбросов.
python main.py -i data/values.txt -o data/output.txt --mode analyze --outlier-threshold 50

# Статистика исходных данных.
python main.py -i data/values.txt -o data/output.txt --mode stats

# Нормализация Min-Max и подробное логирование.
python main.py -i data/values.txt -o data/output.txt --mode analyze --outlier-threshold 50 --normalize minmax --verbose