# Lesson 13: End-to-End Image Classification Project
# Tests for the FastAPI application.

import pytest
from fastapi.testclient import TestClient
from lesson-13-image-classification.app import app

client = TestClient(app)

def test_read_main():
    """
    Tests the root endpoint of the API.
    """
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the CIFAR-10 Image Classifier API. Visit /docs for more info."}

# A more complete test would mock the model and test the /predict endpoint.
# For this project, we'll keep it simple.
