"""NumPy array creation.

NumPy arrays are faster than Python lists for numerical operations.
They're the foundation of most ML/AI libraries.
"""

import numpy as np


def demonstrate_basic_creation() -> None:
    """Create arrays from lists."""
    # From list
    a = np.array([1, 2, 3])
    print(f"From list: {a}")
    
    # Multi-dimensional
    b = np.array([[1, 2], [3, 4]])
    print(f"2D array:\n{b}")


def demonstrate_special_arrays() -> None:
    """Create arrays with zeros, ones, random values, etc."""
    # Zeros
    zeros = np.zeros((2, 3))
    print(f"Zeros (2x3):\n{zeros}")
    
    # Ones
    ones = np.ones((3, 3))
    print(f"Ones (3x3):\n{ones}")
    
    # Random
    random = np.random.rand(2, 2)
    print(f"Random (2x2):\n{random}")
    
    # Identity matrix
    identity = np.eye(3)
    print(f"Identity (3x3):\n{identity}")


def demonstrate_ranges() -> None:
    """Create arrays with ranges using arange and linspace."""
    # Arange
    arr = np.arange(0, 10, 2)
    print(f"arange(0, 10, 2): {arr}")
    
    # Linspace
    lin = np.linspace(0, 1, 5)
    print(f"linspace(0, 1, 5): {lin}")


if __name__ == "__main__":
    print("=" * 60)
    print("NumPy Array Creation")
    print("=" * 60)
    
    print("\n1. Basic Creation:")
    demonstrate_basic_creation()
    
    print("\n2. Special Arrays:")
    demonstrate_special_arrays()
    
    print("\n3. Ranges:")
    demonstrate_ranges()

