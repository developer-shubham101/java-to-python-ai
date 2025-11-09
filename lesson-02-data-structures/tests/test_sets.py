"""Tests for sets.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


def test_set_creation() -> None:
    """Test set creation."""
    cities = {"Paris", "Tokyo", "Paris"}
    assert len(cities) == 2  # Duplicates removed
    assert "Paris" in cities
    assert "Tokyo" in cities


def test_set_operations() -> None:
    """Test set operations."""
    a = {1, 2, 3}
    b = {3, 4, 5}
    
    assert a | b == {1, 2, 3, 4, 5}
    assert a & b == {3}
    assert a - b == {1, 2}
    assert a ^ b == {1, 2, 4, 5}


def test_set_methods() -> None:
    """Test set methods."""
    my_set = {1, 2, 3}
    my_set.add(4)
    assert 4 in my_set
    
    my_set.remove(2)
    assert 2 not in my_set

