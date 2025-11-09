"""Python functions - simpler than Java.

Java: int add(int a, int b) { return a + b; }
Python: def add(a, b): return a + b

No type declarations needed, but you can add type hints.
"""


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def greet(name: str = "User") -> None:
    """Greet someone - name is optional."""
    print(f"Hello, {name}!")


def divide(a: int, b: int) -> tuple[int, int]:
    """Return both quotient and remainder."""
    quotient = a // b
    remainder = a % b
    return quotient, remainder


def power(base: float, exp: float) -> float:
    """Raise base to the power of exp."""
    return base ** exp


def add_all(*nums: float) -> float:
    """Add any number of arguments."""
    return sum(nums)


def show_info(**info: str) -> None:
    """Print info from keyword arguments."""
    for key, value in info.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    print("=" * 60)
    print("Python Functions")
    print("=" * 60)
    
    print("\n1. Basic Function:")
    result = add(5, 3)
    print(f"add(5, 3) = {result}")
    
    print("\n2. Default Parameters:")
    greet()
    greet("Bob")
    
    print("\n3. Multiple Return Values:")
    q, r = divide(10, 3)
    print(f"divide(10, 3) = quotient: {q}, remainder: {r}")
    
    print("\n4. Keyword Arguments:")
    result = power(exp=3, base=2)
    print(f"power(exp=3, base=2) = {result}")
    
    print("\n5. Variable-Length Arguments (*args):")
    total = add_all(1, 2, 3, 4)
    print(f"add_all(1, 2, 3, 4) = {total}")
    
    print("\n6. Keyword Arguments (**kwargs):")
    show_info(name="Alice", age="25", city="Paris")

