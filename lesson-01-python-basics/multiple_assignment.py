"""Multiple assignment and tuple unpacking.

In Java you need temp variables to swap. In Python: x, y = y, x
You can also unpack tuples and return multiple values easily.
"""


def demonstrate_multiple_assignment() -> None:
    """Assign multiple variables in one line."""
    # Assign multiple variables in one line
    x, y, z = 10, 20, 30
    print(f"x = {x}, y = {y}, z = {z}")
    
    # Can assign from a tuple/list
    coordinates = (5, 10)
    x, y = coordinates
    print(f"After unpacking: x = {x}, y = {y}")


def demonstrate_swapping() -> None:
    """Swap variables easily - no temp variable needed."""
    x, y = 5, 10
    print(f"Before swap: x = {x}, y = {y}")
    
    # Swap values easily
    x, y = y, x
    print(f"After swap: x = {x}, y = {y}")


def demonstrate_unpacking() -> None:
    """Unpack tuples and lists."""
    # Unpack a tuple
    point = (3, 4)
    x, y = point
    print(f"Point {point} unpacked: x = {x}, y = {y}")
    
    # Unpack a list
    colors = ["red", "green", "blue"]
    r, g, b = colors
    print(f"Colors unpacked: r = {r}, g = {g}, b = {b}")
    
    # Unpack with more values
    data = (1, 2, 3, 4, 5)
    a, b, c, d, e = data
    print(f"Data unpacked: a = {a}, b = {b}, c = {c}, d = {d}, e = {e}")


def demonstrate_function_return_unpacking() -> None:
    """Unpack multiple return values."""
    def get_name_and_age() -> tuple[str, int]:
        """Return name and age as a tuple."""
        return "Alice", 30
    
    # Unpack the return value
    name, age = get_name_and_age()
    print(f"Function returned: name = {name}, age = {age}")


if __name__ == "__main__":
    print("=" * 60)
    print("Multiple Assignment and Tuple Unpacking")
    print("=" * 60)
    
    print("\n1. Multiple Assignment:")
    demonstrate_multiple_assignment()
    
    print("\n2. Swapping Variables:")
    demonstrate_swapping()
    
    print("\n3. Unpacking:")
    demonstrate_unpacking()
    
    print("\n4. Unpacking Function Returns:")
    demonstrate_function_return_unpacking()
    
    print("\nNote: Much cleaner than Java - no temp variables needed!")

