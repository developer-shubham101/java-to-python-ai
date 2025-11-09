"""Python lists - like Java's ArrayList but more flexible.

Java: List<Integer> numbers = new ArrayList<>();
Python: numbers = [10, 20, 30]

Lists can hold mixed types and are dynamically resizable.
"""


def demonstrate_list_creation() -> None:
    """Different ways to create lists."""
    # Create a list
    numbers = [10, 20, 30]
    print(f"Initial list: {numbers}")
    
    # Lists can contain mixed types
    mixed = [10, "Alice", True, 3.14]
    print(f"Mixed types: {mixed}")
    
    # Empty list
    empty = []
    print(f"Empty list: {empty}")


def demonstrate_list_indexing() -> None:
    """Indexing and slicing examples."""
    numbers = [10, 20, 30, 40]
    
    # Positive indexing
    print(f"numbers[0] = {numbers[0]}")  # First element
    print(f"numbers[1] = {numbers[1]}")  # Second element
    
    # Negative indexing (from end)
    print(f"numbers[-1] = {numbers[-1]}")  # Last element
    print(f"numbers[-2] = {numbers[-2]}")  # Second to last
    
    # Slicing [start:end:step]
    print(f"numbers[1:3] = {numbers[1:3]}")  # [20, 30]
    print(f"numbers[:2] = {numbers[:2]}")  # First 2 elements
    print(f"numbers[2:] = {numbers[2:]}")  # From index 2 to end


def demonstrate_list_mutability() -> None:
    """Lists are mutable - you can change them."""
    numbers = [10, 20, 30, 40]
    print(f"Before: {numbers}")
    
    # Modify an element
    numbers[1] = 99
    print(f"After numbers[1] = 99: {numbers}")
    
    # Add elements
    numbers.append(50)
    print(f"After append(50): {numbers}")


def demonstrate_list_methods() -> None:
    """Common list methods."""
    numbers = [10, 20, 30]
    
    # Append
    numbers.append(40)
    print(f"After append(40): {numbers}")
    
    # Insert
    numbers.insert(1, 15)
    print(f"After insert(1, 15): {numbers}")
    
    # Remove (first occurrence)
    numbers.remove(30)
    print(f"After remove(30): {numbers}")
    
    # Pop (remove and return last element)
    last = numbers.pop()
    print(f"After pop(): {numbers}, popped: {last}")
    
    # Sort
    numbers.sort()
    print(f"After sort(): {numbers}")
    
    # Reverse
    numbers.reverse()
    print(f"After reverse(): {numbers}")
    
    # Count occurrences
    numbers = [1, 2, 2, 3, 2]
    print(f"Count of 2: {numbers.count(2)}")
    
    # Index of element
    print(f"Index of 3: {numbers.index(3)}")


if __name__ == "__main__":
    print("=" * 60)
    print("Python Lists")
    print("=" * 60)
    
    print("\n1. List Creation:")
    demonstrate_list_creation()
    
    print("\n2. Indexing and Slicing:")
    demonstrate_list_indexing()
    
    print("\n3. Mutability:")
    demonstrate_list_mutability()
    
    print("\n4. Common Methods:")
    demonstrate_list_methods()
    
    print("\nNote: Like ArrayList but can hold mixed types.")

