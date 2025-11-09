"""Coding exercise: OOP with abstract classes and inheritance."""

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class for vehicles."""
    
    def __init__(self, brand: str) -> None:
        """Create a vehicle with a brand."""
        self.brand = brand
    
    @abstractmethod
    def drive(self) -> None:
        """Drive - subclasses must implement this."""
        pass


class Car(Vehicle):
    """Car implements Vehicle."""
    
    def __init__(self, brand: str, speed: float) -> None:
        """Create a car with brand and speed."""
        super().__init__(brand)
        self.speed = speed
    
    def drive(self) -> None:
        """Drive the car."""
        print(f"{self.brand} car driving at {self.speed} km/h")
    
    def __str__(self) -> str:
        """String representation."""
        return f"Car(brand={self.brand}, speed={self.speed})"


if __name__ == "__main__":
    print("=" * 60)
    print("Coding Exercise: OOP")
    print("=" * 60)
    
    my_car = Car("Tesla", 120)
    my_car.drive()
    print(my_car)

