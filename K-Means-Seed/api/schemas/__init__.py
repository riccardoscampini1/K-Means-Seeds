"""
Schemas package for ML Project API.

This package contains request and response schemas.
"""

from .request import PredictionRequest, TrainingRequest, ModelConfigRequest
from .response import PredictionResponse, TrainingResponse, HealthResponse, ErrorResponse

__all__ = [
    'PredictionRequest',
    'TrainingRequest',
    'ModelConfigRequest',
    'PredictionResponse',
    'TrainingResponse',
    'HealthResponse',
    'ErrorResponse',
]
