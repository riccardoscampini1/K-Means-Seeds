"""
Request schemas for ML Project API.

This module defines request body validation schemas for API endpoints.
"""

from dataclasses import dataclass
from typing import List, Optional, Dict, Any


@dataclass
class PredictionRequest:
    """Request schema for prediction endpoint."""
    
    features: Dict[str, Any]
    
    def to_dict(self):
        """Convert to dictionary."""
        return {'features': self.features}
    
    # TODO: Implement Pydantic validation
    # TODO: Add custom validators
    # TODO: Implement field documentation


@dataclass
class TrainingRequest:
    """Request schema for training endpoint."""
    
    data_path: str
    target_column: str
    model_type: str = "random_forest"
    config: Optional[Dict[str, Any]] = None
    
    # TODO: Implement advanced validation
    # TODO: Add parameter constraints
    # TODO: Implement schema evolution


@dataclass
class ModelConfigRequest:
    """Request schema for model configuration."""
    
    hyperparameters: Dict[str, Any]
    preprocessing_config: Optional[Dict[str, Any]] = None
    
    # TODO: Implement hyperparameter validation
    # TODO: Add parameter bounds checking
