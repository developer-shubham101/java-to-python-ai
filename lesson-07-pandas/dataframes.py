"""
Pandas DataFrames: The core data structure for data analysis in Python.
Think of them as supercharged spreadsheets or SQL tables.
"""

import pandas as pd
import numpy as np


def demonstrate_dataframe_creation() -> None:
    """Shows different ways to create a pandas DataFrame."""
    # From a dictionary of lists (most common)
    data = {
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35],
        "Score": [90, 85, 95]
    }
    df = pd.DataFrame(data)
    print("1. DataFrame from a dictionary of lists:")
    print(df)

    # From a list of dictionaries
    data_list = [
        {"Name": "David", "Age": 28, "Score": 88},
        {"Name": "Eve", "Age": 22, "Score": 92}
    ]
    df_from_list = pd.DataFrame(data_list)
    print("\n2. DataFrame from a list of dictionaries:")
    print(df_from_list)

    # From a NumPy array
    numpy_array = np.array([[1, 2, 3], [4, 5, 6]])
    df_from_numpy = pd.DataFrame(numpy_array, columns=["A", "B", "C"])
    print("\n3. DataFrame from a NumPy array:")
    print(df_from_numpy)


def demonstrate_basic_exploration() -> None:
    """Demonstrates essential methods for exploring a DataFrame."""
    df = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
        "Age": [25, 30, 35, 28, 22],
        "Score": [90, 85, 95, 88, 92],
        "Department": ["HR", "IT", "Sales", "IT", "HR"]
    })
    print("Original DataFrame for exploration:")
    print(df)

    print(f"\n1. Shape (rows, columns): {df.shape}")
    print(f"\n2. Column names: {df.columns.tolist()}")
    print(f"\n3. Data types of columns (dtypes):\n{df.dtypes}")
    print("\n4. First 3 rows (head):")
    print(df.head(3))
    print("\n5. Last 2 rows (tail):")
    print(df.tail(2))
    print("\n6. Concise summary (info):")
    df.info()
    print("\n7. Descriptive statistics (describe):")
    print(df.describe())


def demonstrate_selection_and_filtering() -> None:
    """Shows how to select and filter data in a DataFrame."""
    df = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie", "David"],
        "Age": [25, 30, 35, 28],
        "Score": [90, 85, 95, 88]
    })
    print("Original DataFrame for filtering:")
    print(df)

    # 1. Select a single column (returns a Series)
    ages = df["Age"]
    print("\n1. Selecting a single column ('Age'):")
    print(type(ages))
    print(ages)

    # 2. Select multiple columns
    name_and_score = df[["Name", "Score"]]
    print("\n2. Selecting multiple columns ('Name', 'Score'):")
    print(name_and_score)

    # 3. Filter rows based on a condition
    high_scorers = df[df["Score"] >= 90]
    print("\n3. Filtering rows where Score >= 90:")
    print(high_scorers)

    # 4. Combine multiple conditions
    young_high_scorers = df[(df["Age"] < 30) & (df["Score"] >= 90)]
    print("\n4. Filtering with multiple conditions (Age < 30 AND Score >= 90):")
    print(young_high_scorers)

    # 5. Using .loc for label-based indexing
    print("\n5. Selecting row with index label 1 using .loc:")
    print(df.loc[1])

    # 6. Using .iloc for position-based indexing
    print("\n6. Selecting row at position 2 using .iloc:")
    print(df.iloc[2])


def main() -> None:
    """Main function to demonstrate pandas DataFrame operations."""
    print("=" * 60)
    print("Demonstrating Pandas DataFrame Creation")
    print("=" * 60)
    demonstrate_dataframe_creation()

    print("\n" + "=" * 60)
    print("Demonstrating Basic DataFrame Exploration")
    print("=" * 60)
    demonstrate_basic_exploration()

    print("\n" + "=" * 60)
    print("Demonstrating DataFrame Selection and Filtering")
    print("=" * 60)
    demonstrate_selection_and_filtering()


if __name__ == "__main__":
    main()
