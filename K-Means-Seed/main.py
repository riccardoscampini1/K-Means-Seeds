"""
Main entry point for ML Project.

This module serves as the application entry point for both development and production.
"""

import os
import sys
from app import create_app
from src.utils import get_logger

logger = get_logger(__name__)


def main():
    """
    Main entry point.
    
    TODO: Add command-line argument parsing
    TODO: Implement configuration from environment variables
    TODO: Add development server configuration
    """
    try:
        # Get configuration path
        config_path = os.getenv('ML_PROJECT_CONFIG', 'config/config.yaml')
        
        # Create Flask app
        app = create_app(config_path)
        
        # Get server configuration
        debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
        port = int(os.getenv('PORT', 5000))
        host = os.getenv('HOST', '0.0.0.0')
        
        logger.info(f"Starting Flask server on {host}:{port} (debug={debug})")
        
        # Run development server
        if debug:
            app.run(host=host, port=port, debug=True)
        else:
            # For production, use gunicorn
            logger.info("Production mode: use 'gunicorn -w 4 -b 0.0.0.0:5000 app:app'")
            app.run(host=host, port=port, debug=False)
    
    except Exception as e:
        logger.error(f"Failed to start application: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
