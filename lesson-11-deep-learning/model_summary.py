# Lesson 11: Deep Learning Foundations with TensorFlow & Keras
# Model Summary

# This script demonstrates how to view the architecture and parameter summary
# of a Keras model.
#
# To run this script:
# python -m lesson-11-deep-learning.model_summary

from tensorflow import keras
from tensorflow.keras import layers

def build_classification_model(input_shape, num_classes):
    """
    Builds a sequential neural network for classification.

    Args:
        input_shape (tuple): The shape of the input data.
        num_classes (int): The number of output classes.

    Returns:
        keras.Model: The Keras model.
    """
    model = keras.Sequential([
        layers.Dense(128, activation='relu', input_shape=input_shape),
        layers.Dense(64, activation='relu'),
        layers.Dense(num_classes, activation='softmax')
    ])
    return model

def main():
    """
    Main function to build a model and print its summary.
    """
    # Build the model
    model = build_classification_model(input_shape=(784,), num_classes=10)

    # Print the model summary
    print("Model Architecture Summary:")
    model.summary()

if __name__ == "__main__":
    main()
