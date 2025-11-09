# Lesson 12: Deep Learning Advanced - CNNs, RNNs & Transfer Learning
# CNN for MNIST Digit Classification

# This script demonstrates how to build a Convolutional Neural Network (CNN)
# for classifying handwritten digits from the MNIST dataset.
#
# To run this script:
# python -m lesson-12-advanced-dl.cnn_mnist_classifier

import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import mnist

def preprocess_data(X_train, X_test):
    """
    Reshapes and normalizes the input images.
    """
    X_train = X_train.reshape(-1, 28, 28, 1) / 255.0
    X_test = X_test.reshape(-1, 28, 28, 1) / 255.0
    return X_train, X_test

def build_cnn_model(input_shape, num_classes):
    """
    Builds a simple CNN model.
    """
    model = models.Sequential([
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=input_shape),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Flatten(),
        layers.Dense(64, activation='relu'),
        layers.Dense(num_classes, activation='softmax')
    ])
    return model

def main():
    """
    Main function to train and evaluate the CNN model.
    """
    # Load and preprocess data
    (X_train, y_train), (X_test, y_test) = mnist.load_data()
    X_train, X_test = preprocess_data(X_train, X_test)

    # Build, compile, and train the model
    model = build_cnn_model(input_shape=(28, 28, 1), num_classes=10)
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])
    
    print("Training CNN model on MNIST dataset...")
    model.fit(X_train, y_train, epochs=5, validation_split=0.1)

    # Evaluate the model
    print("\nEvaluating model on test data...")
    test_loss, test_acc = model.evaluate(X_test, y_test)
    print(f"Test Accuracy: {test_acc:.4f}")

if __name__ == "__main__":
    main()
