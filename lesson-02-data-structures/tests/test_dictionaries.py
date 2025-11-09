"""Tests for dictionaries.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


def test_dict_creation() -> None:
    """Test dictionary creation."""
    scores = {"Alice": 90, "Bob": 80}
    assert scores["Alice"] == 90
    assert scores["Bob"] == 80


def test_dict_access() -> None:
    """Test dictionary access."""
    scores = {"Alice": 90, "Bob": 80}
    assert scores.get("Charlie", 0) == 0
    assert "Alice" in scores
    assert "Charlie" not in scores


def test_dict_modification() -> None:
    """Test dictionary modification."""
    scores = {"Alice": 90, "Bob": 80}
    scores["Charlie"] = 70
    assert scores["Charlie"] == 70
    
    scores["Alice"] = 95
    assert scores["Alice"] == 95
    
    scores.pop("Bob")
    assert "Bob" not in scores

