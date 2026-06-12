"""
Training pipeline module for ML Project.

This module orchestrates the complete training workflow from data loading to model persistence.
"""

import pandas as pd
import numpy as np
import time
from typing import Dict, Any, Optional
from src.utils import get_logger
from src.data import DataLoader, DataValidator, DataSplitter
from src.preprocessing import PreprocessingPipeline
from src.models import BaseModel, RandomForestModel
from src.evaluation import MetricsCalculator
from src.persistence import ModelSaver

logger = get_logger(__name__)


class TrainingPipeline:
    """
    Complete training pipeline.
    
    Workflow:
    1. Data Loading
    2. Data Validation
    3. Train/Test Splitting
    4. Preprocessing
    5. Model Training
    6. Model Evaluation
    7. Model Persistence
    
    TODO: Implement pipeline checkpointing
    TODO: Implement automatic hyperparameter tuning
    TODO: Add cross-validation support
    TODO: Implement early stopping
    TODO: Add pipeline monitoring and logging
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize TrainingPipeline.
        
        Args:
            config (Dict, optional): Pipeline configuration.
        """
        self.config = config or {}
        self.data_loader = DataLoader()
        self.data_validator = DataValidator()
        self.data_splitter = DataSplitter()
        self.preprocessor = PreprocessingPipeline()
        self.model = None
        self.metrics_calculator = MetricsCalculator()
        self.model_saver = ModelSaver()
        self.pipeline_metrics = {}
        
        logger.info("TrainingPipeline initialized")
    
    def run(
        self,
        data_path: str,
        target_column: str,
        model: Optional[BaseModel] = None,
        model_name: str = "trained_model"
    ) -> Dict[str, Any]:
        """
        Run the complete training pipeline.
        
        Args:
            data_path (str): Path to training data.
            target_column (str): Name of target column.
            model (BaseModel, optional): Model to train. Defaults to RandomForest.
            model_name (str): Name for saving the model.
            
        Returns:
            Dict: Pipeline results and metrics.
            
        TODO: Implement error recovery
        TODO: Add detailed logging
        """
        pipeline_start = time.time()
        logger.info("=" * 60)
        logger.info("STARTING TRAINING PIPELINE")
        logger.info("=" * 60)
        
        try:
            # Step 1: Data Loading
            logger.info("\n[STEP 1] Loading data...")
            step_start = time.time()
            df = self.data_loader.load_csv(data_path)
            self.pipeline_metrics['data_loading_time'] = time.time() - step_start
            logger.info(f"Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
            
            # Step 2: Data Validation
            logger.info("\n[STEP 2] Validating data...")
            step_start = time.time()
            is_valid, missing = self.data_validator.check_missing_values(df)
            self.pipeline_metrics['data_validation_time'] = time.time() - step_start
            
            # Step 3: Train/Test Split
            logger.info("\n[STEP 3] Splitting data...")
            step_start = time.time()
            train_df, val_df, test_df = self.data_splitter.split_train_val_test(
                df,
                stratify_col=target_column if target_column in df.columns else None
            )
            self.pipeline_metrics['data_splitting_time'] = time.time() - step_start
            
            # Separate features and target
            X_train = train_df.drop(target_column, axis=1)
            y_train = train_df[target_column]
            X_test = test_df.drop(target_column, axis=1)
            y_test = test_df[target_column]
            
            # Step 4: Preprocessing
            logger.info("\n[STEP 4] Preprocessing data...")
            step_start = time.time()
            preprocessing_config = self.config.get('preprocessing', {})
            X_train = self.preprocessor.fit(X_train, preprocessing_config)
            X_test = self.preprocessor.transform(X_test)
            self.pipeline_metrics['preprocessing_time'] = time.time() - step_start
            
            # Step 5: Model Training
            logger.info("\n[STEP 5] Training model...")
            step_start = time.time()
            if model is None:
                model = RandomForestModel()
            
            self.model = model
            self.model.fit(X_train, y_train)
            self.pipeline_metrics['training_time'] = time.time() - step_start
            
            # Step 6: Model Evaluation
            logger.info("\n[STEP 6] Evaluating model...")
            step_start = time.time()
            y_pred = self.model.predict(X_test)
            y_proba = self.model.predict_proba(X_test)
            
            metrics = self.metrics_calculator.calculate_classification_metrics(
                y_test.values,
                y_pred,
                y_proba
            )
            self.pipeline_metrics['evaluation_metrics'] = metrics
            self.pipeline_metrics['evaluation_time'] = time.time() - step_start
            
            # Step 7: Model Persistence
            logger.info("\n[STEP 7] Saving model...")
            step_start = time.time()
            metadata = {
                'model_type': self.model.model_name,
                'metrics': metrics,
                'config': self.config,
            }
            self.model_saver.save_model(self.model.model, model_name, metadata)
            self.pipeline_metrics['persistence_time'] = time.time() - step_start
            
            # Pipeline complete
            total_time = time.time() - pipeline_start
            self.pipeline_metrics['total_time'] = total_time
            
            logger.info("\n" + "=" * 60)
            logger.info("TRAINING PIPELINE COMPLETED SUCCESSFULLY")
            logger.info(f"Total time: {total_time:.2f}s")
            logger.info("=" * 60)
            
            return {
                'status': 'success',
                'model': self.model,
                'metrics': metrics,
                'pipeline_metrics': self.pipeline_metrics,
            }
            
        except Exception as e:
            logger.error(f"Pipeline failed: {e}", exc_info=True)
            return {
                'status': 'failed',
                'error': str(e),
            }
