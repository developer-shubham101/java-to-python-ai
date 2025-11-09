"""Tests for dunder_methods.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from dunder_methods import Point


def test_point_addition() -> None:
    """Test Point addition."""
    p1 = Point(1, 2)
    p2 = Point(3, 4)
    p3 = p1 + p2
    assert p3.x == 4
    assert p3.y == 6


def test_point_equality() -> None:
    """Test Point equality."""
    p1 = Point(1, 2)
    p2 = Point(1, 2)
    p3 = Point(3, 4)
    assert p1 == p2
    assert p1 != p3

