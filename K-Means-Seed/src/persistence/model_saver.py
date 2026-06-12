"""
Model saving module for ML Project.

This module handles saving trained models and associated metadata.
"""

import os
import json
import joblib
from pathlib import Path
from typing import Any, Dict, Optional
from src.utils import get_logger, PersistenceError, ensure_directory_exists

logger = get_logger(__name__)


class ModelSaver:
    """
    Saves trained models and metadata.
    
    Supported formats:
    - joblib
    - pickle
    - Custom formats
    
    TODO: Implement version control for models
    TODO: Implement model signing and verification
    TODO: Add compression options
    TODO: Implement incremental backups
    """
    
    def __init__(self, model_dir: str = "models/trained"):
        """
        Initialize ModelSaver.
        
        Args:
            model_dir (str): Directory to save models.
        """
        self.model_dir = ensure_directory_exists(model_dir)
        logger.info(f"ModelSaver initialized with directory: {self.model_dir}")
    
    def save_model(
        self,
        model: Any,
        model_name: str,
        metadata: Optional[Dict] = None,
        format: str = "joblib"
    ) -> str:
        """
        Save a trained model.
        
        Args:
            model (Any): Model object to save.
            model_name (str): Name for the saved model.
            metadata (Dict, optional): Additional metadata to save.
            format (str): Format to save in ('joblib', 'pickle').
            
        Returns:
            str: Path to saved model.
            
        Raises:
            PersistenceError: If saving fails.
            
        TODO: Implement compression
        TODO: Add encryption option
        """
        try:
            model_path = self.model_dir / f"{model_name}.{format}"
            
            if format == "joblib":
                joblib.dump(model, model_path)
            elif format == "pickle":
                import pickle
                with open(model_path, 'wb') as f:
                    pickle.dump(model, f)
            else:
                raise PersistenceError(f"Unsupported format: {format}")
            
            logger.info(f"Model saved to: {model_path}")
            
            # Save metadata if provided
            if metadata:
                self._save_metadata(model_name, metadata)
            
            return str(model_path)
        except Exception as e:
            error_msg = f"Failed to save model: {e}"
            logger.error(error_msg)
            raise PersistenceError(error_msg)
    
    def _save_metadata(self, model_name: str, metadata: Dict) -> None:
        """
        Save model metadata to JSON file.
        
        Args:
            model_name (str): Model name.
            metadata (Dict): Metadata dictionary.
        """
        metadata_path = self.model_dir / f"{model_name}_metadata.json"
        
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=4, default=str)
        
        logger.info(f"Metadata saved to: {metadata_path}")
    
    def list_models(self) -> list:
        """
        List all saved models.
        
        Returns:
            list: List of model filenames.
        """
        models = [f.stem for f in self.model_dir.glob("*.joblib")]
        logger.info(f"Found {len(models)} saved models")
        return models
