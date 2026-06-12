"""
Feature scaling module for ML Project.

This module provides utilities for scaling and normalizing features.
Supports StandardScaler, MinMaxScaler, RobustScaler, and other scaling methods.
"""

import pandas as pd
from typing import List, Optional
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler
from src.utils import get_logger, PreprocessingError

logger = get_logger(__name__)


class FeatureScaler:
    """
    Handles feature scaling and normalization.
    
    Scalers:
    - Standard Scaling (z-score normalization)
    - Min-Max Scaling (normalization)
    - Robust Scaling (resistant to outliers)
    - Power Scaling (Yeo-Johnson, Box-Cox)
    
    TODO: Implement power scaling methods
    TODO: Implement quantile-based scaling
    TODO: Add support for per-group scaling
    TODO: Implement scaling for time-series data
    """
    
    def __init__(self):
        """Initialize the FeatureScaler."""
        self.scaler = None
        self.scaled_columns = []
        self.scaler_type = None
    
    def scale_standard(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None
    ) -> pd.DataFrame:
        """
        Apply standard scaling (z-score normalization).
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to scale. If None, scale all numeric columns.
            
        Returns:
            pd.DataFrame: Scaled dataframe.
            
        TODO: Handle missing values before scaling
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['number']).columns.tolist()
        
        logger.info(f"Applying standard scaling to {len(columns)} columns")
        
        self.scaler = StandardScaler()
        df_copy[columns] = self.scaler.fit_transform(df_copy[columns])
        self.scaled_columns = columns
        self.scaler_type = 'standard'
        
        return df_copy
    
    def scale_minmax(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None,
        feature_range: tuple = (0, 1)
    ) -> pd.DataFrame:
        """
        Apply min-max scaling (normalization).
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to scale.
            feature_range (tuple): Range for scaled features.
            
        Returns:
            pd.DataFrame: Scaled dataframe.
            
        TODO: Support different ranges per column
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['number']).columns.tolist()
        
        logger.info(f"Applying min-max scaling to {len(columns)} columns")
        
        self.scaler = MinMaxScaler(feature_range=feature_range)
        df_copy[columns] = self.scaler.fit_transform(df_copy[columns])
        self.scaled_columns = columns
        self.scaler_type = 'minmax'
        
        return df_copy
    
    def scale_robust(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None
    ) -> pd.DataFrame:
        """
        Apply robust scaling (resistant to outliers).
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to scale.
            
        Returns:
            pd.DataFrame: Scaled dataframe.
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['number']).columns.tolist()
        
        logger.info(f"Applying robust scaling to {len(columns)} columns")
        
        self.scaler = RobustScaler()
        df_copy[columns] = self.scaler.fit_transform(df_copy[columns])
        self.scaled_columns = columns
        self.scaler_type = 'robust'
        
        return df_copy
    
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Apply learned scaling to new data.
        
        Args:
            df (pd.DataFrame): New dataframe to scale.
            
        Returns:
            pd.DataFrame: Scaled dataframe.
            
        Raises:
            PreprocessingError: If scaler not fitted yet.
        """
        if self.scaler is None:
            raise PreprocessingError("Scaler not fitted. Call fit method first.")
        
        df_copy = df.copy()
        df_copy[self.scaled_columns] = self.scaler.transform(df_copy[self.scaled_columns])
        
        return df_copy
