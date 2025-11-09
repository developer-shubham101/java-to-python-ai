# Lesson 14: MLOps, Docker & Model Deployment Automation
# This script creates a FastAPI web service to serve a trained model.
# It includes model versioning by loading the latest model from a registry.
#
# To run this API:
# 1. Make sure a trained model (e.g., 'cifar10_cnn_model.h5') is in the 'models' directory.
# 2. Create a 'model_registry.json' file.
# 3. Run the command: `uvicorn lesson-14-mlops.app:app --reload`
# 4. Open your browser to http://127.0.0.1:8000/docs to test the API.

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image
import io
import os
import json
from datetime import datetime

# Initialize the FastAPI app
app = FastAPI(title="Image Classifier API",
              description="An API to classify images with versioned model loading.")

# --- Model Versioning ---
MODEL_DIR = "models"
REGISTRY_FILE = os.path.join(MODEL_DIR, "model_registry.json")

def get_latest_model_path() -> str:
    """Reads the model registry to find the path of the latest model."""
    if not os.path.exists(REGISTRY_FILE):
        raise FileNotFoundError(f"Model registry not found at {REGISTRY_FILE}")
    
    with open(REGISTRY_FILE, "r") as f:
        registry = json.load(f)
    
    latest_model_filename = registry.get("latest_model")
    if not latest_model_filename:
        raise ValueError("Latest model not specified in registry.")
        
    return os.path.join(MODEL_DIR, latest_model_filename)

# Load the trained model
try:
    model_path = get_latest_model_path()
    if not os.path.exists(model_path):
        raise RuntimeError(f"Model file not found at {model_path}. Please run train_model.py first.")
    model = load_model(model_path)
except (FileNotFoundError, ValueError, RuntimeError) as e:
    print(f"Error loading model: {e}")
    model = None # Set model to None if loading fails

# Define the class names
class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer',
               'dog', 'frog', 'horse', 'ship', 'truck']

@app.get("/", tags=["General"])
def home():
    """A simple greeting endpoint."""
    return {"message": "Welcome to the Image Classifier API. Visit /docs for more info."}

@app.post("/predict", tags=["Prediction"])
async def predict(file: UploadFile = File(...)):
    """
    Receives an image file, preprocesses it, and returns the predicted class
    and confidence score using the loaded model.
    """
    if model is None:
        return JSONResponse(status_code=503, content={"error": "Model is not loaded. Please check server logs."})

    try:
        # Read the image file
        contents = await file.read()
        img = Image.open(io.BytesIO(contents)).resize((32, 32))

        # Preprocess the image
        img_array = np.array(img) / 255.0
        
        if len(img_array.shape) == 2:
            img_array = np.stack((img_array,) * 3, axis=-1)
        
        if img_array.shape[2] == 4: # RGBA to RGB
            img_array = img_array[..., :3]

        img_array = np.expand_dims(img_array, axis=0)

        # Make prediction
        preds = model.predict(img_array)
        pred_class_index = np.argmax(preds[0])
        pred_class = class_names[pred_class_index]
        confidence = float(np.max(preds[0]))

        # Log prediction stats
        with open("prediction_logs.txt", "a") as log_file:
            log_file.write(f"{datetime.now().isoformat()} - Class: {pred_class}, Confidence: {confidence:.2%}\n")

        return JSONResponse(content={
            "predicted_class": pred_class,
            "confidence": f"{confidence:.2%}",
            "model_version": os.path.basename(model_path)
        })
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@app.get("/health", tags=["General"])
def health_check():
    """Health check endpoint to verify model loading."""
    if model:
        return {"status": "ok", "model_loaded": True, "model_version": os.path.basename(model_path)}
    else:
        return {"status": "error", "model_loaded": False, "message": "Model could not be loaded."}