"""
Flask application factory for ML Project.

This module implements the Flask application factory pattern.
"""

from flask import Flask, jsonify
from src.utils import setup_logger, get_logger
from config import load_config
from api.routes import health_bp, train_bp, predict_bp, metrics_bp

logger = get_logger(__name__)


def create_app(config_path: str = "config/config.yaml") -> Flask:
    """
    Application factory function.
    
    Creates and configures the Flask application with all blueprints registered.
    
    Args:
        config_path (str): Path to configuration file.
        
    Returns:
        Flask: Configured Flask application.
        
    TODO: Implement Flask error handlers
    TODO: Add request/response logging middleware
    TODO: Implement rate limiting
    TODO: Add CORS configuration
    """
    # Load configuration
    config = load_config(config_path)
    
    # Setup logging
    setup_logger(
        __name__,
        log_level=config.get('logging', {}).get('level', 'INFO'),
        log_dir=config.get('logging', {}).get('log_dir', 'logs'),
        log_file=config.get('logging', {}).get('log_file', 'ml_project.log'),
    )
    
    # Create Flask app
    app = Flask(__name__)
    app.config['JSON_SORT_KEYS'] = False
    app.config['MAX_CONTENT_LENGTH'] = config.get('api', {}).get('max_content_length', 16777216)
    
    logger.info(f"Creating Flask application from config: {config_path}")
    
    # Register blueprints
    api_base = config.get('api', {}).get('base_url', '/api/v1')
    
    app.register_blueprint(health_bp, url_prefix='/')
    app.register_blueprint(train_bp, url_prefix=f'{api_base}/models')
    app.register_blueprint(predict_bp, url_prefix=f'{api_base}')
    app.register_blueprint(metrics_bp, url_prefix=f'{api_base}')
    
    logger.info(f"Registered blueprints with prefix: {api_base}")
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return jsonify({
            'status': 'error',
            'message': 'Endpoint not found',
            'code': 404,
        }), 404
    
    @app.errorhandler(405)
    def method_not_allowed(error):
        """Handle 405 errors."""
        return jsonify({
            'status': 'error',
            'message': 'Method not allowed',
            'code': 405,
        }), 405
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        logger.error(f"Internal server error: {error}")
        return jsonify({
            'status': 'error',
            'message': 'Internal server error',
            'code': 500,
        }), 500
    
    # Request logging middleware
    @app.before_request
    def log_request():
        """Log incoming requests."""
        from flask import request
        logger.debug(f"{request.method} {request.path}")
    
    @app.after_request
    def log_response(response):
        """Log outgoing responses."""
        logger.debug(f"Response status: {response.status_code}")
        return response
    
    logger.info("Flask application created successfully")
    
    return app


# TODO: Implement application shutdown handlers
# TODO: Add metrics collection middleware
# TODO: Implement request ID tracking
# TODO: Add performance monitoring
