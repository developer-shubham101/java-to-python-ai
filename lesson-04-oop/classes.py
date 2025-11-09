"""Python classes - simpler syntax than Java.

Java: public class Person { private String name; public Person(String name) { this.name = name; } }
Python: class Person: def __init__(self, name): self.name = name
"""


class Person:
    """Simple Person class."""
    
    def __init__(self, name: str) -> None:
        """Create a person with a name."""
        self.name = name  # instance variable
    
    def greet(self) -> None:
        """Say hello."""
        print(f"Hello, {self.name}")


class Dog:
    """Dog class with class and instance variables."""
    
    count = 0  # class variable
    
    def __init__(self, name: str) -> None:
        """Create a dog and increment the count."""
        self.name = name  # instance variable
        Dog.count += 1


if __name__ == "__main__":
    print("=" * 60)
    print("Python Classes")
    print("=" * 60)
    
    print("\n1. Basic Class:")
    p = Person("Alice")
    p.greet()
    
    print("\n2. Class vs Instance Variables:")
    dog1 = Dog("Rex")
    dog2 = Dog("Max")
    print(f"Total dogs: {Dog.count}")

