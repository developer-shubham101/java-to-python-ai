"""
Tests for the pandas DataFrames script.
"""

import pandas as pd
from lesson_07_pandas.dataframes import (
    demonstrate_dataframe_creation,
    demonstrate_basic_exploration,
    demonstrate_selection_and_filtering,
)


def test_demonstrate_dataframe_creation(capsys):
    """Verify that DataFrame creation prints as expected."""
    demonstrate_dataframe_creation()
    captured = capsys.readouterr()
    assert "DataFrame from a dictionary of lists" in captured.out
    assert "Alice" in captured.out
    assert "DataFrame from a list of dictionaries" in captured.out
    assert "David" in captured.out
    assert "DataFrame from a NumPy array" in captured.out


def test_demonstrate_basic_exploration(capsys):
    """Verify that DataFrame exploration prints key information."""
    demonstrate_basic_exploration()
    captured = capsys.readouterr()
    assert "Shape (rows, columns): (5, 4)" in captured.out
    assert "Descriptive statistics (describe)" in captured.out
    assert "Age" in captured.out
    assert "Score" in captured.out


def test_demonstrate_selection_and_filtering(capsys):
    """Verify that DataFrame filtering and selection works correctly."""
    demonstrate_selection_and_filtering()
    captured = capsys.readouterr()
    assert "Filtering rows where Score >= 90" in captured.out
    assert "Charlie" in captured.out  # Score 95
    assert "Alice" in captured.out  # Score 90
    assert "Bob" not in captured.out  # Score 85
    assert "Filtering with multiple conditions" in captured.out
    assert "young_high_scorers" not in captured.out  # Should not be in output, just the data
