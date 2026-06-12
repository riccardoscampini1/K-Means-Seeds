"""
Routes package for ML Project API.

This package contains all API endpoint blueprints.
"""

from .health import health_bp
from .train import train_bp
from .predict import predict_bp
from .metrics import metrics_bp

__all__ = [
    'health_bp',
    'train_bp',
    'predict_bp',
    'metrics_bp',
]
