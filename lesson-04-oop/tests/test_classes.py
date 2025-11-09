"""Tests for classes.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from classes import Person, Dog


def test_person() -> None:
    """Test Person class."""
    p = Person("Alice")
    assert p.name == "Alice"


def test_dog_count() -> None:
    """Test Dog class variable."""
    initial_count = Dog.count
    dog1 = Dog("Rex")
    dog2 = Dog("Max")
    assert Dog.count == initial_count + 2

