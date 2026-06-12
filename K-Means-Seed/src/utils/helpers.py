"""
Utility helper functions for ML Project.

This module contains general-purpose utility functions used across the application.
"""

from typing import Any, Dict, List, Tuple, Optional
import os
from pathlib import Path


def ensure_directory_exists(directory: str) -> Path:
    """
    Ensure that a directory exists, create it if it doesn't.
    
    Args:
        directory (str): Path to the directory.
        
    Returns:
        Path: Path object of the directory.
        
    TODO: Implement permission checking
    TODO: Implement directory cleanup utilities
    """
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_project_root() -> Path:
    """
    Get the root directory of the project.
    
    Returns:
        Path: Project root directory.
        
    TODO: Implement alternative root detection methods
    """
    # Start from the directory of this file and traverse up
    current_dir = Path(__file__).parent.parent.parent
    return current_dir


def load_pickle_file(filepath: str) -> Any:
    """
    Load a pickle file.
    
    Args:
        filepath (str): Path to the pickle file.
        
    Returns:
        Any: Loaded object.
        
    Raises:
        FileNotFoundError: If file doesn't exist.
        
    TODO: Implement error handling for corrupted files
    TODO: Implement pickle version compatibility
    """
    import pickle
    
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Pickle file not found: {filepath}")
    
    with open(filepath, 'rb') as f:
        return pickle.load(f)


def save_pickle_file(obj: Any, filepath: str) -> None:
    """
    Save an object to a pickle file.
    
    Args:
        obj (Any): Object to save.
        filepath (str): Path where to save the file.
        
    TODO: Implement atomic writes to prevent corruption
    TODO: Implement compression options
    """
    directory = Path(filepath).parent
    ensure_directory_exists(str(directory))
    
    import pickle
    with open(filepath, 'wb') as f:
        pickle.dump(obj, f)


def format_duration(seconds: float) -> str:
    """
    Format duration in seconds to human-readable format.
    
    Args:
        seconds (float): Duration in seconds.
        
    Returns:
        str: Formatted duration string.
        
    TODO: Implement millisecond precision for short durations
    """
    if seconds < 60:
        return f"{seconds:.2f}s"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.2f}m"
    else:
        hours = seconds / 3600
        return f"{hours:.2f}h"


def merge_dicts(dict1: Dict[str, Any], dict2: Dict[str, Any]) -> Dict[str, Any]:
    """
    Deep merge two dictionaries.
    
    Args:
        dict1 (Dict): Base dictionary.
        dict2 (Dict): Dictionary to merge into base.
        
    Returns:
        Dict: Merged dictionary.
        
    TODO: Implement conflict resolution strategies
    """
    result = dict1.copy()
    
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = merge_dicts(result[key], value)
        else:
            result[key] = value
    
    return result


def split_list(lst: List[Any], ratio: float) -> Tuple[List[Any], List[Any]]:
    """
    Split a list into two parts based on a ratio.
    
    Args:
        lst (List): List to split.
        ratio (float): Ratio for first part (0.0 to 1.0).
        
    Returns:
        Tuple: Two lists after split.
        
    TODO: Implement stratified splitting for classification tasks
    """
    split_index = int(len(lst) * ratio)
    return lst[:split_index], lst[split_index:]
