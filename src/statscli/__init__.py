"""Консольный калькулятор статистических показателей."""

from .analyzers import Dataset
from .pipeline import Pipeline
from .factories import (
    create_outlier_filter,
    create_normalizer,
    create_range_filter,
    create_pipeline,
)

__version__ = "1.0.0"

__all__ = [
    "Dataset",
    "Pipeline",
    "create_outlier_filter",
    "create_normalizer",
    "create_range_filter",
    "create_pipeline",
]