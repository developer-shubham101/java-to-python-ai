# lesson-10-advanced-ml/tests/test_feature_engineering.py
"""
Unit tests for feature_engineering.py
"""

import pytest
import pandas as pd
import numpy as np
from ..feature_engineering import (
    create_sample_data,
    handle_missing_values,
    scale_numeric_features,
    encode_categorical_features
)

def test_create_sample_data():
    df = create_sample_data()
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 5
    assert all(col in df.columns for col in ["Age", "Gender", "Income", "Buys"])

def test_handle_missing_values():
    df = create_sample_data()
    df_clean = handle_missing_values(df)
    
    assert df_clean["Age"].isna().sum() == 0
    assert df_clean["Gender"].isna().sum() == 0
    assert df_clean["Income"].isna().sum() == 0

def test_scale_numeric_features():
    df = pd.DataFrame({
        "Age": [20, 30, 40],
        "Income": [50000, 60000, 70000]
    })
    
    df_scaled, scaler = scale_numeric_features(df, ["Age", "Income"])
    
    assert np.isclose(df_scaled["Age"].mean(), 0, atol=1e-10)
    assert np.isclose(df_scaled["Income"].mean(), 0, atol=1e-10)
    assert np.isclose(df_scaled["Age"].std(), 1, atol=1e-10)
    assert np.isclose(df_scaled["Income"].std(), 1, atol=1e-10)

def test_encode_categorical_features():
    df = pd.DataFrame({
        "Gender": ["Male", "Female", "Male"],
        "Value": [1, 2, 3]
    })
    
    df_encoded, encoder = encode_categorical_features(df, ["Gender"])
    
    assert "Gender_Male" in df_encoded.columns
    assert "Gender_Female" in df_encoded.columns
    assert "Value" in df_encoded.columns
    assert len(df_encoded) == 3