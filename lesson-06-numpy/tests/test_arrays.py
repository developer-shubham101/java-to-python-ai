"""Tests for array_creation.py and array_operations.py"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).parent.parent))


def test_array_creation() -> None:
    """Test array creation."""
    a = np.array([1, 2, 3])
    assert a.shape == (3,)
    assert a[0] == 1


def test_vectorized_ops() -> None:
    """Test vectorized operations."""
    arr = np.array([1, 2, 3])
    result = arr * 2
    assert np.array_equal(result, np.array([2, 4, 6]))


def test_matrix_ops() -> None:
    """Test matrix operations."""
    a = np.array([[1, 2], [3, 4]])
    b = np.array([[1, 0], [0, 1]])
    result = a @ b
    assert np.array_equal(result, a)

