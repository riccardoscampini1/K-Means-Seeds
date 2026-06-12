"""
Base model class for ML Project.

This module defines the abstract base class for all model implementations.
"""

from abc import ABC, abstractmethod
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional
from src.utils import get_logger, ModelError

logger = get_logger(__name__)


class BaseModel(ABC):
    """
    Abstract base class for all machine learning models.
    
    Defines the interface that all model implementations must follow:
    - fit(): Train the model
    - predict(): Make predictions
    - get_params(): Get model parameters
    - set_params(): Set model parameters
    
    TODO: Implement cross-validation utilities
    TODO: Implement hyperparameter validation
    TODO: Add model serialization/deserialization
    TODO: Implement prediction confidence/uncertainty
    """
    
    def __init__(self, model_name: str, hyperparameters: Optional[Dict[str, Any]] = None):
        """
        Initialize base model.
        
        Args:
            model_name (str): Name of the model.
            hyperparameters (Dict, optional): Model hyperparameters.
        """
        self.model_name = model_name
        self.hyperparameters = hyperparameters or {}
        self.model = None
        self.is_trained = False
        self.training_history = {}
    
    @abstractmethod
    def fit(self, X_train: pd.DataFrame, y_train: pd.Series) -> None:
        """
        Train the model.
        
        Args:
            X_train (pd.DataFrame): Training features.
            y_train (pd.Series): Training target.
        """
        pass
    
    @abstractmethod
    def predict(self, X_test: pd.DataFrame) -> np.ndarray:
        """
        Make predictions.
        
        Args:
            X_test (pd.DataFrame): Test features.
            
        Returns:
            np.ndarray: Predictions.
        """
        pass
    
    def predict_proba(self, X_test: pd.DataFrame) -> Optional[np.ndarray]:
        """
        Get prediction probabilities (for classification models).
        
        Args:
            X_test (pd.DataFrame): Test features.
            
        Returns:
            np.ndarray: Probability predictions (if available).
        """
        if hasattr(self.model, 'predict_proba'):
            return self.model.predict_proba(X_test)
        return None
    
    def get_params(self) -> Dict[str, Any]:
        """
        Get model parameters.
        
        Returns:
            Dict: Model parameters.
        """
        if hasattr(self.model, 'get_params'):
            return self.model.get_params()
        return self.hyperparameters.copy()
    
    def set_params(self, **params) -> None:
        """
        Set model parameters.
        
        Args:
            **params: Parameters to set.
        """
        for key, value in params.items():
            self.hyperparameters[key] = value
        
        if self.model and hasattr(self.model, 'set_params'):
            self.model.set_params(**params)
    
    def get_feature_importance(self) -> Optional[Dict[str, float]]:
        """
        Get feature importance (if available).
        
        Returns:
            Dict: Feature importance mapping.
        """
        if hasattr(self.model, 'feature_importances_'):
            return {
                'feature_importances': self.model.feature_importances_.tolist()
            }
        return None
    
    def get_model_info(self) -> Dict[str, Any]:
        """
        Get model information.
        
        Returns:
            Dict: Model information.
        """
        return {
            'model_name': self.model_name,
            'is_trained': self.is_trained,
            'hyperparameters': self.hyperparameters,
            'training_history': self.training_history,
        }
    
    def _validate_inputs(self, X: pd.DataFrame, y: Optional[pd.Series] = None) -> None:
        """
        Validate input data.
        
        Args:
            X (pd.DataFrame): Feature data.
            y (pd.Series, optional): Target data.
            
        Raises:
            ModelError: If inputs are invalid.
            
        TODO: Implement comprehensive validation
        """
        if not isinstance(X, pd.DataFrame):
            raise ModelError("X must be a pandas DataFrame")
        
        if len(X) == 0:
            raise ModelError("X cannot be empty")
        
        if y is not None and len(X) != len(y):
            raise ModelError("X and y must have the same length")
