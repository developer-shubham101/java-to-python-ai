"""NumPy array operations and properties."""

import numpy as np


def demonstrate_properties() -> None:
    """Array properties: shape, dimensions, size, data type."""
    a = np.array([[1, 2, 3], [4, 5, 6]])
    print(f"Array:\n{a}")
    print(f"Shape: {a.shape}")
    print(f"Dimensions: {a.ndim}")
    print(f"Size: {a.size}")
    print(f"Data type: {a.dtype}")


def demonstrate_indexing() -> None:
    """Indexing and slicing arrays."""
    arr = np.array([10, 20, 30, 40, 50])
    print(f"Array: {arr}")
    print(f"arr[0]: {arr[0]}")
    print(f"arr[-1]: {arr[-1]}")
    print(f"arr[1:4]: {arr[1:4]}")
    
    # Multi-dimensional
    m = np.array([[1, 2, 3], [4, 5, 6]])
    print(f"\n2D Array:\n{m}")
    print(f"m[0, 2]: {m[0, 2]}")
    print(f"m[:, 1]: {m[:, 1]}")
    print(f"m[1, :]: {m[1, :]}")


def demonstrate_vectorized_ops() -> None:
    """Vectorized operations - no loops needed."""
    nums = np.array([1, 2, 3, 4])
    print(f"Original: {nums}")
    print(f"Multiply by 2: {nums * 2}")
    print(f"Add 10: {nums + 10}")
    print(f"Square: {nums ** 2}")
    
    # Element-wise operations
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    print(f"\na: {a}, b: {b}")
    print(f"a + b: {a + b}")
    print(f"a * b: {a * b}")


if __name__ == "__main__":
    print("=" * 60)
    print("NumPy Array Operations")
    print("=" * 60)
    
    print("\n1. Array Properties:")
    demonstrate_properties()
    
    print("\n2. Indexing and Slicing:")
    demonstrate_indexing()
    
    print("\n3. Vectorized Operations:")
    demonstrate_vectorized_ops()

