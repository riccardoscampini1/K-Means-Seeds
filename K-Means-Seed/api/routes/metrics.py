"""
Metrics endpoints for ML Project API.

This module provides endpoints for retrieving model metrics.
"""

from flask import Blueprint, jsonify
from src.utils import get_logger
from src.persistence import ModelLoader

logger = get_logger(__name__)

# Create blueprint
metrics_bp = Blueprint('metrics', __name__)


@metrics_bp.route('/metrics/<model_name>', methods=['GET'])
def get_metrics(model_name):
    """
    Get metrics for a specific model.
    
    Args:
        model_name (str): Name of the model.
    
    Returns:
        JSON: Model metrics.
        
    TODO: Implement metrics aggregation
    TODO: Add historical metrics tracking
    TODO: Implement metrics comparison
    """
    try:
        logger.info(f"Metrics request for model: {model_name}")
        
        # Load model metadata
        loader = ModelLoader()
        _, metadata = loader.load_model_with_metadata(model_name)
        
        if metadata is None:
            return jsonify({
                'status': 'not_found',
                'message': f'No metadata found for model: {model_name}',
            }), 404
        
        return jsonify({
            'status': 'success',
            'model_name': model_name,
            'metrics': metadata.get('metrics', {}),
            'config': metadata.get('config', {}),
        }), 200
    
    except Exception as e:
        logger.error(f"Metrics error: {e}", exc_info=True)
        return jsonify({
            'status': 'error',
            'message': 'Failed to retrieve metrics',
            'error': str(e),
        }), 500


@metrics_bp.route('/models', methods=['GET'])
def list_models():
    """
    List all available models.
    
    Returns:
        JSON: List of model names.
        
    TODO: Add model information details
    TODO: Implement model filtering
    """
    try:
        logger.info("List models request")
        
        loader = ModelLoader()
        models = loader.list_models()
        
        return jsonify({
            'status': 'success',
            'models': models,
            'count': len(models),
        }), 200
    
    except Exception as e:
        logger.error(f"List models error: {e}", exc_info=True)
        return jsonify({
            'status': 'error',
            'message': 'Failed to list models',
            'error': str(e),
        }), 500
