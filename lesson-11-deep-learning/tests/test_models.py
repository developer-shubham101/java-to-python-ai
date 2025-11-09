# Lesson 11: Deep Learning Foundations with TensorFlow & Keras
# Tests for the implemented models.

import pytest
from lesson-11-deep-learning.simple_neural_network import build_regression_model
from lesson-11-deep-learning.mnist_classification import build_classification_model
from lesson-11-deep-learning.coding_exercise import build_xor_model

def test_build_regression_model():
    """
    Tests if the regression model can be built.
    """
    model = build_regression_model(input_shape=[1])
    assert model is not None
    assert len(model.layers) == 3

def test_build_classification_model():
    """
    Tests if the classification model can be built.
    """
    model = build_classification_model(input_shape=(784,), num_classes=10)
    assert model is not None
    assert len(model.layers) == 3

def test_build_xor_model():
    """
    Tests if the XOR model can be built.
    """
    model = build_xor_model()
    assert model is not None
    assert len(model.layers) == 2
