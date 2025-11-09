"""Dunder methods - special methods for operator overloading.

Methods like __add__, __str__, __eq__ let you customize
how objects behave with operators and built-in functions.
"""


class Point:
    """Point class with dunder methods."""
    
    def __init__(self, x: float, y: float) -> None:
        """Create a point with x and y coordinates."""
        self.x = x
        self.y = y
    
    def __add__(self, other: 'Point') -> 'Point':
        """Add two points together."""
        return Point(self.x + other.x, self.y + other.y)
    
    def __str__(self) -> str:
        """String representation for printing."""
        return f"({self.x}, {self.y})"
    
    def __repr__(self) -> str:
        """Developer representation."""
        return f"Point({self.x}, {self.y})"
    
    def __eq__(self, other: object) -> bool:
        """Check if two points are equal."""
        if not isinstance(other, Point):
            return False
        return self.x == other.x and self.y == other.y
    
    def __len__(self) -> int:
        """Return distance from origin as 'length'."""
        return int((self.x ** 2 + self.y ** 2) ** 0.5)


if __name__ == "__main__":
    print("=" * 60)
    print("Dunder Methods")
    print("=" * 60)
    
    p1 = Point(1, 2)
    p2 = Point(3, 4)
    
    print(f"\n1. String representation:")
    print(f"   str(p1): {str(p1)}")
    print(f"   repr(p1): {repr(p1)}")
    
    print(f"\n2. Operator overloading:")
    p3 = p1 + p2
    print(f"   p1 + p2 = {p3}")
    
    print(f"\n3. Equality:")
    print(f"   p1 == Point(1, 2): {p1 == Point(1, 2)}")
    print(f"   p1 == p2: {p1 == p2}")
    
    print(f"\n4. Length (custom):")
    print(f"   len(p1): {len(p1)}")

