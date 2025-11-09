"""Python dictionaries - like Java's HashMap.

Java: Map<String, Integer> scores = new HashMap<>();
Python: scores = {"Alice": 90, "Bob": 80}

Dictionaries are key-value pairs, ordered since Python 3.7.
"""


def demonstrate_dict_creation() -> None:
    """Create dictionaries in different ways."""
    # Dictionary literal
    scores = {"Alice": 90, "Bob": 80}
    print(f"Scores: {scores}")
    
    # Empty dictionary
    empty = {}
    print(f"Empty dict: {empty}")
    
    # Using dict() constructor
    scores2 = dict(Alice=90, Bob=80)
    print(f"Scores2: {scores2}")
    
    # From list of tuples
    scores3 = dict([("Alice", 90), ("Bob", 80)])
    print(f"Scores3: {scores3}")


def demonstrate_dict_access() -> None:
    """Access dictionary values."""
    scores = {"Alice": 90, "Bob": 80}
    
    # Access by key
    print(f"scores['Alice'] = {scores['Alice']}")
    
    # Get with default (no KeyError)
    print(f"scores.get('Charlie', 0) = {scores.get('Charlie', 0)}")
    
    # Check if key exists
    print(f"'Alice' in scores: {'Alice' in scores}")
    print(f"'Charlie' in scores: {'Charlie' in scores}")


def demonstrate_dict_modification() -> None:
    """Add, update, and remove dictionary items."""
    scores = {"Alice": 90, "Bob": 80}
    
    # Add new key-value pair
    scores["Charlie"] = 70
    print(f"After adding Charlie: {scores}")
    
    # Update existing value
    scores["Alice"] = 95
    print(f"After updating Alice: {scores}")
    
    # Remove item
    scores.pop("Bob")
    print(f"After removing Bob: {scores}")


def demonstrate_dict_iteration() -> None:
    """Iterate over keys, values, and items."""
    scores = {"Alice": 95, "Bob": 80, "Charlie": 70}
    
    # Iterate over keys
    print("Keys:")
    for name in scores:
        print(f"  {name}")
    
    # Iterate over items (key-value pairs)
    print("\nItems:")
    for name, score in scores.items():
        print(f"  {name}: {score}")
    
    # Iterate over values
    print("\nValues:")
    for score in scores.values():
        print(f"  {score}")


def demonstrate_dict_methods() -> None:
    """Dictionary methods: keys(), values(), items(), update()."""
    scores = {"Alice": 95, "Bob": 80, "Charlie": 70}
    
    # Get keys
    print(f"Keys: {scores.keys()}")
    print(f"Keys as list: {list(scores.keys())}")
    
    # Get values
    print(f"Values: {scores.values()}")
    print(f"Values as list: {list(scores.values())}")
    
    # Get items
    print(f"Items: {scores.items()}")
    print(f"Items as list: {list(scores.items())}")
    
    # Update dictionary
    new_scores = {"David": 85, "Alice": 100}
    scores.update(new_scores)
    print(f"After update: {scores}")


if __name__ == "__main__":
    print("=" * 60)
    print("Python Dictionaries")
    print("=" * 60)
    
    print("\n1. Dictionary Creation:")
    demonstrate_dict_creation()
    
    print("\n2. Accessing Values:")
    demonstrate_dict_access()
    
    print("\n3. Modifying Dictionaries:")
    demonstrate_dict_modification()
    
    print("\n4. Iteration:")
    demonstrate_dict_iteration()
    
    print("\n5. Dictionary Methods:")
    demonstrate_dict_methods()
    
    print("\nNote: Dictionaries are ordered (since Python 3.7) and support fast key-value lookups.")

