"""
Preprocessing pipeline module for ML Project.

This module orchestrates the preprocessing workflow, combining multiple
preprocessing steps into a single coherent pipeline.
"""

import pandas as pd
from typing import Optional, Dict, Any
from src.utils import get_logger, PreprocessingError
from .missing_values import MissingValueHandler
from .encoding import CategoricalEncoder
from .scaling import FeatureScaler
from .outliers import OutlierHandler

logger = get_logger(__name__)


class PreprocessingPipeline:
    """
    Orchestrates the complete preprocessing workflow.
    
    Steps:
    1. Outlier detection and removal
    2. Missing value handling
    3. Categorical encoding
    4. Feature scaling
    
    TODO: Make step order configurable
    TODO: Implement pipeline serialization
    TODO: Add step-by-step monitoring and logging
    TODO: Implement pipeline validation
    TODO: Add preprocessing statistics tracking
    """
    
    def __init__(self):
        """Initialize the PreprocessingPipeline."""
        self.missing_handler = MissingValueHandler()
        self.encoder = CategoricalEncoder()
        self.scaler = FeatureScaler()
        self.outlier_handler = OutlierHandler()
        self.is_fitted = False
    
    def fit(
        self,
        df: pd.DataFrame,
        config: Optional[Dict[str, Any]] = None
    ) -> pd.DataFrame:
        """
        Fit the preprocessing pipeline on training data.
        
        Args:
            df (pd.DataFrame): Training dataframe.
            config (Dict, optional): Configuration dictionary with preprocessing options.
            
        Returns:
            pd.DataFrame: Preprocessed training dataframe.
            
        TODO: Implement configuration validation
        TODO: Add detailed preprocessing report
        """
        logger.info("Starting preprocessing pipeline fit...")
        config = config or {}
        
        df_processed = df.copy()
        
        # Step 1: Handle outliers
        if config.get('handle_outliers', True):
            method = config.get('outlier_method', 'iqr')
            logger.info(f"Step 1: Handling outliers using {method}...")
            
            if method == 'iqr':
                df_processed, _ = self.outlier_handler.detect_iqr(df_processed)
            elif method == 'zscore':
                df_processed, _ = self.outlier_handler.detect_zscore(df_processed)
            elif method == 'isolation_forest':
                df_processed, _ = self.outlier_handler.detect_isolation_forest(df_processed)
        
        # Step 2: Handle missing values
        if config.get('handle_missing_values', True):
            logger.info("Step 2: Handling missing values...")
            strategy = config.get('missing_strategy', 'mean')
            df_processed = self.missing_handler.handle_missing_values(
                df_processed,
                strategy=strategy
            )
        
        # Step 3: Encode categorical variables
        if config.get('encode_categorical', True):
            logger.info("Step 3: Encoding categorical variables...")
            encoding_method = config.get('encoding_method', 'onehot')
            
            if encoding_method == 'onehot':
                df_processed = self.encoder.encode_onehot(df_processed)
            elif encoding_method == 'label':
                df_processed = self.encoder.encode_label(df_processed)
        
        # Step 4: Scale features
        if config.get('scale_features', True):
            logger.info("Step 4: Scaling features...")
            scaler_type = config.get('scaler_type', 'standard')
            
            if scaler_type == 'standard':
                df_processed = self.scaler.scale_standard(df_processed)
            elif scaler_type == 'minmax':
                df_processed = self.scaler.scale_minmax(df_processed)
            elif scaler_type == 'robust':
                df_processed = self.scaler.scale_robust(df_processed)
        
        self.is_fitted = True
        logger.info("Preprocessing pipeline fit complete!")
        
        return df_processed
    
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Apply fitted preprocessing to new data.
        
        Args:
            df (pd.DataFrame): New dataframe to preprocess.
            
        Returns:
            pd.DataFrame: Preprocessed dataframe.
            
        Raises:
            PreprocessingError: If pipeline not fitted yet.
        """
        if not self.is_fitted:
            raise PreprocessingError("Pipeline not fitted. Call fit method first.")
        
        logger.info("Applying preprocessing to new data...")
        
        df_processed = df.copy()
        
        # Apply transformations in same order as fitting
        df_processed = self.missing_handler.transform(df_processed)
        df_processed = self.encoder.transform(df_processed)
        df_processed = self.scaler.transform(df_processed)
        
        logger.info("Data transformation complete!")
        
        return df_processed
    
    def fit_transform(
        self,
        df: pd.DataFrame,
        config: Optional[Dict[str, Any]] = None
    ) -> pd.DataFrame:
        """
        Fit and transform in one step.
        
        Args:
            df (pd.DataFrame): Dataframe to fit and transform.
            config (Dict, optional): Configuration dictionary.
            
        Returns:
            pd.DataFrame: Preprocessed dataframe.
        """
        return self.fit(df, config)
