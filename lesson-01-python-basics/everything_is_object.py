"""Everything in Python is an object.

Unlike Java where primitives aren't objects, in Python even int and bool
are objects with methods. You can call methods on anything.
"""


def demonstrate_string_methods() -> None:
    """String methods."""
    name = "Alice"
    
    print(f"Original: {name}")
    print(f"Upper: {name.upper()}")
    print(f"Lower: {name.lower()}")
    print(f"Capitalize: {name.capitalize()}")
    print(f"Length: {len(name)}")
    print(f"Starts with 'A': {name.startswith('A')}")


def demonstrate_int_methods() -> None:
    """Even integers are objects with methods."""
    x = 42
    
    print(f"x = {x}")
    print(f"Type: {type(x)}")
    print(f"Bit length: {x.bit_length()}")
    print(f"Real part: {x.real}")
    print(f"Imaginary part: {x.imag}")
    
    # Integers have methods
    print(f"As binary: {bin(x)}")
    print(f"As hex: {hex(x)}")


def demonstrate_bool_methods() -> None:
    """Booleans are objects too."""
    is_valid = True
    
    print(f"is_valid = {is_valid}")
    print(f"Type: {type(is_valid)}")
    print(f"String representation: {str(is_valid)}")
    print(f"Integer representation: {int(is_valid)}")  # True = 1, False = 0


def demonstrate_float_methods() -> None:
    """Float methods."""
    pi = 3.14159
    
    print(f"pi = {pi}")
    print(f"Type: {type(pi)}")
    print(f"Real part: {pi.real}")
    print(f"Imaginary part: {pi.imag}")
    print(f"As integer: {int(pi)}")
    print(f"Rounded: {round(pi, 2)}")


def demonstrate_none_object() -> None:
    """None is an object too."""
    result = None
    
    print(f"result = {result}")
    print(f"Type: {type(result)}")
    print(f"Is None: {result is None}")  # Use 'is' for None comparison
    print(f"String representation: {str(result)}")


if __name__ == "__main__":
    print("=" * 60)
    print("Everything Is an Object")
    print("=" * 60)
    
    print("\n1. String Methods:")
    demonstrate_string_methods()
    
    print("\n2. Integer Methods:")
    demonstrate_int_methods()
    
    print("\n3. Boolean Methods:")
    demonstrate_bool_methods()
    
    print("\n4. Float Methods:")
    demonstrate_float_methods()
    
    print("\n5. None Object:")
    demonstrate_none_object()
    
    print("\nNote: In Java primitives aren't objects. In Python, everything is.")
    print("This makes the language more consistent.")

