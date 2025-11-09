"""List comprehensions - Pythonic way to build lists.

Instead of loops, use concise one-liners. Heavily used in AI/ML code.
"""


def demonstrate_basic_comprehension() -> None:
    """Basic list comprehension syntax."""
    # Instead of:
    # squares = []
    # for i in range(5):
    #     squares.append(i * i)
    
    # Use list comprehension:
    squares = [i * i for i in range(5)]
    print(f"Squares: {squares}")


def demonstrate_comprehension_with_condition() -> None:
    """List comprehensions with filtering."""
    # Even numbers
    evens = [i for i in range(10) if i % 2 == 0]
    print(f"Even numbers: {evens}")
    
    # Squares of even numbers
    even_squares = [i * i for i in range(10) if i % 2 == 0]
    print(f"Even squares: {even_squares}")


def demonstrate_nested_comprehension() -> None:
    """Nested comprehensions for flattening and creating matrices."""
    # Flatten a matrix
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    
    flattened = [num for row in matrix for num in row]
    print(f"Matrix: {matrix}")
    print(f"Flattened: {flattened}")
    
    # Create a matrix
    matrix2 = [[i * j for j in range(3)] for i in range(3)]
    print(f"Generated matrix: {matrix2}")


def demonstrate_dict_comprehension() -> None:
    """Dictionary comprehensions - build dicts from iterables."""
    # Create dictionary of squares
    squared = {x: x * x for x in range(5)}
    print(f"Squared dict: {squared}")
    
    # Filter dictionary
    scores = {"Alice": 95, "Bob": 80, "Charlie": 70, "David": 90}
    high_scores = {name: score for name, score in scores.items() if score >= 85}
    print(f"High scores: {high_scores}")


def demonstrate_set_comprehension() -> None:
    """Set comprehensions - build sets from iterables."""
    # Create set of squares
    squares_set = {x * x for x in range(5)}
    print(f"Squares set: {squares_set}")
    
    # Unique lengths of words
    words = ["hello", "world", "python", "java"]
    lengths = {len(word) for word in words}
    print(f"Word lengths: {lengths}")


def demonstrate_comprehension_vs_loop() -> None:
    """Compare comprehensions with traditional loops."""
    # Traditional loop
    result_loop = []
    for i in range(5):
        if i % 2 == 0:
            result_loop.append(i * i)
    
    # List comprehension (more Pythonic)
    result_comp = [i * i for i in range(5) if i % 2 == 0]
    
    print(f"Loop result: {result_loop}")
    print(f"Comprehension result: {result_comp}")
    print(f"Results match: {result_loop == result_comp}")


if __name__ == "__main__":
    print("=" * 60)
    print("List Comprehensions")
    print("=" * 60)
    
    print("\n1. Basic Comprehension:")
    demonstrate_basic_comprehension()
    
    print("\n2. Comprehension with Condition:")
    demonstrate_comprehension_with_condition()
    
    print("\n3. Nested Comprehensions:")
    demonstrate_nested_comprehension()
    
    print("\n4. Dictionary Comprehensions:")
    demonstrate_dict_comprehension()
    
    print("\n5. Set Comprehensions:")
    demonstrate_set_comprehension()
    
    print("\n6. Comprehension vs Loop:")
    demonstrate_comprehension_vs_loop()
    
    print("\nNote: Comprehensions are more Pythonic and often faster than loops.")
    print("They're heavily used in AI/ML for data preprocessing and transformations.")

