"""
Tests for basic_data_types.py
"""
import sys
from pathlib import Path

# Add parent directory to path to import modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from basic_data_types import demonstrate_basic_types


def test_basic_types_exist() -> None:
    """Test that basic types can be created."""
    x = 10
    assert isinstance(x, int)
    
    name = "Alice"
    assert isinstance(name, str)
    
    pi = 3.14
    assert isinstance(pi, float)
    
    is_valid = True
    assert isinstance(is_valid, bool)
    
    result = None
    assert result is None


def test_type_comparison() -> None:
    """Test that types match expected Python types."""
    assert type(10) == int
    assert type("hello") == str
    assert type(3.14) == float
    assert type(True) == bool
    assert type(None) == type(None)

