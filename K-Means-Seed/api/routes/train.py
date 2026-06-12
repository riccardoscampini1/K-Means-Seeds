"""
Training endpoints for ML Project API.

This module provides endpoints for model training.
"""

from flask import Blueprint, request, jsonify
from src.utils import get_logger, APIError
from src.pipeline import TrainingPipeline

logger = get_logger(__name__)

# Create blueprint
train_bp = Blueprint('train', __name__)


@train_bp.route('/train', methods=['POST'])
def train():
    """
    Train a new model.
    
    Request JSON:
    {
        'data_path': 'path/to/data.csv',
        'target_column': 'target',
        'model_type': 'random_forest',
        'config': {...}
    }
    
    Returns:
        JSON: Training results and metrics.
        
    TODO: Implement async training
    TODO: Add training progress tracking
    TODO: Implement model versioning
    """
    try:
        logger.info("Training request received")
        
        data = request.get_json()
        
        if not data:
            raise APIError("Request body is required")
        
        data_path = data.get('data_path')
        target_column = data.get('target_column')
        
        if not data_path or not target_column:
            raise APIError("data_path and target_column are required")
        
        # Initialize and run training pipeline
        config = data.get('config', {})
        pipeline = TrainingPipeline(config)
        result = pipeline.run(data_path, target_column)
        
        if result['status'] == 'success':
            logger.info("Training completed successfully")
            return jsonify({
                'status': 'success',
                'message': 'Model trained successfully',
                'metrics': result['metrics'],
                'pipeline_metrics': result['pipeline_metrics'],
            }), 200
        else:
            logger.error(f"Training failed: {result['error']}")
            return jsonify({
                'status': 'failed',
                'message': 'Training failed',
                'error': result['error'],
            }), 400
    
    except Exception as e:
        logger.error(f"Training error: {e}", exc_info=True)
        return jsonify({
            'status': 'error',
            'message': 'Internal server error',
            'error': str(e),
        }), 500
