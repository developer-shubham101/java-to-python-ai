# lesson-10-advanced-ml/feature_engineering.py
"""
Purpose: Demonstrate basic feature engineering techniques using scikit-learn
How to run: python -m lesson_10_advanced_ml.feature_engineering
"""

from typing import Dict, List, Tuple
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

def create_sample_data() -> pd.DataFrame:
    """
    Create a sample dataset with different types of features that need engineering.
    
    Returns:
        pd.DataFrame: Sample dataset with mixed data types and missing values
    """
    data = {
        "Age": [25, 30, None, 40, 35],
        "Gender": ["Male", "Female", "Female", None, "Male"],
        "Income": [50000, 60000, 52000, 58000, 62000],
        "Buys": [0, 1, 0, 1, 1]
    }
    return pd.DataFrame(data)

def handle_missing_values(df: pd.DataFrame, numeric_strategy: str = "mean",
                        categorical_strategy: str = "most_frequent") -> pd.DataFrame:
    """
    Handle missing values in both numeric and categorical columns.
    
    Args:
        df: Input DataFrame with missing values
        numeric_strategy: Strategy for imputing numeric values ("mean", "median", "most_frequent")
        categorical_strategy: Strategy for imputing categorical values ("most_frequent", "constant")
    
    Returns:
        pd.DataFrame: DataFrame with imputed values
    """
    # Split columns by type
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    categorical_cols = df.select_dtypes(include=['object']).columns
    
    # Create imputers
    num_imputer = SimpleImputer(strategy=numeric_strategy)
    cat_imputer = SimpleImputer(strategy=categorical_strategy)
    
    # Impute values
    if len(numeric_cols) > 0:
        df[numeric_cols] = num_imputer.fit_transform(df[numeric_cols])
    if len(categorical_cols) > 0:
        df[categorical_cols] = cat_imputer.fit_transform(df[categorical_cols])
    
    return df

def scale_numeric_features(df: pd.DataFrame, columns: List[str]) -> Tuple[pd.DataFrame, StandardScaler]:
    """
    Scale numeric features using StandardScaler.
    
    Args:
        df: Input DataFrame
        columns: List of numeric column names to scale
    
    Returns:
        Tuple[pd.DataFrame, StandardScaler]: Scaled DataFrame and fitted scaler
    """
    scaler = StandardScaler()
    df[columns] = scaler.fit_transform(df[columns])
    return df, scaler

def encode_categorical_features(df: pd.DataFrame, columns: List[str]) -> Tuple[pd.DataFrame, OneHotEncoder]:
    """
    Encode categorical features using OneHotEncoder.
    
    Args:
        df: Input DataFrame
        columns: List of categorical column names to encode
    
    Returns:
        Tuple[pd.DataFrame, OneHotEncoder]: DataFrame with encoded features and fitted encoder
    """
    encoder = OneHotEncoder(sparse=False, handle_unknown='ignore')
    encoded_features = encoder.fit_transform(df[columns])
    
    # Create new column names
    new_columns = []
    for i, column in enumerate(columns):
        categories = encoder.categories_[i]
        new_columns.extend([f"{column}_{cat}" for cat in categories])
    
    # Create new DataFrame with encoded features
    encoded_df = pd.DataFrame(encoded_features, columns=new_columns, index=df.index)
    
    # Drop original categorical columns and concatenate encoded ones
    result_df = pd.concat([df.drop(columns=columns), encoded_df], axis=1)
    return result_df, encoder

if __name__ == "__main__":
    # Create sample data
    df = create_sample_data()
    print("Original Data:")
    print(df)
    print("\n")
    
    # Handle missing values
    df_clean = handle_missing_values(df.copy())
    print("After handling missing values:")
    print(df_clean)
    print("\n")
    
    # Scale numeric features
    df_scaled, scaler = scale_numeric_features(df_clean.copy(), ["Age", "Income"])
    print("After scaling numeric features:")
    print(df_scaled)
    print("\n")
    
    # Encode categorical features
    df_encoded, encoder = encode_categorical_features(df_scaled.copy(), ["Gender"])
    print("After encoding categorical features:")
    print(df_encoded)