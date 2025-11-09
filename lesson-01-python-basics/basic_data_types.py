"""Python's basic data types compared to Java.

Java int -> Python int
Java double/float -> Python float
Java boolean -> Python bool
Java char -> Python str (single char is still a string)
Java String -> Python str
Java null -> Python None
"""


def demonstrate_basic_types() -> None:
    """Examples of basic Python types."""
    # Integer
    x = 10
    print(f"int: x = {x}, type: {type(x)}")
    
    # Float
    pi = 3.14
    print(f"float: pi = {pi}, type: {type(pi)}")
    
    # Boolean (note: True/False are capitalized)
    is_valid = True
    is_invalid = False
    print(f"bool: is_valid = {is_valid}, type: {type(is_valid)}")
    print(f"bool: is_invalid = {is_invalid}, type: {type(is_invalid)}")
    
    # String (single character is still a string in Python)
    letter = 'a'
    print(f"str (char): letter = {letter}, type: {type(letter)}")
    
    # String (multi-character)
    name = "Alice"
    print(f"str: name = {name}, type: {type(name)}")
    
    # None (equivalent to Java's null)
    result = None
    print(f"None: result = {result}, type: {type(result)}")


def demonstrate_type_comparison() -> None:
    """Map Java types to Python equivalents."""
    print("\nJava to Python Type Mapping:")
    print("-" * 40)
    print("Java int          -> Python int")
    print("Java double/float -> Python float")
    print("Java boolean      -> Python bool")
    print("Java char         -> Python str (single char)")
    print("Java String       -> Python str")
    print("Java null         -> Python None")


if __name__ == "__main__":
    print("=" * 60)
    print("Basic Data Types")
    print("=" * 60)
    
    demonstrate_basic_types()
    demonstrate_type_comparison()
    
    print("\nNote: No separate char type - single chars are just strings.")
    print("None is like null, but it's actually an object.")

