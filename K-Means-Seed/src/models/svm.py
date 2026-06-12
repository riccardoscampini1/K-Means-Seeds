"""
Support Vector Machine (SVM) model for ML Project.

This module implements SVM for classification.
"""

import pandas as pd
import numpy as np
from sklearn.svm import SVC, SVR
from typing import Dict, Any, Optional
from .base_model import BaseModel
from src.utils import get_logger, ModelTrainingError

logger = get_logger(__name__)


class SVMModel(BaseModel):
    """
    Support Vector Machine wrapper.
    
    TODO: Implement kernel optimization
    TODO: Add probability calibration
    TODO: Implement class weight balancing
    TODO: Add support for different kernels
    """
    
    def __init__(
        self,
        task_type: str = "classification",
        kernel: str = "rbf",
        hyperparameters: Optional[Dict[str, Any]] = None
    ):
        """
        Initialize SVM model.
        
        Args:
            task_type (str): 'classification' or 'regression'.
            kernel (str): Kernel type ('linear', 'rbf', 'poly', 'sigmoid').
            hyperparameters (Dict, optional): Model hyperparameters.
        """
        super().__init__("SVM", hyperparameters)
        
        default_params = {
            'kernel': kernel,
            'C': 1.0,
            'random_state': 42,
        }
        
        if hyperparameters:
            default_params.update(hyperparameters)
        
        if task_type == "classification":
            self.model = SVC(**default_params)
        elif task_type == "regression":
            self.model = SVR(**default_params)
        else:
            raise ValueError("task_type must be 'classification' or 'regression'")
        
        self.task_type = task_type
    
    def fit(self, X_train: pd.DataFrame, y_train: pd.Series) -> None:
        """Train SVM model."""
        try:
            logger.info(f"Training {self.model_name}...")
            self._validate_inputs(X_train, y_train)
            
            self.model.fit(X_train, y_train)
            self.is_trained = True
            
            logger.info(f"{self.model_name} training complete!")
        except Exception as e:
            error_msg = f"Failed to train {self.model_name}: {e}"
            logger.error(error_msg)
            raise ModelTrainingError(error_msg)
    
    def predict(self, X_test: pd.DataFrame) -> np.ndarray:
        """Make predictions."""
        if not self.is_trained:
            raise ValueError("Model not trained. Call fit() first.")
        
        try:
            logger.info(f"Making predictions with {self.model_name}...")
            self._validate_inputs(X_test)
            
            predictions = self.model.predict(X_test)
            return predictions
        except Exception as e:
            error_msg = f"Failed to make predictions: {e}"
            logger.error(error_msg)
            raise ValueError(error_msg)
