"""
Model evaluation metrics module for ML Project.

This module provides comprehensive metrics for model evaluation.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, Optional
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, mean_squared_error, mean_absolute_error, r2_score
)
from src.utils import get_logger

logger = get_logger(__name__)


class MetricsCalculator:
    """
    Calculate various evaluation metrics.
    
    Supported metrics:
    - Classification: accuracy, precision, recall, F1, ROC-AUC
    - Regression: MSE, MAE, RMSE, R²
    
    TODO: Implement custom metric support
    TODO: Implement metric comparison utilities
    TODO: Add metric visualization
    TODO: Implement metric trend tracking
    """
    
    def __init__(self):
        """Initialize MetricsCalculator."""
        self.metrics = {}
    
    def calculate_classification_metrics(
        self,
        y_true: np.ndarray,
        y_pred: np.ndarray,
        y_proba: Optional[np.ndarray] = None,
        average: str = 'weighted'
    ) -> Dict[str, float]:
        """
        Calculate classification metrics.
        
        Args:
            y_true (np.ndarray): True labels.
            y_pred (np.ndarray): Predicted labels.
            y_proba (np.ndarray, optional): Prediction probabilities.
            average (str): Averaging method for multi-class.
            
        Returns:
            Dict: Metrics dictionary.
            
        TODO: Add more metrics (specificity, sensitivity, etc.)
        """
        metrics = {
            'accuracy': accuracy_score(y_true, y_pred),
            'precision': precision_score(y_true, y_pred, average=average, zero_division=0),
            'recall': recall_score(y_true, y_pred, average=average, zero_division=0),
            'f1': f1_score(y_true, y_pred, average=average, zero_division=0),
        }
        
        # Add ROC-AUC if probabilities available
        if y_proba is not None and len(np.unique(y_true)) == 2:
            try:
                metrics['roc_auc'] = roc_auc_score(y_true, y_proba[:, 1])
            except Exception as e:
                logger.warning(f"Could not calculate ROC-AUC: {e}")
        
        self.metrics = metrics
        logger.info(f"Classification metrics: {metrics}")
        
        return metrics
    
    def calculate_regression_metrics(
        self,
        y_true: np.ndarray,
        y_pred: np.ndarray
    ) -> Dict[str, float]:
        """
        Calculate regression metrics.
        
        Args:
            y_true (np.ndarray): True values.
            y_pred (np.ndarray): Predicted values.
            
        Returns:
            Dict: Metrics dictionary.
            
        TODO: Add additional regression metrics
        """
        mse = mean_squared_error(y_true, y_pred)
        
        metrics = {
            'mse': mse,
            'rmse': np.sqrt(mse),
            'mae': mean_absolute_error(y_true, y_pred),
            'r2': r2_score(y_true, y_pred),
        }
        
        self.metrics = metrics
        logger.info(f"Regression metrics: {metrics}")
        
        return metrics
    
    def get_metrics(self) -> Dict[str, float]:
        """Get calculated metrics."""
        return self.metrics.copy()
