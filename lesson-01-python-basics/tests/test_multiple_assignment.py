"""
Tests for multiple_assignment.py
"""
import sys
from pathlib import Path

# Add parent directory to path to import modules
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_multiple_assignment() -> None:
    """Test multiple variable assignment."""
    x, y, z = 10, 20, 30
    
    assert x == 10
    assert y == 20
    assert z == 30


def test_swapping() -> None:
    """Test variable swapping."""
    x, y = 5, 10
    
    # Swap
    x, y = y, x
    
    assert x == 10
    assert y == 5


def test_unpacking() -> None:
    """Test tuple/list unpacking."""
    point = (3, 4)
    x, y = point
    
    assert x == 3
    assert y == 4
    
    colors = ["red", "green", "blue"]
    r, g, b = colors
    
    assert r == "red"
    assert g == "green"
    assert b == "blue"


def test_function_return_unpacking() -> None:
    """Test unpacking function return values."""
    def get_name_and_age() -> tuple[str, int]:
        return "Alice", 30
    
    name, age = get_name_and_age()
    
    assert name == "Alice"
    assert age == 30

