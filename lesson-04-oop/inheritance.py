"""Inheritance in Python.

Java: class Dog extends Animal
Python: class Dog(Animal)

Use super() to call parent class methods.
"""


class Animal:
    """Base Animal class."""
    
    def speak(self) -> None:
        """Make a sound."""
        print("Some sound")


class Dog(Animal):
    """Dog inherits from Animal."""
    
    def speak(self) -> None:
        """Dogs say woof."""
        print("Woof")


class Cat(Animal):
    """Cat inherits from Animal."""
    
    def __init__(self, name: str) -> None:
        """Create a cat with a name."""
        super().__init__()
        self.name = name
    
    def speak(self) -> None:
        """Override speak method."""
        print("Meow")


if __name__ == "__main__":
    print("=" * 60)
    print("Inheritance in Python")
    print("=" * 60)
    
    print("\n1. Basic Inheritance:")
    d = Dog()
    d.speak()
    
    print("\n2. Using super():")
    c = Cat("Fluffy")
    c.speak()
    print(f"Cat name: {c.name}")

