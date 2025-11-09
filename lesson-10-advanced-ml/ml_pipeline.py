# lesson-10-advanced-ml/ml_pipeline.py
"""
Purpose: Demonstrate how to build an end-to-end ML pipeline using scikit-learn
How to run: python -m lesson_10_advanced_ml.ml_pipeline
"""

from typing import Tuple, Dict, Any
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

def create_preprocessing_pipeline(numeric_features: list, categorical_features: list) -> ColumnTransformer:
    """
    Create a preprocessing pipeline that handles both numeric and categorical features.
    
    Args:
        numeric_features: List of numeric column names
        categorical_features: List of categorical column names
    
    Returns:
        ColumnTransformer: Configured preprocessing pipeline
    """
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='mean')),
        ('scaler', StandardScaler())
    ])

    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('encoder', OneHotEncoder(handle_unknown='ignore'))
    ])

    return ColumnTransformer(transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ])

def create_full_pipeline(preprocessor: ColumnTransformer) -> Pipeline:
    """
    Create a full ML pipeline including preprocessing and model.
    
    Args:
        preprocessor: ColumnTransformer for data preprocessing
    
    Returns:
        Pipeline: Complete ML pipeline
    """
    return Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(random_state=42))
    ])

def load_sample_data() -> Tuple[pd.DataFrame, pd.Series]:
    """
    Load sample dataset for demonstration.
    
    Returns:
        Tuple[pd.DataFrame, pd.Series]: Features (X) and target variable (y)
    """
    data = {
        "Age": [25, 30, None, 40, 35, 28, 50],
        "Gender": ["Male", "Female", "Female", None, "Male", "Male", "Female"],
        "Income": [50000, 60000, 52000, 58000, 62000, 45000, 80000],
        "Buys": [0, 1, 0, 1, 1, 0, 1]
    }
    df = pd.DataFrame(data)
    return df.drop("Buys", axis=1), df["Buys"]

def evaluate_model(model: Pipeline, X_test: pd.DataFrame, y_test: pd.Series) -> Dict[str, Any]:
    """
    Evaluate model performance on test set.
    
    Args:
        model: Trained pipeline
        X_test: Test features
        y_test: Test target
    
    Returns:
        Dict[str, Any]: Dictionary containing evaluation metrics
    """
    y_pred = model.predict(X_test)
    return {
        'accuracy': accuracy_score(y_test, y_pred),
        'classification_report': classification_report(y_test, y_pred)
    }

if __name__ == "__main__":
    # Load data
    X, y = load_sample_data()
    print("Sample data shape:", X.shape)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Create and configure pipeline
    preprocessor = create_preprocessing_pipeline(
        numeric_features=["Age", "Income"],
        categorical_features=["Gender"]
    )
    
    pipeline = create_full_pipeline(preprocessor)
    
    # Train model
    print("\nTraining model...")
    pipeline.fit(X_train, y_train)
    
    # Evaluate model
    print("\nEvaluating model:")
    evaluation = evaluate_model(pipeline, X_test, y_test)
    print(f"Accuracy: {evaluation['accuracy']:.2f}")
    print("\nClassification Report:")
    print(evaluation['classification_report'])