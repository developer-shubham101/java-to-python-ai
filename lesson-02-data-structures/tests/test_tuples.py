"""Tests for tuples.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


def test_tuple_creation() -> None:
    """Test tuple creation."""
    point = (3, 4)
    assert point[0] == 3
    assert point[1] == 4


def test_tuple_immutability() -> None:
    """Test that tuples are immutable."""
    point = (3, 4)
    # This should raise TypeError
    try:
        point[0] = 5
        assert False, "Should have raised TypeError"
    except TypeError:
        pass


def test_tuple_unpacking() -> None:
    """Test tuple unpacking."""
    def get_user() -> tuple[str, int]:
        return ("Alice", 25)
    
    name, age = get_user()
    assert name == "Alice"
    assert age == 25

