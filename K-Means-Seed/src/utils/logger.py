"""
Logging configuration module for ML Project.

This module provides centralized logging configuration and utilities for the entire application.
Supports both console and file logging with structured formatting.
"""

import logging
import logging.handlers
from pathlib import Path
from typing import Optional


def setup_logger(
    name: str,
    log_level: str = "INFO",
    log_dir: str = "logs",
    log_file: Optional[str] = None,
    console_output: bool = True
) -> logging.Logger:
    """
    Setup and configure a logger with both console and file handlers.
    
    Args:
        name (str): Logger name (typically module name).
        log_level (str): Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL).
        log_dir (str): Directory to store log files.
        log_file (str, optional): Log file name. If None, only console output.
        console_output (bool): Whether to output to console.
        
    Returns:
        logging.Logger: Configured logger instance.
        
    TODO: Implement log rotation based on file size
    TODO: Implement log retention policy (delete old logs after N days)
    TODO: Implement structured logging with JSON format
    TODO: Implement correlation IDs for request tracing
    """
    logger = logging.getLogger(name)
    
    # Avoid duplicate handlers if logger already configured
    if logger.handlers:
        return logger
    
    logger.setLevel(getattr(logging, log_level.upper()))
    
    # Create logs directory if it doesn't exist
    Path(log_dir).mkdir(parents=True, exist_ok=True)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler
    if console_output:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, log_level.upper()))
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    # File handler
    if log_file:
        log_file_path = Path(log_dir) / log_file
        file_handler = logging.handlers.RotatingFileHandler(
            log_file_path,
            maxBytes=10485760,  # 10MB
            backupCount=5
        )
        file_handler.setLevel(getattr(logging, log_level.upper()))
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


def get_logger(name: str) -> logging.Logger:
    """
    Get an existing logger instance.
    
    Args:
        name (str): Logger name.
        
    Returns:
        logging.Logger: Logger instance.
        
    TODO: Implement logger registry for centralized management
    """
    return logging.getLogger(name)
