"""
Response schemas for ML Project API.

This module defines response body schemas for API endpoints.
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional


@dataclass
class PredictionResponse:
    """Response schema for prediction endpoint."""
    
    predictions: List[Any]
    probabilities: Optional[List[List[float]]] = None
    confidence: Optional[List[float]] = None
    model_name: Optional[str] = None
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'predictions': self.predictions,
            'probabilities': self.probabilities,
            'confidence': self.confidence,
            'model_name': self.model_name,
        }
    
    # TODO: Implement response serialization
    # TODO: Add response validation
    # TODO: Implement schema documentation


@dataclass
class TrainingResponse:
    """Response schema for training endpoint."""
    
    status: str
    model_name: str
    metrics: Dict[str, float]
    message: str
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'status': self.status,
            'model_name': self.model_name,
            'metrics': self.metrics,
            'message': self.message,
        }
    
    # TODO: Implement detailed response structure
    # TODO: Add training progress tracking
    # TODO: Implement response time tracking


@dataclass
class HealthResponse:
    """Response schema for health check endpoint."""
    
    status: str
    timestamp: str
    version: str = "1.0.0"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'status': self.status,
            'timestamp': self.timestamp,
            'version': self.version,
        }


@dataclass
class ErrorResponse:
    """Response schema for error responses."""
    
    error: str
    message: str
    code: int
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'error': self.error,
            'message': self.message,
            'code': self.code,
        }
