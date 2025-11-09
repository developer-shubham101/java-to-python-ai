"""Tests for list_comprehensions.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


def test_basic_comprehension() -> None:
    """Test basic list comprehension."""
    squares = [i * i for i in range(5)]
    assert squares == [0, 1, 4, 9, 16]


def test_comprehension_with_condition() -> None:
    """Test list comprehension with condition."""
    evens = [i for i in range(10) if i % 2 == 0]
    assert evens == [0, 2, 4, 6, 8]


def test_dict_comprehension() -> None:
    """Test dictionary comprehension."""
    squared = {x: x * x for x in range(5)}
    assert squared == {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

