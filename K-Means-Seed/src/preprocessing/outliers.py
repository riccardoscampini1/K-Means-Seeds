"""
Outlier detection and handling module for ML Project.

This module provides utilities for detecting and handling outliers using various methods.
Supports IQR, Z-score, Isolation Forest, and other detection methods.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
from sklearn.ensemble import IsolationForest
from src.utils import get_logger, PreprocessingError

logger = get_logger(__name__)


class OutlierHandler:
    """
    Handles detection and removal of outliers.
    
    Methods:
    - IQR (Interquartile Range)
    - Z-score
    - Isolation Forest
    - Local Outlier Factor (LOF)
    
    TODO: Implement LOF detection
    TODO: Implement DBSCAN-based detection
    TODO: Add domain-specific outlier rules
    TODO: Implement outlier visualization utilities
    TODO: Add support for multivariate outlier detection
    """
    
    def __init__(self):
        """Initialize the OutlierHandler."""
        self.outlier_indices = {}
        self.bounds = {}
    
    def detect_iqr(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None,
        multiplier: float = 1.5
    ) -> Tuple[pd.DataFrame, Dict[str, List[int]]]:
        """
        Detect outliers using Interquartile Range (IQR) method.
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to check.
            multiplier (float): IQR multiplier for bounds (default: 1.5).
            
        Returns:
            Tuple: (dataframe_without_outliers, outlier_indices)
            
        TODO: Implement bounds capping instead of removal
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['number']).columns.tolist()
        
        logger.info(f"Detecting outliers using IQR method on {len(columns)} columns")
        
        outliers = {}
        for col in columns:
            Q1 = df_copy[col].quantile(0.25)
            Q3 = df_copy[col].quantile(0.75)
            IQR = Q3 - Q1
            
            lower_bound = Q1 - multiplier * IQR
            upper_bound = Q3 + multiplier * IQR
            self.bounds[col] = (lower_bound, upper_bound)
            
            outlier_mask = (df_copy[col] < lower_bound) | (df_copy[col] > upper_bound)
            outlier_indices = df_copy[outlier_mask].index.tolist()
            
            if outlier_indices:
                outliers[col] = outlier_indices
                logger.info(f"Column '{col}': Found {len(outlier_indices)} outliers")
        
        # Remove rows with outliers
        all_outlier_indices = set()
        for col_outliers in outliers.values():
            all_outlier_indices.update(col_outliers)
        
        df_clean = df_copy.drop(index=list(all_outlier_indices))
        self.outlier_indices['iqr'] = list(all_outlier_indices)
        
        logger.info(f"Removed {len(all_outlier_indices)} rows with outliers")
        
        return df_clean, outliers
    
    def detect_zscore(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None,
        threshold: float = 3.0
    ) -> Tuple[pd.DataFrame, Dict[str, List[int]]]:
        """
        Detect outliers using Z-score method.
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to check.
            threshold (float): Z-score threshold (default: 3.0).
            
        Returns:
            Tuple: (dataframe_without_outliers, outlier_indices)
            
        TODO: Support custom z-score thresholds per column
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['number']).columns.tolist()
        
        logger.info(f"Detecting outliers using Z-score method on {len(columns)} columns")
        
        from scipy import stats
        
        outliers = {}
        all_outlier_indices = set()
        
        for col in columns:
            z_scores = np.abs(stats.zscore(df_copy[col].dropna()))
            outlier_mask = z_scores > threshold
            outlier_indices = df_copy[outlier_mask].index.tolist()
            
            if outlier_indices:
                outliers[col] = outlier_indices
                all_outlier_indices.update(outlier_indices)
                logger.info(f"Column '{col}': Found {len(outlier_indices)} outliers")
        
        df_clean = df_copy.drop(index=list(all_outlier_indices))
        self.outlier_indices['zscore'] = list(all_outlier_indices)
        
        return df_clean, outliers
    
    def detect_isolation_forest(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None,
        contamination: float = 0.1
    ) -> Tuple[pd.DataFrame, np.ndarray]:
        """
        Detect outliers using Isolation Forest.
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to use.
            contamination (float): Expected proportion of outliers.
            
        Returns:
            Tuple: (dataframe_without_outliers, outlier_predictions)
            
        TODO: Implement anomaly scores for outlier ranking
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['number']).columns.tolist()
        
        logger.info(f"Detecting outliers using Isolation Forest on {len(columns)} columns")
        
        iso_forest = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        
        predictions = iso_forest.fit_predict(df_copy[columns])
        outlier_mask = predictions == -1
        outlier_indices = df_copy[outlier_mask].index.tolist()
        
        logger.info(f"Found {len(outlier_indices)} outliers")
        
        df_clean = df_copy[~outlier_mask]
        self.outlier_indices['isolation_forest'] = outlier_indices
        
        return df_clean, predictions
