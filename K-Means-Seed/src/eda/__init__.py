"""
EDA package for ML Project.

This package contains exploratory data analysis utilities and tools.
"""

from .univariate import UnivariateAnalysis, BivariateAnalysis, EDAPipeline
from .bivariate import BivariateAnalyzer
from .reports import ReportGenerator

__all__ = [
    'UnivariateAnalysis',
    'BivariateAnalysis',
    'EDAPipeline',
    'BivariateAnalyzer',
    'ReportGenerator',
]
