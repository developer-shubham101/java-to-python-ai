"""Python modules - any .py file can be imported.

Modules let you organize code into separate files.
Import them with import, import as, or from import.
"""

import math
import math as m
from math import sqrt, pi


def demonstrate_imports() -> None:
    """Different ways to import modules."""
    print("=" * 60)
    print("Module Imports")
    print("=" * 60)
    
    # Standard import
    print(f"\n1. Standard import:")
    print(f"   math.sqrt(25) = {math.sqrt(25)}")
    
    # Alias import
    print(f"\n2. Alias import:")
    print(f"   m.sqrt(25) = {m.sqrt(25)}")
    
    # Selective import
    print(f"\n3. Selective import:")
    print(f"   sqrt(16) = {sqrt(16)}")
    print(f"   pi = {pi}")


if __name__ == "__main__":
    demonstrate_imports()

