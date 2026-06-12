"""
Evaluation package for ML Project.

This package contains model evaluation and metrics calculation utilities.
"""

from .metrics import MetricsCalculator
from .confusion_matrix import ConfusionMatrixAnalyzer
from .roc_curve import ROCAnalyzer
from .model_comparison import ModelComparator

__all__ = [
    'MetricsCalculator',
    'ConfusionMatrixAnalyzer',
    'ROCAnalyzer',
    'ModelComparator',
]
