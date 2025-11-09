# Lesson 7: Pandas for Data Handling & Analysis

This lesson introduces **Pandas**, the most powerful library in Python for data manipulation and analysis. If you're coming from a Java background, think of Pandas as a combination of a supercharged `HashMap`, SQL, and Java Streams all rolled into one. It provides two primary data structures: the `Series` (1D) and the `DataFrame` (2D), which make working with structured data intuitive and efficient.

## 🎯 Core Concepts Covered

1.  **DataFrame & Series**: Understanding the fundamental data structures.
2.  **Data Creation**: Building DataFrames from dictionaries, lists, and NumPy arrays.
3.  **Data Exploration**: Using `.head()`, `.info()`, `.describe()`, and `.shape` to inspect data.
4.  **Selection & Filtering**: Accessing data using column selection, boolean indexing, `.loc`, and `.iloc`.
5.  **Data Operations**:
    *   **Grouping & Aggregating**: `groupby()` to perform SQL-like operations.
    *   **Sorting**: `sort_values()` to order data.
    *   **Modifying Columns**: Adding, removing, and renaming columns.
    *   **Applying Functions**: Using `.apply()` for custom transformations.
    *   **Merging**: `pd.merge()` to combine datasets, similar to SQL JOINs.
6.  **Handling Missing Data**: Finding and dealing with `NaN` values using `.isnull()`, `.fillna()`, and `.dropna()`.

## 📂 Files in this Lesson

*   `dataframes.py`: Covers the creation, exploration, and filtering of Pandas DataFrames. It's the perfect starting point to understand what DataFrames are and how to access data within them.
*   `data_operations.py`: Dives deeper into manipulating data, including grouping, sorting, merging, handling missing values, and applying custom functions.

## 🚀 How to Run the Examples

You can run each script independently to see the demonstrations.

```bash
# To see DataFrame creation and basic exploration/filtering
python lesson-07-pandas/dataframes.py

# To see advanced data manipulation techniques
python lesson-07-pandas/data_operations.py
```

## ✅ Prerequisites

Ensure you have Pandas installed. If not, add it to your `requirements.txt` and install it:

```
pandas>=2.0.0
```

Then run:
```bash
pip install -r requirements.txt
```

## 🧪 Running Tests

To ensure the core logic is working as expected, you can run the provided tests:

```bash
pytest lesson-07-pandas/tests/ -v
```

