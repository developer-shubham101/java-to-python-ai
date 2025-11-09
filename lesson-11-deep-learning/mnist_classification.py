# Lesson 11: Deep Learning Foundations with TensorFlow & Keras
# MNIST Digit Classification

# This script demonstrates how to build and train a neural network for image
# classification using the MNIST dataset of handwritten digits.
#
# To run this script:
# python -m lesson-11-deep-learning.mnist_classification

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.datasets import mnist
from tensorflow.keras.utils import to_categorical

def preprocess_mnist_data(X_train, X_test, y_train, y_test):
    """
    Preprocesses the MNIST data for training.

    Args:
        X_train (np.ndarray): Training images.
        X_test (np.ndarray): Test images.
        y_train (np.ndarray): Training labels.
        y_test (np.ndarray): Test labels.

    Returns:
        tuple: Preprocessed (X_train, X_test, y_train, y_test).
    """
    # Reshape and normalize the images
    X_train = X_train.reshape((60000, 28 * 28)).astype('float32') / 255.0
    X_test = X_test.reshape((10000, 28 * 28)).astype('float32') / 255.0

    # One-hot encode the labels
    y_train = to_categorical(y_train)
    y_test = to_categorical(y_test)
    
    return X_train, X_test, y_train, y_test

def build_classification_model(input_shape, num_classes):
    """
    Builds a sequential neural network for classification.

    Args:
        input_shape (tuple): The shape of the input data.
        num_classes (int): The number of output classes.

    Returns:
        keras.Model: The compiled Keras model.
    """
    model = keras.Sequential([
        layers.Dense(128, activation='relu', input_shape=input_shape),
        layers.Dense(64, activation='relu'),
        layers.Dense(num_classes, activation='softmax')
    ])

    model.compile(optimizer='adam',
                  loss='categorical_crossentropy',
                  metrics=['accuracy'])
    return model

def main():
    """
    Main function to load data, train, and evaluate the MNIST classifier.
    """
    # Load and preprocess the data
    (X_train, y_train), (X_test, y_test) = mnist.load_data()
    X_train, X_test, y_train, y_test = preprocess_mnist_data(X_train, X_test, y_train, y_test)

    # Build the model
    model = build_classification_model(input_shape=(784,), num_classes=10)

    # Train the model
    print("Training the MNIST classification model...")
    model.fit(X_train, y_train, epochs=5, batch_size=32, validation_split=0.1, verbose=1)
    print("Training complete.")

    # Evaluate the model on the test set
    loss, acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"\nTest Accuracy: {acc:.4f}")

if __name__ == "__main__":
    main()
