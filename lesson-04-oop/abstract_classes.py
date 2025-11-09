"""Abstract classes in Python.

Java: abstract class Shape
Python: from abc import ABC, abstractmethod

Abstract classes can't be instantiated - subclasses must implement
all abstract methods.
"""

from abc import ABC, abstractmethod


class Shape(ABC):
    """Abstract base class for shapes."""
    
    @abstractmethod
    def area(self) -> float:
        """Calculate area - subclasses must implement this."""
        pass
    
    @abstractmethod
    def perimeter(self) -> float:
        """Calculate perimeter - subclasses must implement this."""
        pass


class Circle(Shape):
    """Circle implements Shape."""
    
    def __init__(self, radius: float) -> None:
        """Create a circle with given radius."""
        self.radius = radius
    
    def area(self) -> float:
        """Calculate area of circle."""
        return 3.14159 * self.radius ** 2
    
    def perimeter(self) -> float:
        """Calculate circumference."""
        return 2 * 3.14159 * self.radius


class Rectangle(Shape):
    """Rectangle implements Shape."""
    
    def __init__(self, width: float, height: float) -> None:
        """Create a rectangle with width and height."""
        self.width = width
        self.height = height
    
    def area(self) -> float:
        """Calculate area of rectangle."""
        return self.width * self.height
    
    def perimeter(self) -> float:
        """Calculate perimeter of rectangle."""
        return 2 * (self.width + self.height)


if __name__ == "__main__":
    print("=" * 60)
    print("Abstract Classes")
    print("=" * 60)
    
    # s = Shape()  # Would raise TypeError
    
    print("\n1. Circle:")
    c = Circle(5)
    print(f"   Area: {c.area():.2f}")
    print(f"   Perimeter: {c.perimeter():.2f}")
    
    print("\n2. Rectangle:")
    r = Rectangle(4, 6)
    print(f"   Area: {r.area()}")
    print(f"   Perimeter: {r.perimeter()}")

