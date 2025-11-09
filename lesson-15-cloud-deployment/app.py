# Lesson 15: Cloud Deployment — AWS, GCP & Hugging Face Spaces
# This script creates a web interface for the CIFAR-10 image classifier using Gradio.
# It's designed to be easily deployed to Hugging Face Spaces.
#
# To run this app:
# 1. Make sure a trained model (e.g., 'cifar10_cnn_model.h5') is available.
# 2. Run the command: `python -m lesson-15-cloud-deployment.app`
# 3. The Gradio interface will launch in your browser.

import gradio as gr
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image
import os

# --- Model Loading ---
# In a real Hugging Face Space, you would upload the model file alongside this app.
# For local testing, we assume the model is in a 'models' directory.
MODEL_PATH = os.getenv("MODEL_PATH", "models/cifar10_v20251109_120000.h5") # Default for local

def load_model_from_path(path):
    """Loads the model, creating a dummy one if it doesn't exist."""
    if not os.path.exists(path):
        print(f"Warning: Model not found at {path}. Creating a dummy model for UI testing.")
        from tensorflow.keras import layers, models
        
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(path), exist_ok=True)

        model = models.Sequential([
            layers.Input(shape=(32, 32, 3)),
            layers.Flatten(),
            layers.Dense(10, activation='softmax')
        ])
        model.compile(optimizer='adam', loss='sparse_categorical_crossentropy')
        model.save(path)
    return load_model(path)

model = load_model_from_path(MODEL_PATH)

# Define the class names for CIFAR-10
class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer',
               'dog', 'frog', 'horse', 'ship', 'truck']

def predict(input_image: Image.Image) -> dict:
    """
    Takes a PIL image, preprocesses it, and returns a dictionary of
    class probabilities.
    """
    if input_image is None:
        return {name: 0.0 for name in class_names}
        
    # Preprocess the image to match model's input requirements
    img = input_image.resize((32, 32))
    img_array = np.array(img) / 255.0
    
    # Ensure 3 channels (for grayscale images)
    if len(img_array.shape) == 2:
        img_array = np.stack([img_array] * 3, axis=-1)

    # Remove alpha channel if present
    if img_array.shape[2] == 4:
        img_array = img_array[:, :, :3]
        
    img_array = np.expand_dims(img_array, axis=0)

    # Make prediction
    predictions = model.predict(img_array)[0]
    
    # Format the output as a dictionary of labels and probabilities
    confidences = {class_names[i]: float(predictions[i]) for i in range(10)}
    
    return confidences

# --- Gradio Interface ---
# Create the user interface for the image classifier
demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="pil", label="Upload an Image"),
    outputs=gr.Label(num_top_classes=3, label="Predictions"),
    title="CIFAR-10 Image Classifier",
    description="Upload an image from the CIFAR-10 dataset (airplane, car, bird, etc.) to see the model's prediction.",
    examples=[
        # In a real scenario, you'd place example images here.
        # e.g., ["examples/cat.jpg", "examples/car.png"]
    ],
    allow_flagging="never"
)

if __name__ == "__main__":
    print("Launching Gradio interface...")
    # The `launch()` method creates a web server and provides a public URL if `share=True`
    demo.launch()
