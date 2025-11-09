"""Tests for lists.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


def test_list_creation() -> None:
    """Test list creation."""
    numbers = [10, 20, 30]
    assert len(numbers) == 3
    assert numbers[0] == 10


def test_list_indexing() -> None:
    """Test list indexing and slicing."""
    numbers = [10, 20, 30, 40]
    assert numbers[0] == 10
    assert numbers[-1] == 40
    assert numbers[1:3] == [20, 30]


def test_list_mutability() -> None:
    """Test that lists are mutable."""
    numbers = [10, 20, 30]
    numbers[1] = 99
    assert numbers[1] == 99
    numbers.append(40)
    assert numbers == [10, 99, 30, 40]


def test_list_methods() -> None:
    """Test list methods."""
    numbers = [10, 20, 30]
    numbers.append(40)
    assert 40 in numbers
    
    numbers.insert(1, 15)
    assert numbers[1] == 15
    
    numbers.remove(30)
    assert 30 not in numbers
    
    last = numbers.pop()
    assert last == 40

