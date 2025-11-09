# Lesson 12: Deep Learning Advanced - CNNs, RNNs & Transfer Learning
# Tests for the implemented models.

import pytest
from lesson-12-advanced-dl.cnn_mnist_classifier import build_cnn_model
from lesson-12-advanced-dl.rnn_sentiment_analysis import build_rnn_model
from lesson-12-advanced-dl.transfer_learning_mobilenet import build_transfer_model
from lesson-12-advanced-dl.coding_exercise import build_cifar_cnn_model

def test_build_cnn_model():
    """
    Tests if the CNN model for MNIST can be built.
    """
    model = build_cnn_model(input_shape=(28, 28, 1), num_classes=10)
    assert model is not None
    assert len(model.layers) == 7

def test_build_rnn_model():
    """
    Tests if the RNN model for sentiment analysis can be built.
    """
    model = build_rnn_model(num_words=10000, embedding_dim=32, max_len=100)
    assert model is not None
    assert len(model.layers) == 3

def test_build_transfer_model():
    """
    Tests if the transfer learning model can be built.
    """
    model = build_transfer_model(input_shape=(128, 128, 3), num_classes=1)
    assert model is not None
    assert len(model.layers) == 3
    assert model.layers[0].trainable is False

def test_build_cifar_cnn_model():
    """
    Tests if the CNN model for CIFAR-10 can be built.
    """
    model = build_cifar_cnn_model(input_shape=(32, 32, 3), num_classes=10)
    assert model is not None
    assert len(model.layers) == 7
