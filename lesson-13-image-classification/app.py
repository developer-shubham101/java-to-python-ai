# Lesson 13: End-to-End Image Classification Project
# Step 3: Create a FastAPI App for Deployment

# This script creates a FastAPI web service to serve the trained CIFAR-10 model.
# It provides an endpoint to upload an image and receive a classification prediction.
#
# To run this API:
# 1. Make sure `cifar10_cnn_model.h5` exists (run train_model.py).
# 2. Run the command: `uvicorn lesson-13-image-classification.app:app --reload`
# 3. Open your browser to http://127.0.0.1:8000/docs to test the API.

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image
import io
import os

# Initialize the FastAPI app
app = FastAPI(title="CIFAR-10 Image Classifier",
              description="An API to classify images from the CIFAR-10 dataset.")

# Load the trained model
model_path = "cifar10_cnn_model.h5"
if not os.path.exists(model_path):
    raise RuntimeError(f"Model file not found at {model_path}. Please run train_model.py first.")
model = load_model(model_path)

# Define the class names
class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer',
               'dog', 'frog', 'horse', 'ship', 'truck']

@app.get("/", tags=["General"])
def home():
    """A simple greeting endpoint."""
    return {"message": "Welcome to the CIFAR-10 Image Classifier API. Visit /docs for more info."}

@app.post("/predict", tags=["Prediction"])
async def predict(file: UploadFile = File(...)):
    """
    Receives an image file, preprocesses it, and returns the predicted class
    and confidence score.
    """
    try:
        # Read the image file
        contents = await file.read()
        img = Image.open(io.BytesIO(contents)).resize((32, 32))

        # Preprocess the image
        img_array = np.array(img) / 255.0
        
        # If the image is grayscale, convert it to RGB
        if len(img_array.shape) == 2:
            img_array = np.stack((img_array,) * 3, axis=-1)
        
        # Ensure the image has 3 channels
        if img_array.shape[2] == 4: # RGBA to RGB
            img_array = img_array[..., :3]

        img_array = np.expand_dims(img_array, axis=0)

        # Make prediction
        preds = model.predict(img_array)
        pred_class_index = np.argmax(preds[0])
        pred_class = class_names[pred_class_index]
        confidence = float(np.max(preds[0]))

        return JSONResponse(content={
            "predicted_class": pred_class,
            "confidence": f"{confidence:.2%}",
            "all_probabilities": {name: f"{float(p):.2%}" for name, p in zip(class_names, preds[0])}
        })
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
