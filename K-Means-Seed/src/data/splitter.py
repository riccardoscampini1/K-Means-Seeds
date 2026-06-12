"""
Data splitting module for ML Project.

This module provides utilities for splitting data into train, validation, and test sets.
Supports stratified splitting for classification tasks and various splitting strategies.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from typing import Tuple, Optional, Union, List
from src.utils import get_logger

logger = get_logger(__name__)


class DataSplitter:
    """
    Handles splitting data into train, validation, and test sets.
    
    Supports:
    - Random splitting
    - Stratified splitting for classification
    - Time-based splitting for time series
    - Custom splitting strategies
    
    TODO: Implement time-series aware splitting
    TODO: Implement stratified splitting for regression
    TODO: Add support for group-based splitting (e.g., by user)
    TODO: Implement cross-validation splitting
    TODO: Add support for k-fold splitting
    """
    
    def __init__(self, random_state: int = 42):
        """
        Initialize the DataSplitter.
        
        Args:
            random_state (int): Random seed for reproducibility.
        """
        self.random_state = random_state
        self.split_info = {}
    
    def split_train_test(
        self,
        df: pd.DataFrame,
        test_size: float = 0.2,
        stratify_col: Optional[str] = None,
        shuffle: bool = True
    ) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """
        Split data into train and test sets.
        
        Args:
            df (pd.DataFrame): Data to split.
            test_size (float): Proportion of data for test set (0.0-1.0).
            stratify_col (str, optional): Column to use for stratification.
            shuffle (bool): Whether to shuffle data before splitting.
            
        Returns:
            Tuple: (train_df, test_df)
            
        TODO: Add validation for split sizes
        TODO: Add support for multiple stratification columns
        """
        stratify = df[stratify_col] if stratify_col else None
        
        train_df, test_df = train_test_split(
            df,
            test_size=test_size,
            stratify=stratify,
            random_state=self.random_state,
            shuffle=shuffle
        )
        
        logger.info(f"Split data: train={len(train_df)}, test={len(test_df)}")
        self.split_info['train_test'] = {
            'train_size': len(train_df),
            'test_size': len(test_df),
        }
        
        return train_df, test_df
    
    def split_train_val_test(
        self,
        df: pd.DataFrame,
        train_size: float = 0.7,
        val_size: float = 0.15,
        test_size: float = 0.15,
        stratify_col: Optional[str] = None,
        shuffle: bool = True
    ) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
        """
        Split data into train, validation, and test sets.
        
        Args:
            df (pd.DataFrame): Data to split.
            train_size (float): Proportion for training set.
            val_size (float): Proportion for validation set.
            test_size (float): Proportion for test set.
            stratify_col (str, optional): Column to use for stratification.
            shuffle (bool): Whether to shuffle data.
            
        Returns:
            Tuple: (train_df, val_df, test_df)
            
        TODO: Validate that sizes sum to 1.0
        TODO: Implement flexible splitting with remainder handling
        """
        # Validate proportions
        total = train_size + val_size + test_size
        if not np.isclose(total, 1.0):
            logger.warning(f"Split proportions sum to {total}, should sum to 1.0")
        
        # First split: train vs (val+test)
        temp_size = val_size + test_size
        stratify = df[stratify_col] if stratify_col else None
        
        train_df, temp_df = train_test_split(
            df,
            test_size=temp_size,
            stratify=stratify,
            random_state=self.random_state,
            shuffle=shuffle
        )
        
        # Second split: val vs test
        val_test_split = val_size / temp_size
        val_df, test_df = train_test_split(
            temp_df,
            test_size=1 - val_test_split,
            stratify=temp_df[stratify_col] if stratify_col else None,
            random_state=self.random_state,
            shuffle=shuffle
        )
        
        logger.info(
            f"Split data: train={len(train_df)}, val={len(val_df)}, test={len(test_df)}"
        )
        self.split_info['train_val_test'] = {
            'train_size': len(train_df),
            'val_size': len(val_df),
            'test_size': len(test_df),
        }
        
        return train_df, val_df, test_df
    
    def get_split_info(self) -> dict:
        """
        Get information about the last split operation.
        
        Returns:
            dict: Split information.
        """
        return self.split_info.copy()
