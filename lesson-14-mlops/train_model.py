# Lesson 14: MLOps, Docker & Model Deployment Automation
# This script simulates model training and implements model versioning.
# It creates a dummy model, saves it with a versioned filename, and updates a model registry.
#
# To run this script:
# python -m lesson-14-mlops.train_model

import os
import json
from datetime import datetime
import tensorflow as tf
from tensorflow.keras import layers, models

MODEL_DIR = "models"
REGISTRY_FILE = os.path.join(MODEL_DIR, "model_registry.json")

def build_dummy_model():
    """Builds a simple, non-trained model for demonstration purposes."""
    model = models.Sequential([
        layers.Input(shape=(32, 32, 3)),
        layers.Conv2D(32, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Flatten(),
        layers.Dense(10, activation='softmax')
    ])
    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])
    return model

def update_model_registry(new_model_filename: str):
    """Updates the JSON model registry with the new model version."""
    registry = {"latest_model": "", "previous_models": []}
    if os.path.exists(REGISTRY_FILE):
        with open(REGISTRY_FILE, "r") as f:
            try:
                registry = json.load(f)
            except json.JSONDecodeError:
                pass  # Keep default registry if file is empty or corrupt

    # Update the registry
    if registry["latest_model"]:
        registry["previous_models"].insert(0, registry["latest_model"])
        # Keep only the last 5 previous models
        registry["previous_models"] = registry["previous_models"][:5]

    registry["latest_model"] = new_model_filename

    # Write the updated registry back to the file
    with open(REGISTRY_FILE, "w") as f:
        json.dump(registry, f, indent=4)
    print(f"Model registry updated. Latest model is now: {new_model_filename}")

def main():
    """Main function to 'train' and version the model."""
    # Ensure the models directory exists
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Generate a version string based on the current timestamp
    version = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_filename = f"cifar10_v{version}.h5"
    model_path = os.path.join(MODEL_DIR, model_filename)

    # Build and save the dummy model
    print("Building a dummy model...")
    model = build_dummy_model()
    
    # Simulate training by printing a message
    print("Simulating model training...")
    # In a real scenario, model.fit() would be called here.
    
    print(f"Saving model to {model_path}...")
    model.save(model_path)
    print("Model saved successfully.")

    # Update the model registry
    update_model_registry(model_filename)

if __name__ == "__main__":
    main()