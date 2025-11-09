"""Pandas data operations: grouping, aggregation, missing data."""

import pandas as pd
import numpy as np


def demonstrate_grouping() -> None:
    """Group data and calculate aggregations."""
    df = pd.DataFrame({
        "Department": ["Sales", "Sales", "IT", "IT", "HR"],
        "Employee": ["Alice", "Bob", "Charlie", "David", "Eve"],
        "Salary": [50000, 60000, 70000, 75000, 55000]
    })

    print("Original DataFrame:")
    print(df)

    # Group by department
    grouped = df.groupby("Department")["Salary"].mean()
    print("\nAverage salary by department:")
    print(grouped)


def demonstrate_missing_data() -> None:
    """Handle missing data: fillna() and dropna()."""
    df = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie", None],
        "Age": [25, None, 35, 28],
        "Score": [90, 85, None, 88]
    })

    print("DataFrame with missing data:")
    print(df)
    print(f"\nMissing values:\n{df.isnull().sum()}")

    # Fill missing values
    df_filled = df.copy()
    df_filled["Age"].fillna(df_filled["Age"].mean(), inplace=True)
    print("\nAfter filling 'Age' with mean:")
    print(df_filled)

    # Drop rows with missing data
    df_dropped = df.dropna()
    print("\nAfter dropping rows with any missing data:")
    print(df_dropped)


def demonstrate_sorting() -> None:
    """Sort DataFrame by one or more columns."""
    df = pd.DataFrame({
        "Name": ["Charlie", "Alice", "Bob"],
        "Age": [35, 25, 30],
        "Score": [95, 90, 85]
    })
    print("Original DataFrame:")
    print(df)

    sorted_df = df.sort_values(by="Age")
    print("\nSorted by Age (ascending):")
    print(sorted_df)


def demonstrate_renaming() -> None:
    """Rename columns in a DataFrame."""
    df = pd.DataFrame({
        "Name": ["Alice"],
        "Age": [25]
    })
    print("Original DataFrame:")
    print(df)

    renamed_df = df.rename(columns={"Name": "FullName", "Age": "Years"})
    print("\nRenamed columns:")
    print(renamed_df)


def demonstrate_merging() -> None:
    """Merge two DataFrames together."""
    df1 = pd.DataFrame({
        "id": [1, 2],
        "name": ["Alice", "Bob"]
    })
    df2 = pd.DataFrame({
        "id": [1, 2],
        "age": [25, 30]
    })
    print("DataFrame 1:")
    print(df1)
    print("\nDataFrame 2:")
    print(df2)

    merged_df = pd.merge(df1, df2, on="id")
    print("\nMerged DataFrame:")
    print(merged_df)


def demonstrate_apply() -> None:
    """Apply a function to a column."""
    df = pd.DataFrame({
        "Score": [90, 85, 95]
    })
    print("Original DataFrame:")
    print(df)

    df["BonusScore"] = df["Score"].apply(lambda score: score + 5)
    print("\nDataFrame with applied function:")
    print(df)


def main() -> None:
    """Main function to demonstrate pandas data operations."""
    print("=" * 60)
    print("Pandas Data Operations")
    print("=" * 60)

    print("\n1. Grouping and Aggregation:")
    demonstrate_grouping()

    print("\n2. Missing Data Handling:")
    demonstrate_missing_data()

    print("\n3. Sorting:")
    demonstrate_sorting()

    print("\n4. Renaming Columns:")
    demonstrate_renaming()

    print("\n5. Merging DataFrames:")
    demonstrate_merging()

    print("\n6. Applying Functions:")
    demonstrate_apply()


if __name__ == "__main__":
    main()
