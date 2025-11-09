"""Python tuples - immutable sequences.

Unlike lists, tuples can't be changed after creation.
In Java you might use Pair<A, B> or a small class for this.
"""


def demonstrate_tuple_creation() -> None:
    """Create tuples in different ways."""
    # Tuple with parentheses
    point = (3, 4)
    print(f"Point: {point}")
    
    # Tuple without parentheses (comma makes it a tuple)
    point2 = 5, 6
    print(f"Point2: {point2}")
    
    # Single element tuple (note the comma)
    single = (42,)
    print(f"Single element tuple: {single}")
    
    # Empty tuple
    empty = ()
    print(f"Empty tuple: {empty}")


def demonstrate_tuple_immutability() -> None:
    """Tuples can't be modified."""
    point = (3, 4)
    print(f"Original tuple: {point}")
    
    # This would cause an error:
    # point[0] = 5  # TypeError: 'tuple' object does not support item assignment
    print("Tuples are immutable - cannot modify elements")


def demonstrate_tuple_unpacking() -> None:
    """Unpack tuples - great for returning multiple values."""
    def get_user() -> tuple[str, int]:
        """Return name and age as a tuple."""
        return ("Alice", 25)
    
    # Unpack the tuple
    name, age = get_user()
    print(f"Name: {name}, Age: {age}")
    
    # Multiple values
    x, y, z = (1, 2, 3)
    print(f"x={x}, y={y}, z={z}")


def demonstrate_tuple_usage() -> None:
    """Common uses for tuples."""
    # Coordinates
    coordinates = [(0, 0), (1, 1), (2, 2)]
    print(f"Coordinates: {coordinates}")
    
    # RGB colors
    red = (255, 0, 0)
    green = (0, 255, 0)
    blue = (0, 0, 255)
    print(f"Red: {red}, Green: {green}, Blue: {blue}")
    
    # Accessing elements
    print(f"Red component: {red[0]}")
    print(f"Green component: {green[1]}")


def demonstrate_tuple_vs_list() -> None:
    """When to use tuples vs lists."""
    # Use tuple for fixed data
    rgb_color = (255, 128, 0)  # Fixed RGB values
    
    # Use list for mutable data
    shopping_list = ["apples", "bananas", "milk"]
    
    print(f"RGB color (immutable): {rgb_color}")
    print(f"Shopping list (mutable): {shopping_list}")


if __name__ == "__main__":
    print("=" * 60)
    print("Python Tuples")
    print("=" * 60)
    
    print("\n1. Tuple Creation:")
    demonstrate_tuple_creation()
    
    print("\n2. Immutability:")
    demonstrate_tuple_immutability()
    
    print("\n3. Tuple Unpacking:")
    demonstrate_tuple_unpacking()
    
    print("\n4. Common Use Cases:")
    demonstrate_tuple_usage()
    
    print("\n5. Tuple vs List:")
    demonstrate_tuple_vs_list()
    
    print("\nNote: Use tuples for fixed data (coordinates, RGB), lists for mutable data.")

