"""Lambda functions - anonymous functions.

Java: n -> n * n
Python: lambda n: n * n

Lambdas are single-line anonymous functions.
"""


def demonstrate_basic_lambda() -> None:
    """Basic lambda examples."""
    square = lambda x: x ** 2
    print(f"square(5) = {square(5)}")
    
    # Lambda with multiple arguments
    add = lambda x, y: x + y
    print(f"add(3, 4) = {add(3, 4)}")


def demonstrate_lambda_with_map() -> None:
    """Use lambdas with map()."""
    nums = [1, 2, 3]
    squares = map(lambda n: n * n, nums)
    print(f"Original: {nums}")
    print(f"Squares: {list(squares)}")


def demonstrate_lambda_sorting() -> None:
    """Use lambdas for custom sorting."""
    data = ["apple", "banana", "pear"]
    sorted_by_length = sorted(data, key=lambda s: len(s))
    print(f"Original: {data}")
    print(f"Sorted by length: {sorted_by_length}")


if __name__ == "__main__":
    print("=" * 60)
    print("Lambda Functions")
    print("=" * 60)
    
    print("\n1. Basic Lambda:")
    demonstrate_basic_lambda()
    
    print("\n2. Lambda with map:")
    demonstrate_lambda_with_map()
    
    print("\n3. Lambda for Sorting:")
    demonstrate_lambda_sorting()

