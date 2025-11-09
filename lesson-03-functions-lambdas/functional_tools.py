"""Functional programming tools: map, filter, reduce.

Similar to Java Streams, but Python also has list comprehensions
which are often more Pythonic.
"""

from functools import reduce


def demonstrate_map() -> None:
    """Apply a function to each element with map()."""
    nums = [1, 2, 3, 4]
    result = map(lambda x: x * 2, nums)
    print(f"Original: {nums}")
    print(f"Mapped (x * 2): {list(result)}")


def demonstrate_filter() -> None:
    """Filter elements with filter()."""
    nums = [1, 2, 3, 4, 5]
    evens = filter(lambda x: x % 2 == 0, nums)
    print(f"Original: {nums}")
    print(f"Filtered (even): {list(evens)}")


def demonstrate_reduce() -> None:
    """Reduce a sequence to a single value."""
    nums = [1, 2, 3, 4]
    product = reduce(lambda a, b: a * b, nums)
    print(f"Original: {nums}")
    print(f"Product (reduce): {product}")
    
    # Sum
    total = reduce(lambda a, b: a + b, nums)
    print(f"Sum (reduce): {total}")


def demonstrate_comprehensions_vs_functional() -> None:
    """Compare list comprehensions with map/filter."""
    nums = list(range(5))
    
    # Using map
    squares_map = list(map(lambda x: x**2, nums))
    
    # Using comprehension (more Pythonic)
    squares_comp = [x**2 for x in nums]
    
    print(f"Numbers: {nums}")
    print(f"Squares (map): {squares_map}")
    print(f"Squares (comprehension): {squares_comp}")
    print(f"Results match: {squares_map == squares_comp}")


if __name__ == "__main__":
    print("=" * 60)
    print("Functional Programming Tools")
    print("=" * 60)
    
    print("\n1. Map:")
    demonstrate_map()
    
    print("\n2. Filter:")
    demonstrate_filter()
    
    print("\n3. Reduce:")
    demonstrate_reduce()
    
    print("\n4. Comprehensions vs Functional:")
    demonstrate_comprehensions_vs_functional()
    
    print("\nNote: List comprehensions are often more Pythonic than map/filter.")

