# lesson-10-advanced-ml/model_tuning.py
"""
Purpose: Demonstrate model tuning techniques using GridSearchCV and RandomizedSearchCV
How to run: python -m lesson_10_advanced_ml.model_tuning
"""

from typing import Dict, Any, Tuple
import pandas as pd
import numpy as np
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier

def create_tuning_pipeline() -> Tuple[Pipeline, Dict[str, Any]]:
    """
    Create a pipeline and parameter grid for tuning.
    
    Returns:
        Tuple[Pipeline, Dict]: Pipeline and parameter grid for tuning
    """
    # Create preprocessing steps
    numeric_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='mean')),
        ('scaler', StandardScaler())
    ])

    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('encoder', OneHotEncoder(handle_unknown='ignore'))
    ])

    preprocessor = ColumnTransformer(transformers=[
        ('num', numeric_transformer, ['Age', 'Income']),
        ('cat', categorical_transformer, ['Gender'])
    ])

    # Create full pipeline
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(random_state=42))
    ])

    # Define parameter grid for tuning
    param_grid = {
        'classifier__n_estimators': [50, 100, 150],
        'classifier__max_depth': [None, 5, 10],
        'classifier__min_samples_split': [2, 5],
        'classifier__min_samples_leaf': [1, 2]
    }

    return pipeline, param_grid

def perform_grid_search(pipeline: Pipeline, param_grid: Dict[str, Any], 
                       X: pd.DataFrame, y: pd.Series) -> GridSearchCV:
    """
    Perform grid search cross-validation.
    
    Args:
        pipeline: The pipeline to tune
        param_grid: Parameter grid to search
        X: Training features
        y: Target variable
    
    Returns:
        GridSearchCV: Fitted grid search object
    """
    grid_search = GridSearchCV(
        pipeline,
        param_grid,
        cv=3,
        n_jobs=-1,
        verbose=1,
        scoring='accuracy'
    )
    grid_search.fit(X, y)
    return grid_search

def perform_random_search(pipeline: Pipeline, param_grid: Dict[str, Any], 
                         X: pd.DataFrame, y: pd.Series, n_iter: int = 10) -> RandomizedSearchCV:
    """
    Perform randomized search cross-validation.
    
    Args:
        pipeline: The pipeline to tune
        param_grid: Parameter grid to sample from
        X: Training features
        y: Target variable
        n_iter: Number of parameter settings to try
    
    Returns:
        RandomizedSearchCV: Fitted random search object
    """
    random_search = RandomizedSearchCV(
        pipeline,
        param_distributions=param_grid,
        n_iter=n_iter,
        cv=3,
        n_jobs=-1,
        verbose=1,
        scoring='accuracy',
        random_state=42
    )
    random_search.fit(X, y)
    return random_search

def print_search_results(search: GridSearchCV | RandomizedSearchCV, search_type: str):
    """
    Print the results of a parameter search.
    
    Args:
        search: Fitted GridSearchCV or RandomizedSearchCV object
        search_type: String indicating the type of search ("Grid" or "Random")
    """
    print(f"\n{search_type} Search Results:")
    print(f"Best parameters: {search.best_params_}")
    print(f"Best cross-validation score: {search.best_score_:.3f}")
    
    # Print all results sorted by score
    results = pd.DataFrame(search.cv_results_)
    results = results.sort_values('mean_test_score', ascending=False)
    print("\nAll results:")
    print(results[['params', 'mean_test_score', 'std_test_score']].head())

if __name__ == "__main__":
    # Create sample data
    data = pd.DataFrame({
        "Age": [25, 30, None, 40, 35, 28, 50, 45, 33, 38],
        "Gender": ["Male", "Female", "Female", None, "Male", "Male", "Female", "Male", "Female", "Male"],
        "Income": [50000, 60000, 52000, 58000, 62000, 45000, 80000, 70000, 55000, 65000],
        "Buys": [0, 1, 0, 1, 1, 0, 1, 1, 0, 1]
    })
    
    X = data.drop("Buys", axis=1)
    y = data["Buys"]
    
    # Create pipeline and parameter grid
    pipeline, param_grid = create_tuning_pipeline()
    
    # Perform Grid Search
    print("Performing Grid Search...")
    grid_search = perform_grid_search(pipeline, param_grid, X, y)
    print_search_results(grid_search, "Grid")
    
    # Perform Random Search
    print("\nPerforming Random Search...")
    random_search = perform_random_search(pipeline, param_grid, X, y)
    print_search_results(random_search, "Random")