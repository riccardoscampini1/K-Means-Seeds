"""
Custom exceptions module for ML Project.

This module defines application-specific exceptions for better error handling
and more informative error messages.
"""


class MLProjectException(Exception):
    """
    Base exception class for ML Project.
    
    All custom exceptions should inherit from this class.
    """
    pass


class DataLoadingError(MLProjectException):
    """
    Raised when data loading or reading fails.
    
    TODO: Implement automatic retry logic for transient failures
    TODO: Implement fallback data sources
    """
    pass


class DataValidationError(MLProjectException):
    """
    Raised when data validation fails (schema, types, missing values, etc.).
    
    TODO: Implement detailed validation reports
    TODO: Implement automatic data cleaning suggestions
    """
    pass


class PreprocessingError(MLProjectException):
    """
    Raised when data preprocessing fails.
    
    TODO: Implement preprocessing rollback mechanism
    TODO: Implement preprocessing checkpoint and resume
    """
    pass


class FeatureEngineeringError(MLProjectException):
    """
    Raised when feature engineering fails.
    
    TODO: Implement feature importance tracking
    TODO: Implement automatic feature selection
    """
    pass


class ModelError(MLProjectException):
    """
    Raised when model-related operations fail.
    
    TODO: Implement automatic model rollback
    TODO: Implement model version management
    """
    pass


class ModelNotFoundError(ModelError):
    """Raised when a trained model is not found."""
    pass


class ModelTrainingError(ModelError):
    """Raised when model training fails."""
    pass


class ModelPredictionError(ModelError):
    """Raised when model prediction fails."""
    pass


class EvaluationError(MLProjectException):
    """
    Raised when model evaluation fails.
    
    TODO: Implement detailed evaluation reports
    TODO: Implement model comparison utilities
    """
    pass


class PersistenceError(MLProjectException):
    """
    Raised when model persistence operations fail.
    
    TODO: Implement backup and recovery mechanisms
    TODO: Implement model versioning system
    """
    pass


class ConfigurationError(MLProjectException):
    """
    Raised when configuration is invalid or missing.
    
    TODO: Implement configuration validation
    TODO: Implement configuration migration tools
    """
    pass


class APIError(MLProjectException):
    """
    Raised when API operations fail.
    
    TODO: Implement API error response standardization
    TODO: Implement API rate limiting
    """
    pass
