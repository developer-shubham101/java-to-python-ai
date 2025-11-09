# Lesson 13: End-to-End Image Classification Project
# Step 2: Load and Test the Saved Model

# This script loads the pre-trained CIFAR-10 model and uses it to make a
# prediction on a sample image.
#
# To run this script:
# 1. Make sure you have run `train_model.py` to generate `cifar10_cnn_model.h5`.
# 2. Make sure you have run `get_data.py` to download sample images.
# 3. Run: python -m lesson-13-image-classification.test_model

import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image
import os

def main():
    """Main function to load the model and test it."""
    model_path = "cifar10_cnn_model.h5"
    if not os.path.exists(model_path):
        print(f"Model file not found at {model_path}. Please run train_model.py first.")
        return

    # Load the model
    model = load_model(model_path)
    print("Model loaded successfully.")

    # Class names for CIFAR-10
    class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer',
                   'dog', 'frog', 'horse', 'ship', 'truck']

    # Path to a sample image
    image_path = os.path.join(os.path.dirname(__file__), "data", "cat.jpg")
    if not os.path.exists(image_path):
        print(f"Sample image not found at {image_path}. Please run get_data.py.")
        return

    # Load and preprocess the image
    img = Image.open(image_path).resize((32, 32))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Make a prediction
    predictions = model.predict(img_array)
    predicted_class_index = np.argmax(predictions)
    predicted_class_name = class_names[predicted_class_index]
    confidence = np.max(predictions) * 100

    print(f"\nPrediction for image: {os.path.basename(image_path)}")
    print(f"Predicted class: {predicted_class_name}")
    print(f"Confidence: {confidence:.2f}%")

if __name__ == "__main__":
    main()
