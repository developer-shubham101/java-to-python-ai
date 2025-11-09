"""Higher-order functions - functions that take or return functions.

Functions are first-class citizens in Python, just like in Java 8+.
"""


def multiply_by(factor: int):
    """Return a function that multiplies by the given factor."""
    def multiply(n: int) -> int:
        return n * factor
    return multiply


def apply_operation(func, x: float, y: float) -> float:
    """Apply a function to two arguments."""
    return func(x, y)


if __name__ == "__main__":
    print("=" * 60)
    print("Higher-Order Functions")
    print("=" * 60)
    
    print("\n1. Function that returns a function:")
    double = multiply_by(2)
    triple = multiply_by(3)
    print(f"double(5) = {double(5)}")
    print(f"triple(5) = {triple(5)}")
    
    print("\n2. Function that takes a function as argument:")
    result1 = apply_operation(lambda a, b: a + b, 5, 3)
    result2 = apply_operation(lambda a, b: a * b, 5, 3)
    print(f"apply_operation(add, 5, 3) = {result1}")
    print(f"apply_operation(multiply, 5, 3) = {result2}")

