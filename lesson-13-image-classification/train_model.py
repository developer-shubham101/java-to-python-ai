# Lesson 13: End-to-End Image Classification Project
# Step 1: Train the Model

# This script trains a Convolutional Neural Network (CNN) on the CIFAR-10
# dataset and saves the trained model to a file.
#
# To run this script:
# python -m lesson-13-image-classification.train_model

import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import cifar10

def preprocess_data(X_train, X_test):
    """Normalizes the image data."""
    return X_train / 255.0, X_test / 255.0

def build_model(input_shape, num_classes):
    """Builds and compiles the CNN model."""
    model = models.Sequential([
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=input_shape),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Flatten(),
        layers.Dense(64, activation='relu'),
        layers.Dense(num_classes, activation='softmax')
    ])
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])
    return model

def main():
    """Main function to train and save the model."""
    # Load and preprocess data
    (X_train, y_train), (X_test, y_test) = cifar10.load_data()
    X_train, X_test = preprocess_data(X_train, X_test)

    # Build and train the model
    model = build_model(input_shape=(32, 32, 3), num_classes=10)
    print("Training CIFAR-10 model...")
    model.fit(X_train, y_train, epochs=5, validation_data=(X_test, y_test))

    # Evaluate the model
    test_loss, test_acc = model.evaluate(X_test, y_test, verbose=2)
    print(f"\nTest Accuracy: {test_acc:.4f}")

    # Save the model
    model_path = "cifar10_cnn_model.h5"
    model.save(model_path)
    print(f"Model saved to {model_path}")

if __name__ == "__main__":
    main()
