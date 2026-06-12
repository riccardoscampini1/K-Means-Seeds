"""
Model loading module for ML Project.

This module handles loading trained models and associated metadata.
"""

import json
import joblib
from pathlib import Path
from typing import Any, Dict, Optional, Tuple
from src.utils import get_logger, PersistenceError, ensure_directory_exists

logger = get_logger(__name__)


class ModelLoader:
    """
    Loads trained models and metadata.
    
    TODO: Implement model version management
    TODO: Implement model integrity verification
    TODO: Add model decompression
    TODO: Implement automatic format detection
    """
    
    def __init__(self, model_dir: str = "models/trained"):
        """
        Initialize ModelLoader.
        
        Args:
            model_dir (str): Directory containing saved models.
        """
        self.model_dir = Path(model_dir)
        
        if not self.model_dir.exists():
            raise PersistenceError(f"Model directory not found: {self.model_dir}")
        
        logger.info(f"ModelLoader initialized with directory: {self.model_dir}")
    
    def load_model(
        self,
        model_name: str,
        format: str = "joblib"
    ) -> Any:
        """
        Load a trained model.
        
        Args:
            model_name (str): Name of the model to load.
            format (str): Format of the saved model.
            
        Returns:
            Any: Loaded model object.
            
        Raises:
            PersistenceError: If loading fails.
            
        TODO: Add format auto-detection
        TODO: Implement model validation
        """
        try:
            model_path = self.model_dir / f"{model_name}.{format}"
            
            if not model_path.exists():
                raise PersistenceError(f"Model file not found: {model_path}")
            
            if format == "joblib":
                model = joblib.load(model_path)
            elif format == "pickle":
                import pickle
                with open(model_path, 'rb') as f:
                    model = pickle.load(f)
            else:
                raise PersistenceError(f"Unsupported format: {format}")
            
            logger.info(f"Model loaded from: {model_path}")
            return model
        except Exception as e:
            error_msg = f"Failed to load model: {e}"
            logger.error(error_msg)
            raise PersistenceError(error_msg)
    
    def load_model_with_metadata(
        self,
        model_name: str,
        format: str = "joblib"
    ) -> Tuple[Any, Optional[Dict]]:
        """
        Load model with metadata.
        
        Args:
            model_name (str): Name of the model.
            format (str): Format of the saved model.
            
        Returns:
            Tuple: (model, metadata)
        """
        model = self.load_model(model_name, format)
        metadata = self._load_metadata(model_name)
        
        return model, metadata
    
    def _load_metadata(self, model_name: str) -> Optional[Dict]:
        """
        Load model metadata from JSON file.
        
        Args:
            model_name (str): Model name.
            
        Returns:
            Dict: Metadata dictionary or None if not found.
        """
        metadata_path = self.model_dir / f"{model_name}_metadata.json"
        
        if metadata_path.exists():
            with open(metadata_path, 'r') as f:
                metadata = json.load(f)
            logger.info(f"Metadata loaded from: {metadata_path}")
            return metadata
        
        return None
    
    def list_models(self) -> list:
        """
        List all available models.
        
        Returns:
            list: List of model names.
        """
        models = [f.stem for f in self.model_dir.glob("*.joblib")]
        logger.info(f"Found {len(models)} available models")
        return models
