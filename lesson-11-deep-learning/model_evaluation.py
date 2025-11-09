# Lesson 11: Deep Learning Foundations with TensorFlow & Keras
# Model Evaluation with Confusion Matrix

# This script demonstrates how to evaluate a classification model by generating
# a confusion matrix. It trains a simple classifier on the MNIST dataset
# and then visualizes its performance.
#
# To run this script:
# python -m lesson-11-deep-learning.model_evaluation

import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.datasets import mnist
from tensorflow.keras.utils import to_categorical
from sklearn.metrics import confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

def preprocess_mnist_data(X_train, X_test, y_train, y_test):
    """Preprocesses the MNIST data for training."""
    X_train = X_train.reshape((60000, 28 * 28)).astype('float32') / 255.0
    X_test = X_test.reshape((10000, 28 * 28)).astype('float32') / 255.0
    y_train_cat = to_categorical(y_train)
    y_test_cat = to_categorical(y_test)
    return X_train, X_test, y_train_cat, y_test_cat, y_test

def build_classification_model(input_shape, num_classes):
    """Builds a sequential neural network for classification."""
    model = keras.Sequential([
        layers.Dense(128, activation='relu', input_shape=input_shape),
        layers.Dense(64, activation='relu'),
        layers.Dense(num_classes, activation='softmax')
    ])
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model

def plot_confusion_matrix(y_true, y_pred):
    """Plots a confusion matrix using seaborn."""
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title('Confusion Matrix')
    plt.xlabel('Predicted Label')
    plt.ylabel('True Label')
    plt.show()

def main():
    """Main function to train, evaluate, and plot confusion matrix."""
    # Load and preprocess data
    (X_train, y_train), (X_test, y_test_orig) = mnist.load_data()
    X_train, X_test, y_train_cat, y_test_cat, y_test = preprocess_mnist_data(X_train, X_test, y_train, y_test_orig)

    # Build and train the model
    model = build_classification_model(input_shape=(784,), num_classes=10)
    print("Training model for evaluation...")
    model.fit(X_train, y_train_cat, epochs=5, batch_size=32, verbose=0)
    print("Training complete.")

    # Make predictions
    y_pred_probs = model.predict(X_test)
    y_pred = np.argmax(y_pred_probs, axis=1)

    # Display confusion matrix
    print("Generating confusion matrix...")
    plot_confusion_matrix(y_test, y_pred)

if __name__ == "__main__":
    main()
