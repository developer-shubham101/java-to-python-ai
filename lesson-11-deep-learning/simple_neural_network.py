# Lesson 11: Deep Learning Foundations with TensorFlow & Keras
# Simple Neural Network for Regression

# This script demonstrates how to build a simple neural network for a regression
# task using TensorFlow and Keras. The goal is to predict a student's score
# based on the hours they studied.
#
# To run this script:
# python -m lesson-11-deep-learning.simple_neural_network

import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

def build_regression_model(input_shape):
    """
    Builds a simple sequential neural network for regression.

    Args:
        input_shape (list): The shape of the input data.

    Returns:
        keras.Model: The compiled Keras model.
    """
    model = keras.Sequential([
        layers.Dense(8, activation='relu', input_shape=input_shape),
        layers.Dense(8, activation='relu'),
        layers.Dense(1)
    ])

    model.compile(optimizer='adam', loss='mse', metrics=['mae'])
    return model

def main():
    """
    Main function to train and evaluate the regression model.
    """
    # Data: Hours studied vs. Score
    X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]], dtype=float)
    y = np.array([35, 40, 50, 55, 60, 65, 70, 75, 80, 85], dtype=float)

    # Build and train the model
    model = build_regression_model(input_shape=[1])
    print("Training model...")
    history = model.fit(X, y, epochs=200, verbose=0)
    print("Training complete.")

    # Evaluate the model
    loss, mae = model.evaluate(X, y, verbose=0)
    print(f"\nModel Mean Absolute Error: {mae:.2f}")

    # Make a prediction
    hours_to_predict = 11
    predicted_score = model.predict([[hours_to_predict]])
    print(f"Predicted score for {hours_to_predict} hours of study: {predicted_score[0][0]:.2f}")

if __name__ == "__main__":
    main()
