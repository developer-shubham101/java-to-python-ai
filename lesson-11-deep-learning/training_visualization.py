# Lesson 11: Deep Learning Foundations with TensorFlow & Keras
# Visualizing Training Performance

# This script demonstrates how to visualize the training history of a Keras
# model, specifically plotting the loss over epochs.
#
# To run this script:
# python -m lesson-11-deep-learning.training_visualization

import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import matplotlib.pyplot as plt

def plot_loss_history(history):
    """
    Plots the training loss over epochs.

    Args:
        history (keras.callbacks.History): The history object returned by model.fit().
    """
    plt.figure(figsize=(10, 6))
    plt.plot(history.history['loss'])
    plt.title('Model Loss Over Epochs')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.grid(True)
    plt.show()

def main():
    """
    Main function to train a model and visualize its training history.
    """
    # Data: Hours studied vs. Score
    X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]], dtype=float)
    y = np.array([35, 40, 50, 55, 60, 65, 70, 75, 80, 85], dtype=float)

    # Define model
    model = keras.Sequential([
        layers.Dense(8, activation='relu', input_shape=[1]),
        layers.Dense(8, activation='relu'),
        layers.Dense(1)
    ])

    # Compile model
    model.compile(optimizer='adam', loss='mse')

    # Train model
    print("Training model to generate history...")
    history = model.fit(X, y, epochs=200, verbose=0)
    print("Training complete.")

    # Plot the training history
    plot_loss_history(history)

if __name__ == "__main__":
    main()
