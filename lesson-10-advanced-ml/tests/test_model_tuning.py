# lesson-10-advanced-ml/tests/test_model_tuning.py
"""
Unit tests for model_tuning.py
"""

import pytest
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV
from ..model_tuning import (
    create_tuning_pipeline,
    perform_grid_search,
    perform_random_search
)

@pytest.fixture
def sample_data():
    data = pd.DataFrame({
        "Age": [25, 30, 35, 40],
        "Gender": ["Male", "Female", "Male", "Female"],
        "Income": [50000, 60000, 70000, 80000],
        "Buys": [0, 1, 1, 0]
    })
    return data.drop("Buys", axis=1), data["Buys"]

def test_create_tuning_pipeline():
    pipeline, param_grid = create_tuning_pipeline()
    
    assert isinstance(pipeline, Pipeline)
    assert isinstance(param_grid, dict)
    assert 'classifier__n_estimators' in param_grid
    assert 'classifier__max_depth' in param_grid

def test_perform_grid_search(sample_data):
    X, y = sample_data
    pipeline, param_grid = create_tuning_pipeline()
    
    grid_search = perform_grid_search(pipeline, param_grid, X, y)
    
    assert isinstance(grid_search, GridSearchCV)
    assert hasattr(grid_search, 'best_params_')
    assert hasattr(grid_search, 'best_score_')

def test_perform_random_search(sample_data):
    X, y = sample_data
    pipeline, param_grid = create_tuning_pipeline()
    
    random_search = perform_random_search(pipeline, param_grid, X, y, n_iter=2)
    
    assert isinstance(random_search, RandomizedSearchCV)
    assert hasattr(random_search, 'best_params_')
    assert hasattr(random_search, 'best_score_')