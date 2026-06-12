"""
Missing values handling module for ML Project.

This module provides utilities for detecting and handling missing values in datasets.
Supports various strategies: mean, median, forward fill, backward fill, and removal.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from sklearn.impute import SimpleImputer
from src.utils import get_logger, PreprocessingError

logger = get_logger(__name__)


class MissingValueHandler:
    """
    Handles missing values in datasets.
    
    Strategies:
    - Mean/Median imputation
    - Forward fill / Backward fill
    - Drop rows/columns
    - Custom imputation
    
    TODO: Implement KNN imputation
    TODO: Implement MICE (Multiple Imputation by Chained Equations)
    TODO: Implement iterative imputation
    TODO: Add domain-specific imputation logic
    """
    
    def __init__(self):
        """Initialize the MissingValueHandler."""
        self.imputers = {}
        self.handled_columns = []
    
    def detect_missing_values(self, df: pd.DataFrame) -> Dict[str, float]:
        """
        Detect missing values and calculate missing ratios.
        
        Args:
            df (pd.DataFrame): Dataframe to analyze.
            
        Returns:
            Dict: Mapping of column names to missing value ratios.
        """
        missing_ratios = df.isnull().sum() / len(df)
        missing_ratios = missing_ratios[missing_ratios > 0]
        
        if len(missing_ratios) > 0:
            logger.info(f"Found missing values in columns: {missing_ratios.to_dict()}")
        
        return missing_ratios.to_dict()
    
    def handle_missing_values(
        self,
        df: pd.DataFrame,
        strategy: str = "mean",
        numeric_cols: Optional[List[str]] = None,
        drop_threshold: float = 0.5
    ) -> pd.DataFrame:
        """
        Handle missing values using specified strategy.
        
        Args:
            df (pd.DataFrame): Dataframe with missing values.
            strategy (str): Strategy to use ('mean', 'median', 'ffill', 'bfill', 'drop').
            numeric_cols (List[str], optional): Columns to apply numeric imputation.
            drop_threshold (float): Drop columns with missing ratio above threshold.
            
        Returns:
            pd.DataFrame: Dataframe with handled missing values.
            
        TODO: Implement categorical imputation strategies
        TODO: Add support for domain-specific imputation
        """
        df_copy = df.copy()
        
        # Drop columns with too many missing values
        cols_to_drop = [col for col in df_copy.columns 
                       if df_copy[col].isnull().sum() / len(df_copy) > drop_threshold]
        if cols_to_drop:
            logger.warning(f"Dropping columns with >{drop_threshold*100}% missing: {cols_to_drop}")
            df_copy.drop(columns=cols_to_drop, inplace=True)
        
        # Handle remaining missing values
        if strategy in ["mean", "median"]:
            imputer = SimpleImputer(strategy=strategy)
            numeric_cols = numeric_cols or df_copy.select_dtypes(include=[np.number]).columns
            df_copy[numeric_cols] = imputer.fit_transform(df_copy[numeric_cols])
            self.imputers['numeric'] = imputer
            logger.info(f"Applied {strategy} imputation to {len(numeric_cols)} columns")
        
        elif strategy == "ffill":
            df_copy.fillna(method='ffill', inplace=True)
            logger.info("Applied forward fill strategy")
        
        elif strategy == "bfill":
            df_copy.fillna(method='bfill', inplace=True)
            logger.info("Applied backward fill strategy")
        
        elif strategy == "drop":
            df_copy.dropna(inplace=True)
            logger.info(f"Dropped {len(df) - len(df_copy)} rows with missing values")
        
        else:
            raise PreprocessingError(f"Unknown strategy: {strategy}")
        
        self.handled_columns = numeric_cols if strategy in ["mean", "median"] else []
        
        return df_copy
    
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Apply learned imputation to new data.
        
        Args:
            df (pd.DataFrame): New dataframe to impute.
            
        Returns:
            pd.DataFrame: Imputed dataframe.
        """
        df_copy = df.copy()
        
        if 'numeric' in self.imputers:
            df_copy[self.handled_columns] = self.imputers['numeric'].transform(
                df_copy[self.handled_columns]
            )
        
        return df_copy
