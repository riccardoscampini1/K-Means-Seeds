"""
Prediction endpoints for ML Project API.

This module provides endpoints for making predictions.
"""

from flask import Blueprint, request, jsonify
import pandas as pd
from src.utils import get_logger, APIError
from src.pipeline import InferencePipeline

logger = get_logger(__name__)

# Create blueprint
predict_bp = Blueprint('predict', __name__)


@predict_bp.route('/predict', methods=['POST'])
def predict():
    """
    Make predictions using trained model.
    
    Request JSON:
    {
        'model_name': 'trained_model',
        'features': [
            {'feature1': value1, 'feature2': value2, ...},
            {...}
        ]
    }
    
    Returns:
        JSON: Predictions and confidences.
        
    TODO: Implement model ensemble predictions
    TODO: Add prediction confidence intervals
    TODO: Implement prediction caching
    """
    try:
        logger.info("Prediction request received")
        
        data = request.get_json()
        
        if not data:
            raise APIError("Request body is required")
        
        model_name = data.get('model_name')
        features = data.get('features')
        
        if not model_name or not features:
            raise APIError("model_name and features are required")
        
        # Load inference pipeline
        pipeline = InferencePipeline(model_name)
        
        # Convert features to DataFrame
        df = pd.DataFrame(features) if isinstance(features, list) else pd.DataFrame([features])
        
        # Make predictions
        predictions = pipeline.predict_from_dataframe(df)
        
        logger.info(f"Made {len(predictions)} predictions")
        
        return jsonify({
            'status': 'success',
            'predictions': predictions.tolist(),
            'count': len(predictions),
            'model_name': model_name,
        }), 200
    
    except Exception as e:
        logger.error(f"Prediction error: {e}", exc_info=True)
        return jsonify({
            'status': 'error',
            'message': 'Prediction failed',
            'error': str(e),
        }), 500
