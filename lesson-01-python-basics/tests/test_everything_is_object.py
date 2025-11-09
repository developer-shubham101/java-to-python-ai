"""
Tests for everything_is_object.py
"""
import sys
from pathlib import Path

# Add parent directory to path to import modules
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_string_methods() -> None:
    """Test that strings are objects with methods."""
    name = "Alice"
    
    assert name.upper() == "ALICE"
    assert name.lower() == "alice"
    assert name.capitalize() == "Alice"
    assert len(name) == 5
    assert name.startswith("A")
    assert not name.startswith("B")


def test_int_methods() -> None:
    """Test that integers are objects."""
    x = 42
    
    assert isinstance(x, int)
    assert x.bit_length() > 0
    assert x.real == 42
    assert x.imag == 0


def test_bool_methods() -> None:
    """Test that booleans are objects."""
    is_valid = True
    
    assert isinstance(is_valid, bool)
    assert str(is_valid) == "True"
    assert int(is_valid) == 1
    assert int(False) == 0


def test_float_methods() -> None:
    """Test that floats are objects."""
    pi = 3.14159
    
    assert isinstance(pi, float)
    assert pi.real == 3.14159
    assert pi.imag == 0.0


def test_none_object() -> None:
    """Test that None is an object."""
    result = None
    
    assert result is None
    assert isinstance(result, type(None))
    assert str(result) == "None"

