# Lesson 11: Deep Learning Foundations with TensorFlow & Keras
# Coding Exercise: XOR Classification

# This script implements a neural network to solve the XOR problem, a classic
# example of a non-linearly separable dataset. A simple linear model cannot
# solve this, but a neural network with a hidden layer can.
#
# To run this script:
# python -m lesson-11-deep-learning.coding_exercise

import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, Sequential

def build_xor_model():
    """
    Builds a sequential model to solve the XOR problem.
    """
    model = Sequential([
        layers.Dense(8, activation='relu', input_shape=(2,)),
        layers.Dense(1, activation='sigmoid')
    ])
    
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])
    return model

def main():
    """
    Main function to train and test the XOR classifier.
    """
    # Data for the XOR problem
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
    y = np.array([0, 1, 1, 0], dtype=float)

    # Build and train the model
    model = build_xor_model()
    print("Training XOR model...")
    model.fit(X, y, epochs=500, verbose=0)
    print("Training complete.")

    # Make and display predictions
    predictions = model.predict(X)
    print("\nPredictions on XOR data:")
    for i, (input_data, pred) in enumerate(zip(X, predictions)):
        print(f"Input: {input_data}, Predicted Output: {pred[0]:.4f}, Target: {y[i]}")

if __name__ == "__main__":
    main()
