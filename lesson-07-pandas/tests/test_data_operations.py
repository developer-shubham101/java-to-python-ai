"""
Tests for the pandas data operations script.
"""

import pandas as pd
from lesson_07_pandas.data_operations import (
    demonstrate_grouping,
    demonstrate_missing_data,
    demonstrate_sorting,
    demonstrate_renaming,
    demonstrate_merging,
    demonstrate_apply,
)


def test_demonstrate_grouping(capsys):
    """Verify that grouping and aggregation works as expected."""
    demonstrate_grouping()
    captured = capsys.readouterr()
    assert "Average salary by department" in captured.out
    assert "Sales" in captured.out
    assert "IT" in captured.out
    assert "55000.0" in captured.out  # Avg salary for HR


def test_demonstrate_missing_data(capsys):
    """Verify that missing data handling functions execute correctly."""
    demonstrate_missing_data()
    captured = capsys.readouterr()
    assert "DataFrame with missing data" in captured.out
    assert "After filling 'Age' with mean" in captured.out
    assert "After dropping rows with any missing data" in captured.out
    assert "Alice" in captured.out
    assert "Bob" in captured.out


def test_demonstrate_sorting(capsys):
    """Verify that DataFrame sorting works correctly."""
    demonstrate_sorting()
    captured = capsys.readouterr()
    assert "Sorted by Age (ascending)" in captured.out
    assert "Alice" in captured.out
    assert "Bob" in captured.out
    assert "Charlie" in captured.out


def test_demonstrate_renaming(capsys):
    """Verify that column renaming works correctly."""
    demonstrate_renaming()
    captured = capsys.readouterr()
    assert "Renamed columns" in captured.out
    assert "FullName" in captured.out
    assert "Years" in captured.out


def test_demonstrate_merging(capsys):
    """Verify that DataFrame merging works correctly."""
    demonstrate_merging()
    captured = capsys.readouterr()
    assert "Merged DataFrame" in captured.out
    assert "Alice" in captured.out
    assert "age" in captured.out


def test_demonstrate_apply(capsys):
    """Verify that the apply function works correctly."""
    demonstrate_apply()
    captured = capsys.readouterr()
    assert "DataFrame with applied function" in captured.out
    assert "BonusScore" in captured.out
    assert "95" in captured.out  # 90 + 5
    assert "90" in captured.out  # 85 + 5
    assert "100" in captured.out  # 95 + 5
