"""Coding exercise: functions and functional programming.

Practice with factorial, map, filter, and reduce.
"""

from functools import reduce


def factorial(n: int) -> int:
    """Calculate factorial recursively."""
    return 1 if n == 0 else n * factorial(n - 1)


def main() -> None:
    """Run the exercise."""
    print("=" * 60)
    print("Coding Exercise: Functions & Functional Programming")
    print("=" * 60)
    
    # 1. Factorial
    print(f"\n1. Factorial of 5: {factorial(5)}")
    
    # 2. Map and filter
    nums = list(range(1, 11))
    squared_evens = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, nums)))
    print(f"\n2. Squared evens from 1-10: {squared_evens}")
    
    # 3. Reduce
    product = reduce(lambda a, b: a * b, [1, 2, 3, 4])
    print(f"\n3. Product of [1,2,3,4]: {product}")


if __name__ == "__main__":
    main()

