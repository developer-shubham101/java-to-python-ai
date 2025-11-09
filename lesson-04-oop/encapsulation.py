"""Encapsulation in Python.

Python doesn't enforce access modifiers like Java.
Uses naming conventions: _protected, __private (name-mangled)
"""


class Account:
    """Account class with encapsulation."""
    
    def __init__(self, balance: float) -> None:
        """Create account with initial balance."""
        self._balance = balance  # protected (by convention)
        self.__secret_code = "xyz"  # private (name-mangled)
    
    def get_balance(self) -> float:
        """Get the current balance."""
        return self._balance
    
    def deposit(self, amount: float) -> None:
        """Deposit money."""
        self._balance += amount


if __name__ == "__main__":
    print("=" * 60)
    print("Encapsulation in Python")
    print("=" * 60)
    
    a = Account(500)
    print(f"Balance: {a.get_balance()}")
    print(f"Protected access: {a._balance}")  # Accessible but "please don't"
    # print(a.__secret_code)  # Would cause AttributeError
    print(f"Private access (name-mangled): {a._Account__secret_code}")  # Works but not recommended

