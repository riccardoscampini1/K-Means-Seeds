"""
Configuration package for ML Project.

This package handles all configuration-related functionality including
loading configuration files, managing paths, and accessing configuration values.
"""

from .paths import load_config, get_config_value

__all__ = ['load_config', 'get_config_value']
