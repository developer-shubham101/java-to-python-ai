"""
Tests for type_checking.py
"""
import sys
from pathlib import Path

# Add parent directory to path to import modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from type_checking import safe_type_check


def test_safe_type_check_int() -> None:
    """Test type checking for integers."""
    result = safe_type_check(42)
    assert "Integer" in result
    assert "42" in result


def test_safe_type_check_str() -> None:
    """Test type checking for strings."""
    result = safe_type_check("Hello")
    assert "String" in result
    assert "Hello" in result


def test_safe_type_check_float() -> None:
    """Test type checking for floats."""
    result = safe_type_check(3.14)
    assert "Float" in result
    assert "3.14" in result


def test_safe_type_check_other() -> None:
    """Test type checking for other types."""
    result = safe_type_check([1, 2, 3])
    assert "Other type" in result


def test_isinstance() -> None:
    """Test isinstance function."""
    x = 10
    assert isinstance(x, int)
    assert not isinstance(x, str)
    
    name = "Alice"
    assert isinstance(name, str)
    assert not isinstance(name, int)

