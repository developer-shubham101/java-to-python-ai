"""NumPy linear algebra operations.

Matrix multiplication, transpose, and statistical functions
that are essential for machine learning.
"""

import numpy as np


def demonstrate_matrix_ops() -> None:
    """Matrix operations: dot product, transpose."""
    a = np.array([[1, 2], [3, 4]])
    b = np.array([[5, 6], [7, 8]])
    
    print("Matrix A:")
    print(a)
    print("\nMatrix B:")
    print(b)
    
    # Dot product
    dot_product = np.dot(a, b)
    print("\nDot product (A @ B):")
    print(dot_product)
    
    # Alternative syntax
    dot_alt = a @ b
    print("\nUsing @ operator:")
    print(dot_alt)
    
    # Transpose
    print("\nTranspose of A:")
    print(a.T)


def demonstrate_statistics() -> None:
    """Statistical operations: mean, median, std, min, max, sum."""
    arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    print(f"Array: {arr}")
    print(f"Mean: {np.mean(arr)}")
    print(f"Median: {np.median(arr)}")
    print(f"Std: {np.std(arr)}")
    print(f"Min: {np.min(arr)}")
    print(f"Max: {np.max(arr)}")
    print(f"Sum: {np.sum(arr)}")


if __name__ == "__main__":
    print("=" * 60)
    print("NumPy Linear Algebra & Statistics")
    print("=" * 60)
    
    print("\n1. Matrix Operations:")
    demonstrate_matrix_ops()
    
    print("\n2. Statistical Operations:")
    demonstrate_statistics()

