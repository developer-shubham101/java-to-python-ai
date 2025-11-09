# Lesson 12: Deep Learning Advanced - CNNs, RNNs & Transfer Learning
# Coding Exercise: Mini-CNN for CIFAR-10 Classification

# This script implements a small Convolutional Neural Network (CNN) to classify
# images from the CIFAR-10 dataset.
#
# To run this script:
# python -m lesson-12-advanced-dl.coding_exercise

import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import cifar10

def preprocess_data(X_train, X_test):
    """
    Normalizes the input images.
    """
    X_train = X_train.astype('float32') / 255.0
    X_test = X_test.astype('float32') / 255.0
    return X_train, X_test

def build_cifar_cnn_model(input_shape, num_classes):
    """
    Builds a simple CNN model for CIFAR-10.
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
    Main function to train and evaluate the CIFAR-10 CNN model.
    """
    # Load and preprocess data
    (X_train, y_train), (X_test, y_test) = cifar10.load_data()
    X_train, X_test = preprocess_data(X_train, X_test)

    # Build, compile, and train the model
    model = build_cifar_cnn_model(input_shape=(32, 32, 3), num_classes=10)
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])

    print("Training CNN model on CIFAR-10 dataset...")
    model.fit(X_train, y_train, epochs=5, validation_data=(X_test, y_test))

    # Evaluate the model
    print("\nEvaluating model on test data...")
    test_loss, test_acc = model.evaluate(X_test, y_test, verbose=2)
    print(f"\nTest Accuracy: {test_acc:.4f}")

if __name__ == "__main__":
    main()
