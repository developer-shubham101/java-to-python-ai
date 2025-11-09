# Lesson 15: Cloud Deployment
# Tests for the Gradio application.
#
# To run these tests:
# pytest

import os
from unittest.mock import patch
import pytest

# Set a dummy model path before importing the app
DUMMY_MODEL_PATH = "models/dummy_test_model.h5"
os.environ["MODEL_PATH"] = DUMMY_MODEL_PATH

# Mock Gradio's launch method to avoid starting a server during tests
@patch('gradio.Interface.launch')
def test_app_initialization(mock_launch):
    """
    Tests if the Gradio app can be imported and initialized without errors.
    """
    try:
        # Importing the app will execute the script and create the Gradio interface
        from lesson-15-cloud-deployment.app import demo
        
        # Assert that the Gradio Interface object was created
        assert demo is not None
        assert demo.title == "CIFAR-10 Image Classifier"
        
        # Check that the dummy model was created since the real one doesn't exist
        assert os.path.exists(DUMMY_MODEL_PATH)

    finally:
        # Clean up the dummy model file
        if os.path.exists(DUMMY_MODEL_PATH):
            os.remove(DUMMY_MODEL_PATH)
        # Clean up the environment variable
        del os.environ["MODEL_PATH"]

# You can add more tests here to check the 'predict' function directly
def test_predict_function():
    """
    Tests the predict function with a dummy image.
    """
    from lesson-15-cloud-deployment.app import predict
    from PIL import Image
    import numpy as np

    # Create a dummy black image
    dummy_image = Image.new('RGB', (100, 100), 'black')
    
    # Call the predict function
    predictions = predict(dummy_image)

    # Assert that the output is a dictionary and contains the correct keys
    assert isinstance(predictions, dict)
    assert len(predictions) == 10 # There are 10 classes
    assert "cat" in predictions
    assert "dog" in predictions

    # Check that probabilities are floats and sum to approximately 1.0
    assert all(isinstance(p, float) for p in predictions.values())
    assert np.isclose(sum(predictions.values()), 1.0, atol=1e-5)
