"""Converting between data structures.

Sometimes you need to convert lists to tuples, sets to lists, etc.
"""


def demonstrate_list_tuple_conversion() -> None:
    """Convert between lists and tuples."""
    # List to tuple
    my_list = [1, 2, 3]
    my_tuple = tuple(my_list)
    print(f"List: {my_list}")
    print(f"Tuple: {my_tuple}")
    
    # Tuple to list
    my_tuple2 = (4, 5, 6)
    my_list2 = list(my_tuple2)
    print(f"Tuple: {my_tuple2}")
    print(f"List: {my_list2}")


def demonstrate_list_set_conversion() -> None:
    """Convert between lists and sets."""
    # List to set (removes duplicates)
    my_list = [1, 2, 2, 3, 3, 4]
    my_set = set(my_list)
    print(f"List: {my_list}")
    print(f"Set: {my_set}")
    
    # Set to list
    my_set2 = {5, 6, 7}
    my_list2 = list(my_set2)
    print(f"Set: {my_set2}")
    print(f"List: {my_list2}")


def demonstrate_dict_conversion() -> None:
    """Convert to/from dictionaries."""
    # Dict from list of pairs
    pairs = [("Alice", 90), ("Bob", 80), ("Charlie", 70)]
    my_dict = dict(pairs)
    print(f"Pairs: {pairs}")
    print(f"Dictionary: {my_dict}")
    
    # Dict to list of items
    items = list(my_dict.items())
    print(f"Items: {items}")
    
    # Dict keys to list
    keys = list(my_dict.keys())
    print(f"Keys: {keys}")
    
    # Dict values to list
    values = list(my_dict.values())
    print(f"Values: {values}")


def demonstrate_string_conversion() -> None:
    """Convert strings to lists and back."""
    # String to list of characters
    text = "hello"
    chars = list(text)
    print(f"String: {text}")
    print(f"Characters: {chars}")
    
    # List to string (join)
    words = ["hello", "world", "python"]
    joined = " ".join(words)
    print(f"Words: {words}")
    print(f"Joined: {joined}")


def demonstrate_useful_patterns() -> None:
    """Useful conversion patterns."""
    # Remove duplicates from list
    numbers = [1, 2, 2, 3, 3, 4]
    unique = list(set(numbers))
    print(f"Original: {numbers}")
    print(f"Unique: {unique}")
    
    # Convert list of tuples to dictionary
    data = [("a", 1), ("b", 2), ("c", 3)]
    result = dict(data)
    print(f"Tuples: {data}")
    print(f"Dictionary: {result}")


if __name__ == "__main__":
    print("=" * 60)
    print("Data Structure Conversions")
    print("=" * 60)
    
    print("\n1. List <-> Tuple:")
    demonstrate_list_tuple_conversion()
    
    print("\n2. List <-> Set:")
    demonstrate_list_set_conversion()
    
    print("\n3. Dictionary Conversions:")
    demonstrate_dict_conversion()
    
    print("\n4. String Conversions:")
    demonstrate_string_conversion()
    
    print("\n5. Useful Patterns:")
    demonstrate_useful_patterns()
    
    print("\nNote: Conversions are useful for data preprocessing and transformations.")

