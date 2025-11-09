"""Type checking in Python.

Unlike Java's compile-time checking, Python checks types at runtime.
Use type() or isinstance() to check what type something is.
"""


def demonstrate_type_function() -> None:
    """Check types with type()."""
    x = 10
    print(f"x = {x}")
    print(f"type(x) = {type(x)}")
    print(f"type(x).__name__ = {type(x).__name__}")


def demonstrate_isinstance_function() -> None:
    """Use isinstance() - it's usually better than type()."""
    x = 10
    name = "Alice"
    value = 3.14
    
    print(f"isinstance(x, int) = {isinstance(x, int)}")
    print(f"isinstance(name, str) = {isinstance(name, str)}")
    print(f"isinstance(value, float) = {isinstance(value, float)}")
    print(f"isinstance(x, str) = {isinstance(x, str)}")  # False


def demonstrate_type_reassignment() -> None:
    """Variables can change types."""
    x = 42
    print(f"x = {x}, type: {type(x)}")
    
    x = "Hello"
    print(f"x = {x}, type: {type(x)}")
    
    x = 3.14
    print(f"x = {x}, type: {type(x)}")


def safe_type_check(value) -> str:
    """Check the type of a value and return a description."""
    if isinstance(value, int):
        return f"Integer: {value}"
    elif isinstance(value, str):
        return f"String: {value}"
    elif isinstance(value, float):
        return f"Float: {value}"
    else:
        return f"Other type ({type(value).__name__}): {value}"


if __name__ == "__main__":
    print("=" * 60)
    print("Type Checking")
    print("=" * 60)
    
    print("\n1. Using type():")
    demonstrate_type_function()
    
    print("\n2. Using isinstance() (preferred):")
    demonstrate_isinstance_function()
    
    print("\n3. Type Reassignment:")
    demonstrate_type_reassignment()
    
    print("\n4. Practical Example - Safe Type Checking:")
    print(safe_type_check(42))
    print(safe_type_check("Hello"))
    print(safe_type_check(3.14))
    print(safe_type_check([1, 2, 3]))
    
    print("\nNote: isinstance() handles inheritance better than type().")
    print("Since types can change at runtime, checking is sometimes necessary.")

