"""Python operators - mostly like Java, with a few differences.

// is integer division (like Java's / for ints)
** is exponentiation (power)
and, or, not instead of &&, ||, !
"""


def demonstrate_arithmetic_operators() -> None:
    """Arithmetic operators."""
    a, b = 5, 2
    
    print(f"a = {a}, b = {b}")
    print(f"a + b = {a + b}")  # Addition
    print(f"a - b = {a - b}")  # Subtraction
    print(f"a * b = {a * b}")  # Multiplication
    print(f"a / b = {a / b}")  # Division (always returns float)
    print(f"a // b = {a // b}")  # Integer division (floor division)
    print(f"a % b = {a % b}")  # Modulus
    print(f"a ** b = {a ** b}")  # Exponentiation (power)


def demonstrate_comparison_operators() -> None:
    """Comparison operators - same as Java."""
    a, b = 5, 2
    
    print(f"a = {a}, b = {b}")
    print(f"a == b: {a == b}")  # Equal
    print(f"a != b: {a != b}")  # Not equal
    print(f"a < b: {a < b}")  # Less than
    print(f"a > b: {a > b}")  # Greater than
    print(f"a <= b: {a <= b}")  # Less than or equal
    print(f"a >= b: {a >= b}")  # Greater than or equal


def demonstrate_logical_operators() -> None:
    """Logical operators - Python uses words, not symbols."""
    x, y = True, False
    
    print(f"x = {x}, y = {y}")
    print(f"x and y: {x and y}")  # Logical AND
    print(f"x or y: {x or y}")  # Logical OR
    print(f"not x: {not x}")  # Logical NOT
    
    # Short-circuit evaluation works the same as Java
    print(f"x and (y or True): {x and (y or True)}")


def demonstrate_operator_precedence() -> None:
    """Operator precedence examples."""
    result = 2 + 3 * 4
    print(f"2 + 3 * 4 = {result}")  # Multiplication first
    
    result = (2 + 3) * 4
    print(f"(2 + 3) * 4 = {result}")  # Parentheses first


if __name__ == "__main__":
    print("=" * 60)
    print("Operators")
    print("=" * 60)
    
    print("\n1. Arithmetic Operators:")
    demonstrate_arithmetic_operators()
    
    print("\n2. Comparison Operators:")
    demonstrate_comparison_operators()
    
    print("\n3. Logical Operators:")
    demonstrate_logical_operators()
    
    print("\n4. Operator Precedence:")
    demonstrate_operator_precedence()
    
    print("\nNote: Use 'and', 'or', 'not' instead of &&, ||, !")
    print("// is integer division, ** is power (Java doesn't have **)")

