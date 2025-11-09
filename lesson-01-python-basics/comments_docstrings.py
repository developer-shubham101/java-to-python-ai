"""Comments and docstrings in Python.

Single-line comments use #. Multi-line strings (triple quotes) are used
for docstrings, which document functions and classes.
"""


def example_function(param1: int, param2: str) -> bool:
    """Example function with a docstring.
    
    Args:
        param1: An integer
        param2: A string
    
    Returns:
        True
    """
    return True


def demonstrate_docstring_access() -> None:
    """Show how to access docstrings."""
    print("Function docstring:")
    print(example_function.__doc__)
    print("\nModule docstring:")
    print(__doc__)


if __name__ == "__main__":
    print("=" * 60)
    print("Comments and Docstrings")
    print("=" * 60)
    
    print("\n1. Single-line comments use #")
    # This is a comment
    
    print("\n2. Multi-line strings can be used as comments or docstrings")
    print("   (see the triple-quoted strings in this file)")
    
    print("\n3. Function docstrings:")
    demonstrate_docstring_access()
    
    print("\nNote: Docstrings are better than comments - they're accessible at runtime.")

