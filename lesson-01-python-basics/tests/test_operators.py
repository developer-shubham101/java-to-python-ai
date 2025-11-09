"""
Tests for operators.py
"""
import sys
from pathlib import Path

# Add parent directory to path to import modules
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_arithmetic_operators() -> None:
    """Test arithmetic operators."""
    a, b = 5, 2
    
    assert a + b == 7
    assert a - b == 3
    assert a * b == 10
    assert a / b == 2.5
    assert a // b == 2  # Integer division
    assert a % b == 1
    assert a ** b == 25  # Exponentiation


def test_comparison_operators() -> None:
    """Test comparison operators."""
    a, b = 5, 2
    
    assert a != b
    assert a > b
    assert b < a
    assert a >= b
    assert b <= a
    assert a == 5
    assert b == 2


def test_logical_operators() -> None:
    """Test logical operators."""
    x, y = True, False
    
    assert (x and y) == False
    assert (x or y) == True
    assert (not x) == False
    assert (not y) == True

