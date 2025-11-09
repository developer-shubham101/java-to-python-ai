"""Static and class methods.

Java: static methods
Python: @staticmethod and @classmethod decorators

Static methods don't need self or cls.
Class methods receive the class as first argument.
"""


class MathOps:
    """Class with static and class methods."""
    
    @staticmethod
    def add(a: float, b: float) -> float:
        """Add two numbers - no self needed."""
        return a + b
    
    @classmethod
    def description(cls) -> str:
        """Return description - receives class as first argument."""
        return f"This is {cls.__name__} class."
    
    @classmethod
    def create_from_string(cls, value: str) -> 'MathOps':
        """Alternative constructor - example of class method usage."""
        # In this case, just return a new instance
        return cls()


if __name__ == "__main__":
    print("=" * 60)
    print("Static and Class Methods")
    print("=" * 60)
    
    print("\n1. Static Method:")
    result = MathOps.add(2, 3)
    print(f"   MathOps.add(2, 3) = {result}")
    
    print("\n2. Class Method:")
    desc = MathOps.description()
    print(f"   {desc}")

