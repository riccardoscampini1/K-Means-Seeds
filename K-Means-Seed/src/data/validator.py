"""
Data validation module for ML Project.

This module provides utilities for validating data against defined schemas,
checking data quality, and identifying data issues.
"""

import pandas as pd
from typing import Dict, List, Tuple, Optional, Any
from src.utils import get_logger, DataValidationError

logger = get_logger(__name__)


class DataValidator:
    """
    Validates data against specified schemas and quality criteria.
    
    Checks for:
    - Missing values
    - Data types
    - Value ranges
    - Duplicate rows
    - Unexpected categories
    
    TODO: Implement schema-based validation (JSON Schema)
    TODO: Implement custom validation rules
    TODO: Generate detailed validation reports
    TODO: Implement data quality scoring
    TODO: Add support for statistical validations
    """
    
    def __init__(self):
        """Initialize the DataValidator."""
        self.validation_errors = []
        self.validation_warnings = []
    
    def validate_schema(
        self,
        df: pd.DataFrame,
        schema: Dict[str, str]
    ) -> Tuple[bool, List[str]]:
        """
        Validate that dataframe matches expected schema.
        
        Args:
            df (pd.DataFrame): Dataframe to validate.
            schema (Dict): Schema dictionary mapping column names to expected types.
            
        Returns:
            Tuple: (is_valid, error_list)
            
        TODO: Implement type coercion options
        TODO: Add nullable column handling
        """
        errors = []
        
        # Check for missing columns
        missing_cols = set(schema.keys()) - set(df.columns)
        if missing_cols:
            errors.append(f"Missing columns: {missing_cols}")
        
        # Check for unexpected columns
        unexpected_cols = set(df.columns) - set(schema.keys())
        if unexpected_cols:
            logger.warning(f"Unexpected columns found: {unexpected_cols}")
        
        # Check data types
        for col, expected_type in schema.items():
            if col in df.columns:
                # TODO: Implement type mapping and coercion
                actual_type = str(df[col].dtype)
                logger.debug(f"Column '{col}': expected {expected_type}, got {actual_type}")
        
        is_valid = len(errors) == 0
        if not is_valid:
            self.validation_errors.extend(errors)
        
        return is_valid, errors
    
    def check_missing_values(
        self,
        df: pd.DataFrame,
        threshold: float = 0.5
    ) -> Tuple[bool, Dict[str, float]]:
        """
        Check for missing values in the dataframe.
        
        Args:
            df (pd.DataFrame): Dataframe to check.
            threshold (float): Maximum allowed missing value ratio (0.0-1.0).
            
        Returns:
            Tuple: (is_valid, missing_ratios)
            
        TODO: Implement column-specific thresholds
        TODO: Add missing value pattern analysis
        """
        missing_ratios = df.isnull().sum() / len(df)
        problematic_cols = missing_ratios[missing_ratios > threshold]
        
        is_valid = len(problematic_cols) == 0
        
        if not is_valid:
            warning = f"Columns with >{threshold*100}% missing values: {problematic_cols.to_dict()}"
            logger.warning(warning)
            self.validation_warnings.append(warning)
        
        return is_valid, missing_ratios.to_dict()
    
    def check_duplicates(
        self,
        df: pd.DataFrame,
        subset: Optional[List[str]] = None
    ) -> Tuple[bool, int]:
        """
        Check for duplicate rows.
        
        Args:
            df (pd.DataFrame): Dataframe to check.
            subset (List[str], optional): Column names to check for duplicates.
            
        Returns:
            Tuple: (is_valid, duplicate_count)
            
        TODO: Implement fuzzy duplicate detection
        TODO: Add duplicate removal options
        """
        duplicate_count = df.duplicated(subset=subset).sum()
        is_valid = duplicate_count == 0
        
        if not is_valid:
            warning = f"Found {duplicate_count} duplicate rows"
            logger.warning(warning)
            self.validation_warnings.append(warning)
        
        return is_valid, duplicate_count
    
    def check_value_ranges(
        self,
        df: pd.DataFrame,
        ranges: Dict[str, Tuple[float, float]]
    ) -> Tuple[bool, Dict[str, int]]:
        """
        Check if numeric values are within expected ranges.
        
        Args:
            df (pd.DataFrame): Dataframe to check.
            ranges (Dict): Mapping of column names to (min, max) tuples.
            
        Returns:
            Tuple: (is_valid, out_of_range_counts)
            
        TODO: Implement outlier detection and handling
        """
        out_of_range = {}
        
        for col, (min_val, max_val) in ranges.items():
            if col in df.columns:
                mask = (df[col] < min_val) | (df[col] > max_val)
                count = mask.sum()
                if count > 0:
                    out_of_range[col] = count
                    logger.warning(f"Column '{col}': {count} values outside range [{min_val}, {max_val}]")
        
        is_valid = len(out_of_range) == 0
        return is_valid, out_of_range
    
    def get_validation_report(self) -> Dict[str, Any]:
        """
        Get a summary report of all validation checks.
        
        Returns:
            Dict: Validation report.
            
        TODO: Implement report export to various formats (HTML, PDF, JSON)
        """
        return {
            'errors': self.validation_errors,
            'warnings': self.validation_warnings,
            'is_valid': len(self.validation_errors) == 0,
        }
