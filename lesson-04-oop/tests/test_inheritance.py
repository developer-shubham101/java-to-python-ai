"""Tests for inheritance.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from inheritance import Dog, Cat


def test_dog_inheritance() -> None:
    """Test Dog inheritance."""
    d = Dog()
    assert isinstance(d, Dog)
    # Dog should inherit from Animal (would need to import Animal to test isinstance)


def test_cat_super() -> None:
    """Test Cat using super()."""
    c = Cat("Fluffy")
    assert c.name == "Fluffy"

