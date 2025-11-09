# lesson-10-advanced-ml/tests/test_ml_pipeline.py
"""
Unit tests for ml_pipeline.py
"""

import pytest
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from ..ml_pipeline import (
    create_preprocessing_pipeline,
    create_full_pipeline,
    load_sample_data,
    evaluate_model
)

def test_create_preprocessing_pipeline():
    numeric_features = ["Age", "Income"]
    categorical_features = ["Gender"]
    
    preprocessor = create_preprocessing_pipeline(numeric_features, categorical_features)
    
    assert isinstance(preprocessor, ColumnTransformer)
    assert len(preprocessor.transformers_) == 2

def test_create_full_pipeline():
    numeric_features = ["Age", "Income"]
    categorical_features = ["Gender"]
    preprocessor = create_preprocessing_pipeline(numeric_features, categorical_features)
    
    pipeline = create_full_pipeline(preprocessor)
    
    assert isinstance(pipeline, Pipeline)
    assert len(pipeline.steps) == 2
    assert pipeline.steps[0][0] == 'preprocessor'
    assert pipeline.steps[1][0] == 'classifier'

def test_load_sample_data():
    X, y = load_sample_data()
    
    assert isinstance(X, pd.DataFrame)
    assert isinstance(y, pd.Series)
    assert len(X) == len(y)
    assert all(col in X.columns for col in ["Age", "Gender", "Income"])

def test_evaluate_model():
    # Create simple test data
    X = pd.DataFrame({
        "Age": [25, 30, 35],
        "Gender": ["Male", "Female", "Male"],
        "Income": [50000, 60000, 70000]
    })
    y = pd.Series([0, 1, 1])
    
    # Create and train pipeline
    numeric_features = ["Age", "Income"]
    categorical_features = ["Gender"]
    preprocessor = create_preprocessing_pipeline(numeric_features, categorical_features)
    pipeline = create_full_pipeline(preprocessor)
    pipeline.fit(X, y)
    
    # Evaluate
    metrics = evaluate_model(pipeline, X, y)
    
    assert 'accuracy' in metrics
    assert 'classification_report' in metrics
    assert isinstance(metrics['accuracy'], float)
    assert isinstance(metrics['classification_report'], str)