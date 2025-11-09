"""Input and output in Python.

Java: System.out.println("Hello " + name);
Python: print("Hello", name) or print(f"Hello {name}")

F-strings are the modern way to format strings.
"""


def demonstrate_print_basic() -> None:
    """Basic print() examples."""
    name = "Alice"
    print("Hello", name)  # Multiple arguments are separated by space


def demonstrate_f_strings() -> None:
    """F-strings - the best way to format strings in Python."""
    name = "Alice"
    age = 30
    
    # F-string syntax: f"..."
    print(f"Hello {name}")
    print(f"Hello {name}, you are {age} years old")
    
    # Can include expressions
    print(f"Next year you'll be {age + 1} years old")
    
    # Can include method calls
    print(f"Name in uppercase: {name.upper()}")


def demonstrate_input_function() -> None:
    """Get user input - always returns a string, so convert if needed."""
    # Basic input
    name = input("Enter your name: ")
    print(f"Hi {name}!")
    
    # Input with type conversion
    age_str = input("Enter your age: ")
    age = int(age_str)  # Convert string to integer
    print(f"You are {age} years old")
    
    # Or combine in one line
    age = int(input("Enter your age: "))
    print(f"Next year you'll be {age + 1} years old")


def demonstrate_print_variations() -> None:
    """Different print() options."""
    # Multiple arguments
    print("Hello", "World", "!")
    
    # Custom separator
    print("Hello", "World", sep="-")
    
    # Custom end character
    print("Hello", end=" ")
    print("World")
    
    # Combining sep and end
    print("a", "b", "c", sep=", ", end=".\n")


if __name__ == "__main__":
    print("=" * 60)
    print("Input/Output")
    print("=" * 60)
    
    print("\n1. Basic print():")
    demonstrate_print_basic()
    
    print("\n2. F-strings (formatted string literals):")
    demonstrate_f_strings()
    
    print("\n3. Print variations:")
    demonstrate_print_variations()
    
    print("\n4. Input function:")
    print("   (Uncomment demonstrate_input_function() to try interactive input)")
    # demonstrate_input_function()  # Uncomment to test
    
    print("\nNote: input() returns strings - convert with int() or float() if needed.")
    print("F-strings are cleaner than concatenation.")

