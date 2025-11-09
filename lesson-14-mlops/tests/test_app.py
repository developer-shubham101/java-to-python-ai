# Lesson 14: MLOps, Docker & Model Deployment Automation
# Tests for the FastAPI application.
#
# To run these tests:
# pytest

from fastapi.testclient import TestClient
from lesson-14-mlops.app import app
import os
import json
from PIL import Image
import io
import numpy as np

client = TestClient(app)

MODEL_DIR = "models"
REGISTRY_FILE = os.path.join(MODEL_DIR, "model_registry.json")
TEST_MODEL_NAME = "test_model_v1.h5"

def setup_module(module):
    """Create a dummy model and registry for testing."""
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    # Create a dummy model file
    from lesson-14-mlops.train_model import build_dummy_model
    model = build_dummy_model()
    model.save(os.path.join(MODEL_DIR, TEST_MODEL_NAME))

    # Create a dummy registry
    registry = {"latest_model": TEST_MODEL_NAME, "previous_models": []}
    with open(REGISTRY_FILE, "w") as f:
        json.dump(registry, f)

def teardown_module(module):
    """Clean up dummy model and registry after tests."""
    if os.path.exists(os.path.join(MODEL_DIR, TEST_MODEL_NAME)):
        os.remove(os.path.join(MODEL_DIR, TEST_MODEL_NAME))
    if os.path.exists(REGISTRY_FILE):
        os.remove(REGISTRY_FILE)
    if os.path.exists("prediction_logs.txt"):
        os.remove("prediction_logs.txt")

def test_home():
    """Test the home endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Image Classifier API. Visit /docs for more info."}

def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    json_response = response.json()
    assert json_response["status"] == "ok"
    assert json_response["model_loaded"] is True
    assert json_response["model_version"] == TEST_MODEL_NAME

def test_predict():
    """Test the prediction endpoint with a dummy image."""
    # Create a dummy image
    img = Image.new('RGB', (32, 32), color = 'red')
    byte_io = io.BytesIO()
    img.save(byte_io, 'PNG')
    byte_io.seek(0)

    response = client.post("/predict", files={"file": ("test.png", byte_io, "image/png")})
    assert response.status_code == 200
    json_response = response.json()
    assert "predicted_class" in json_response
    assert "confidence" in json_response
    assert "model_version" in json_response
    assert json_response["model_version"] == TEST_MODEL_NAME
    assert os.path.exists("prediction_logs.txt")
