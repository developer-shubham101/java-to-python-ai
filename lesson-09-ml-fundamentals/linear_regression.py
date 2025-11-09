"""Linear regression with Scikit-Learn.

This shows the basic ML workflow:
1. Prepare data
2. Split into train/test
3. Train model
4. Make predictions
5. Evaluate performance
"""

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


def demonstrate_linear_regression() -> None:
    """Train a linear regression model and evaluate it."""
    # Create sample data
    np.random.seed(42)
    X = np.random.rand(100, 1) * 10  # Study hours
    y = 2 * X.flatten() + 5 + np.random.randn(100) * 2  # Scores with noise
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Predictions
    y_pred = model.predict(X_test)
    
    # Evaluate
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    print("=" * 60)
    print("Linear Regression")
    print("=" * 60)
    print(f"\nModel coefficients: {model.coef_[0]:.2f}")
    print(f"Intercept: {model.intercept_:.2f}")
    print(f"Mean Absolute Error: {mae:.2f}")
    print(f"R² Score: {r2:.2f}")


if __name__ == "__main__":
    demonstrate_linear_regression()

