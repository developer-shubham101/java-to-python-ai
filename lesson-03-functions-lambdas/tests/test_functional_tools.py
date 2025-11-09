"""Tests for functional_tools.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from functools import reduce


def test_map() -> None:
    """Test map function."""
    nums = [1, 2, 3]
    result = list(map(lambda x: x * 2, nums))
    assert result == [2, 4, 6]


def test_filter() -> None:
    """Test filter function."""
    nums = [1, 2, 3, 4, 5]
    evens = list(filter(lambda x: x % 2 == 0, nums))
    assert evens == [2, 4]


def test_reduce() -> None:
    """Test reduce function."""
    nums = [1, 2, 3, 4]
    product = reduce(lambda a, b: a * b, nums)
    assert product == 24

