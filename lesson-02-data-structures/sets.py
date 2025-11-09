"""Python sets - like Java's HashSet.

Java: Set<String> cities = new HashSet<>();
Python: cities = {"Paris", "Tokyo"}

Sets automatically remove duplicates and are unordered.
"""


def demonstrate_set_creation() -> None:
    """Create sets in different ways."""
    # Set with curly braces
    cities = {"Paris", "Tokyo", "Paris"}  # Duplicates auto-removed
    print(f"Cities: {cities}")
    
    # Empty set (note: {} is a dict, use set() for empty set)
    empty_set = set()
    print(f"Empty set: {empty_set}")
    
    # Set from list
    numbers = set([1, 2, 2, 3, 3, 4])
    print(f"Numbers from list: {numbers}")


def demonstrate_set_properties() -> None:
    """Key properties: unordered, unique elements, fast lookups."""
    my_set = {1, 2, 3}
    
    # Unordered (order may vary)
    print(f"Set: {my_set}")
    
    # Unique elements
    my_set.add(2)  # Adding duplicate
    print(f"After adding duplicate: {my_set}")
    
    # Fast membership checking
    print(f"2 in set: {2 in my_set}")
    print(f"5 in set: {5 in my_set}")


def demonstrate_set_operations() -> None:
    """Set operations: union, intersection, difference, symmetric difference."""
    a = {1, 2, 3}
    b = {3, 4, 5}
    
    print(f"Set a: {a}")
    print(f"Set b: {b}")
    
    # Union (all elements in either set)
    print(f"Union (a | b): {a | b}")
    print(f"Union (a.union(b)): {a.union(b)}")
    
    # Intersection (elements in both sets)
    print(f"Intersection (a & b): {a & b}")
    print(f"Intersection (a.intersection(b)): {a.intersection(b)}")
    
    # Difference (elements in a but not in b)
    print(f"Difference (a - b): {a - b}")
    print(f"Difference (a.difference(b)): {a.difference(b)}")
    
    # Symmetric difference (elements in either set, but not both)
    print(f"Symmetric difference (a ^ b): {a ^ b}")
    print(f"Symmetric difference (a.symmetric_difference(b)): {a.symmetric_difference(b)}")


def demonstrate_set_methods() -> None:
    """Common set methods."""
    my_set = {1, 2, 3}
    
    # Add element
    my_set.add(4)
    print(f"After add(4): {my_set}")
    
    # Remove element (raises KeyError if not found)
    my_set.remove(2)
    print(f"After remove(2): {my_set}")
    
    # Discard element (no error if not found)
    my_set.discard(10)  # No error even though 10 not in set
    print(f"After discard(10): {my_set}")
    
    # Pop (remove and return arbitrary element)
    popped = my_set.pop()
    print(f"After pop(): {my_set}, popped: {popped}")
    
    # Clear
    my_set.clear()
    print(f"After clear(): {my_set}")


if __name__ == "__main__":
    print("=" * 60)
    print("Python Sets")
    print("=" * 60)
    
    print("\n1. Set Creation:")
    demonstrate_set_creation()
    
    print("\n2. Set Properties:")
    demonstrate_set_properties()
    
    print("\n3. Set Operations:")
    demonstrate_set_operations()
    
    print("\n4. Set Methods:")
    demonstrate_set_methods()
    
    print("\nNote: Sets are unordered, contain unique elements, and support fast membership testing.")

