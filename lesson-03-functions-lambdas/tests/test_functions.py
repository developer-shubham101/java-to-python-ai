"""Tests for functions.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from functions import add, divide, add_all


def test_add() -> None:
    """Test add function."""
    assert add(5, 3) == 8
    assert add(0, 0) == 0


def test_divide() -> None:
    """Test divide function."""
    q, r = divide(10, 3)
    assert q == 3
    assert r == 1


def test_add_all() -> None:
    """Test variable-length arguments."""
    assert add_all(1, 2, 3) == 6
    assert add_all(1, 2, 3, 4, 5) == 15

