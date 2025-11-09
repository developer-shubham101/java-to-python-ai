"""Python uses indentation instead of braces for code blocks.

In Java you use {} to define blocks. In Python, indentation does the job.
Use 4 spaces (not tabs) for consistency.
"""


def demonstrate_if_statement() -> None:
    """If statements use indentation, not braces."""
    x = 10
    
    # The colon (:) starts a block, indentation defines scope
    if x > 5:
        print("Big")  # This is indented, so it's inside the if block
    
    if x < 5:
        print("Small")  # This won't execute
    print("This is outside the if block")  # This always executes


def demonstrate_nested_blocks() -> None:
    """Nested blocks with indentation."""
    x = 10
    y = 5
    
    if x > 5:
        print("x is greater than 5")
        if y > 3:
            print("y is also greater than 3")
            print("Both conditions are true")
        print("Still in the outer if block")
    print("Outside all blocks")


def demonstrate_loop_structure() -> None:
    """Loops also use indentation."""
    # For loop with indentation
    for i in range(3):
        print(f"Loop iteration {i}")
        if i == 1:
            print("  This is iteration 1 (nested)")
    print("Loop finished")


if __name__ == "__main__":
    print("=" * 60)
    print("Indentation-Based Structure")
    print("=" * 60)
    
    print("\n1. If Statement:")
    demonstrate_if_statement()
    
    print("\n2. Nested Blocks:")
    demonstrate_nested_blocks()
    
    print("\n3. Loop Structure:")
    demonstrate_loop_structure()
    
    print("\nNote: Use 4 spaces, not tabs. Mixing them causes errors.")

