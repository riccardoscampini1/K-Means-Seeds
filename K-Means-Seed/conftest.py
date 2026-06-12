"""
Pytest configuration for ML Project.

This file contains pytest fixtures and configurations for testing.
"""

import pytest
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


@pytest.fixture
def sample_dataframe():
    """Create a sample dataframe for testing."""
    import pandas as pd
    import numpy as np
    
    np.random.seed(42)
    
    df = pd.DataFrame({
        'feature1': np.random.randn(100),
        'feature2': np.random.randn(100),
        'feature3': np.random.randint(0, 10, 100),
        'target': np.random.randint(0, 2, 100),
    })
    
    return df


@pytest.fixture
def sample_csv_path(tmp_path, sample_dataframe):
    """Create a temporary CSV file for testing."""
    csv_file = tmp_path / "test_data.csv"
    sample_dataframe.to_csv(csv_file, index=False)
    return str(csv_file)


@pytest.fixture
def app():
    """Create Flask test app."""
    from app import create_app
    
    app = create_app('config/config.yaml')
    app.config['TESTING'] = True
    
    return app


@pytest.fixture
def client(app):
    """Create Flask test client."""
    return app.test_client()


# TODO: Add more fixtures as needed
# TODO: Add setup/teardown for database
# TODO: Add fixtures for mock models
# TODO: Add fixtures for test data generation
