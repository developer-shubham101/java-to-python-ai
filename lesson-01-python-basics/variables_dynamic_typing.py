"""Python's dynamic typing - variables can change types at runtime.

Unlike Java where you declare types, Python infers them automatically.
You can even reassign a variable to a completely different type.
"""


def demonstrate_dynamic_typing() -> None:
    """Show how variables can change types in Python."""
    # Initial assignment - Python infers the type
    x = 10
    print(f"x = {x}, type: {type(x)}")
    
    # Reassign to a different type - perfectly valid in Python
    x = "Now I'm a string"
    print(f"x = {x}, type: {type(x)}")
    
    # Another example
    name = "Alice"
    print(f"name = {name}, type: {type(name)}")
    
    # Variables can be reassigned to any type
    name = 42
    print(f"name = {name}, type: {type(name)}")


def demonstrate_variable_assignment() -> None:
    """Basic variable assignment examples."""
    # Integer
    x = 10
    print(f"Integer: x = {x}")
    
    # String
    name = "Alice"
    print(f"String: name = {name}")
    
    # Float
    pi = 3.14
    print(f"Float: pi = {pi}")
    
    # Boolean
    is_valid = True
    print(f"Boolean: is_valid = {is_valid}")


if __name__ == "__main__":
    print("=" * 60)
    print("Dynamic Typing Demonstration")
    print("=" * 60)
    print("\n1. Basic Variable Assignment:")
    demonstrate_variable_assignment()
    
    print("\n2. Dynamic Type Changes:")
    demonstrate_dynamic_typing()
    
    print("\nNote: In Java this would cause a compile error. Python allows it but be careful!")

