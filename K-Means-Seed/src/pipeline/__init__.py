"""
Pipeline package for ML Project.

This package contains complete training and inference pipelines.
"""

from .training_pipeline import TrainingPipeline
from .inference_pipeline import InferencePipeline

__all__ = [
    'TrainingPipeline',
    'InferencePipeline',
]
