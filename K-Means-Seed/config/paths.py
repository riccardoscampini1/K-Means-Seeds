"""
Configuration module for ML Project.

This module handles loading and managing application configuration from YAML files.
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any


def load_config(config_path: str = "config/config.yaml") -> Dict[str, Any]:
    """
    Load configuration from YAML file.
    
    Args:
        config_path (str): Path to the configuration file.
        
    Returns:
        Dict[str, Any]: Configuration dictionary.
        
    Raises:
        FileNotFoundError: If config file is not found.
        yaml.YAMLError: If YAML parsing fails.
        
    TODO: Implement environment variable override for config values
    TODO: Implement config validation schema
    TODO: Implement config hot-reload capability
    """
    # TODO: Add environment variable support for config path
    config_file = Path(config_path)
    
    if not config_file.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
    
    with open(config_file, 'r') as f:
        config = yaml.safe_load(f)
    
    # TODO: Validate config against schema
    # TODO: Apply environment variable overrides
    
    return config


def get_config_value(config: Dict[str, Any], key_path: str, default: Any = None) -> Any:
    """
    Get configuration value using dot notation.
    
    Args:
        config (Dict): Configuration dictionary.
        key_path (str): Dot-separated path (e.g., 'model.hyperparameters.learning_rate').
        default (Any): Default value if key not found.
        
    Returns:
        Any: Configuration value or default.
        
    TODO: Implement type validation for config values
    """
    keys = key_path.split('.')
    value = config
    
    for key in keys:
        if isinstance(value, dict):
            value = value.get(key, default)
        else:
            return default
    
    return value
