# Lesson 12: Deep Learning Advanced - CNNs, RNNs & Transfer Learning
# Transfer Learning with MobileNetV2

# This script demonstrates the concept of transfer learning by using the
# pre-trained MobileNetV2 model. It shows how to load the model, freeze its
# base layers, and add a custom classification head.
#
# To run this script:
# python -m lesson-12-advanced-dl.transfer_learning_mobilenet

from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import models, layers

def build_transfer_model(input_shape, num_classes):
    """
    Builds a transfer learning model using MobileNetV2 as the base.
    """
    # Load the pre-trained MobileNetV2 model without the top classification layer
    base_model = MobileNetV2(weights='imagenet',
                             include_top=False,
                             input_shape=input_shape)
    
    # Freeze the base model so its weights are not updated during training
    base_model.trainable = False

    # Create a new model on top
    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.Dense(num_classes, activation='sigmoid') # Assuming binary classification
    ])
    
    return model

def main():
    """
    Main function to build and summarize the transfer learning model.
    """
    input_shape = (128, 128, 3)
    num_classes = 1 # For binary classification

    # Build the model
    model = build_transfer_model(input_shape, num_classes)

    # Compile the model
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])

    # Print the model summary to show the architecture
    print("Transfer Learning Model Summary:")
    model.summary()
    
    print("\nModel is ready for training on a custom dataset.")
    print("The base MobileNetV2 layers are frozen, and only the new classification head will be trained.")

if __name__ == "__main__":
    main()
