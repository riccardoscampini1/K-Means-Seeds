"""
Encoding module for ML Project.

This module provides utilities for encoding categorical variables.
Supports one-hot encoding, label encoding, ordinal encoding, and target encoding.
"""

import pandas as pd
from typing import Dict, List, Optional
from sklearn.preprocessing import LabelEncoder, OrdinalEncoder
from src.utils import get_logger, PreprocessingError

logger = get_logger(__name__)


class CategoricalEncoder:
    """
    Handles encoding of categorical variables.
    
    Methods:
    - One-hot encoding
    - Label encoding
    - Ordinal encoding
    - Target encoding
    
    TODO: Implement frequency encoding
    TODO: Implement binary encoding
    TODO: Implement hash encoding for high cardinality features
    TODO: Add support for handling unknown categories in transform
    """
    
    def __init__(self):
        """Initialize the CategoricalEncoder."""
        self.encoders = {}
        self.encoded_columns = {}
    
    def encode_onehot(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None,
        drop_first: bool = True
    ) -> pd.DataFrame:
        """
        Apply one-hot encoding to categorical columns.
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to encode. If None, encode all object columns.
            drop_first (bool): Drop first category to avoid multicollinearity.
            
        Returns:
            pd.DataFrame: Dataframe with one-hot encoded columns.
            
        TODO: Handle high cardinality features
        TODO: Implement sparse matrix output option
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['object']).columns.tolist()
        
        logger.info(f"Applying one-hot encoding to {len(columns)} columns")
        
        df_encoded = pd.get_dummies(df_copy, columns=columns, drop_first=drop_first)
        self.encoded_columns['onehot'] = columns
        
        return df_encoded
    
    def encode_label(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None
    ) -> pd.DataFrame:
        """
        Apply label encoding to categorical columns.
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to encode.
            
        Returns:
            pd.DataFrame: Dataframe with label encoded columns.
            
        TODO: Store label mappings for interpretation
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['object']).columns.tolist()
        
        logger.info(f"Applying label encoding to {len(columns)} columns")
        
        for col in columns:
            encoder = LabelEncoder()
            df_copy[col] = encoder.fit_transform(df_copy[col].astype(str))
            self.encoders[col] = encoder
        
        self.encoded_columns['label'] = columns
        
        return df_copy
    
    def encode_ordinal(
        self,
        df: pd.DataFrame,
        columns: Optional[List[str]] = None,
        categories: Optional[Dict[str, List]] = None
    ) -> pd.DataFrame:
        """
        Apply ordinal encoding to categorical columns.
        
        Args:
            df (pd.DataFrame): Input dataframe.
            columns (List[str], optional): Columns to encode.
            categories (Dict, optional): Mapping of columns to ordered categories.
            
        Returns:
            pd.DataFrame: Dataframe with ordinal encoded columns.
            
        TODO: Handle unknown categories gracefully
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['object']).columns.tolist()
        
        logger.info(f"Applying ordinal encoding to {len(columns)} columns")
        
        # TODO: Implement full ordinal encoding with category ordering
        
        return df_copy
    
    def encode_target(
        self,
        df: pd.DataFrame,
        target_col: str,
        columns: Optional[List[str]] = None
    ) -> pd.DataFrame:
        """
        Apply target encoding (mean encoding) to categorical columns.
        
        Args:
            df (pd.DataFrame): Input dataframe with target column.
            target_col (str): Name of target column.
            columns (List[str], optional): Columns to encode.
            
        Returns:
            pd.DataFrame: Dataframe with target encoded columns.
            
        TODO: Implement smoothing to prevent overfitting
        TODO: Add cross-validation for proper target encoding
        """
        df_copy = df.copy()
        
        if columns is None:
            columns = df_copy.select_dtypes(include=['object']).columns.tolist()
        
        logger.info(f"Applying target encoding to {len(columns)} columns")
        
        # TODO: Implement target encoding with smoothing
        
        return df_copy
    
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Apply learned encoding to new data.
        
        Args:
            df (pd.DataFrame): New dataframe to encode.
            
        Returns:
            pd.DataFrame: Encoded dataframe.
            
        TODO: Implement handling of new categories
        """
        df_copy = df.copy()
        
        if 'label' in self.encoded_columns:
            for col in self.encoded_columns['label']:
                if col in self.encoders:
                    df_copy[col] = self.encoders[col].transform(df_copy[col].astype(str))
        
        return df_copy
