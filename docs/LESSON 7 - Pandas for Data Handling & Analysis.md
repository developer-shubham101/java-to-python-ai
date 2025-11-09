Perfect! 🚀
You’re now entering **Lesson 7: Pandas for Data Handling & Analysis** — one of the *most essential skills* for any AI/ML engineer.

If **NumPy** is the mathematical engine, then **Pandas** is the **data manipulation powerhouse** that lets you explore, clean, and prepare data efficiently — similar to how you’d use SQL + Java Streams combined.

---

## 🧩 LESSON 7: Pandas for Data Handling & Analysis

---

### 🎯 **Goal**

By the end of this lesson, you’ll:

* Understand **Pandas Series** and **DataFrames**
* Load, explore, and manipulate CSV/JSON data
* Perform filtering, grouping, merging, and cleaning
* Compare Pandas operations to Java’s Collections & Streams

---

## 🧱 1. What is Pandas?

**Pandas** = *Python Data Analysis Library*
It’s built on **NumPy**, and used for:

* Data wrangling (loading, cleaning, transforming)
* Exploratory Data Analysis (EDA)
* Dataset preparation for ML models

> Think of Pandas as Java’s `List<Map<String, Object>>` — but optimized, faster, and much more powerful.

---

## ⚙️ 2. Importing and Creating Data

```python
import pandas as pd
```

### From a dictionary:

```python
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "Score": [90, 85, 88]
}
df = pd.DataFrame(data)
print(df)
```

Output:

```
      Name  Age  Score
0    Alice   25     90
1      Bob   30     85
2  Charlie   35     88
```

> Java equivalent:
> A list of POJOs or maps, e.g. `List<Map<String, Object>>` with fields `name`, `age`, `score`.

---

## 🧩 3. Series vs DataFrame

* **Series** → 1D labeled array (like a single column)
* **DataFrame** → 2D labeled table (rows + columns)

Example:

```python
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s["b"])  # 20
```

---

## ⚙️ 4. Reading and Writing Data

**From CSV:**

```python
df = pd.read_csv("data.csv")
```

**To CSV:**

```python
df.to_csv("output.csv", index=False)
```

**From JSON:**

```python
df = pd.read_json("data.json")
```

**Preview data:**

```python
df.head()    # first 5 rows
df.tail(3)   # last 3 rows
```

---

## 🧩 5. Exploring Data

```python
df.info()         # column types, non-null counts
df.describe()     # summary statistics (mean, std, etc.)
df.shape          # (rows, cols)
df.columns        # column names
df.dtypes         # data types
```

---

## ⚙️ 6. Selecting and Filtering

**Select a column:**

```python
df["Age"]
```

**Select multiple columns:**

```python
df[["Name", "Score"]]
```

**Filter rows (like Java Stream filter):**

```python
df[df["Age"] > 28]
```

**Combine conditions:**

```python
df[(df["Age"] > 25) & (df["Score"] >= 88)]
```

**Access by index:**

```python
df.iloc[0]      # by row position
df.loc[1]       # by index label
```

---

## 🧱 7. Adding / Modifying Columns

```python
df["Passed"] = df["Score"] >= 85
print(df)
```

Output:

```
      Name  Age  Score  Passed
0    Alice   25     90    True
1      Bob   30     85    True
2  Charlie   35     88    True
```

You can also apply transformations:

```python
df["Score+5"] = df["Score"].apply(lambda x: x + 5)
```

---

## 🧩 8. Grouping & Aggregation (like SQL’s GROUP BY)

```python
grouped = df.groupby("Passed")["Score"].mean()
print(grouped)
```

Output:

```
Passed
True     87.666667
Name: Score, dtype: float64
```

➡️ Equivalent to:

```sql
SELECT Passed, AVG(Score)
FROM df
GROUP BY Passed;
```

---

## ⚙️ 9. Sorting, Renaming, and Merging

**Sort:**

```python
df.sort_values(by="Score", ascending=False)
```

**Rename:**

```python
df.rename(columns={"Score": "FinalScore"}, inplace=True)
```

**Merge (like SQL JOIN):**

```python
df1 = pd.DataFrame({"id": [1, 2], "name": ["Alice", "Bob"]})
df2 = pd.DataFrame({"id": [1, 2], "age": [25, 30]})

merged = pd.merge(df1, df2, on="id")
print(merged)
```

Output:

```
   id   name  age
0   1  Alice   25
1   2    Bob   30
```

---

## 🧠 10. Handling Missing Data (Crucial in ML!)

```python
df.isnull().sum()      # count nulls per column
df.dropna()            # remove rows with NaN
df.fillna(0)           # replace with 0
df["Age"].fillna(df["Age"].mean(), inplace=True)
```

> Data cleaning is one of the most time-consuming parts of ML — Pandas makes it trivial.

---

## ⚙️ 11. Combining Pandas with NumPy

Pandas integrates perfectly with NumPy arrays:

```python
import numpy as np
df["Normalized"] = (df["Score"] - np.mean(df["Score"])) / np.std(df["Score"])
```

---

## 🧩 12. Real-World ML Example: Data Preparation

Example: Reading a student dataset, cleaning, and summarizing.

```python
import pandas as pd
import numpy as np

data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, np.nan, 28],
    "Score": [90, 85, 88, None]
}

df = pd.DataFrame(data)

# Fill missing values
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Score"].fillna(df["Score"].median(), inplace=True)

# Add a derived column
df["Passed"] = df["Score"] >= 85

# Group and summarize
summary = df.groupby("Passed")["Score"].mean()
print(df)
print(summary)
```

Output:

```
      Name   Age  Score  Passed
0    Alice  25.0   90.0    True
1      Bob  30.0   85.0    True
2  Charlie  27.7   88.0    True
3    David  28.0   88.0    True
Passed
True    87.75
Name: Score, dtype: float64
```

---

## 🧠 13. Pandas vs Java (Conceptual Comparison)

| Task                | Java (Stream/Collections)  | Python (Pandas)        |
| ------------------- | -------------------------- | ---------------------- |
| Load CSV            | Use Apache POI / OpenCSV   | `pd.read_csv()`        |
| Filter data         | `.stream().filter()`       | `df[df['col'] > x]`    |
| Group by            | `Collectors.groupingBy()`  | `df.groupby()`         |
| Aggregate           | `.mapToDouble().average()` | `.mean(), .sum()`      |
| Join datasets       | Custom loop / SQL          | `pd.merge()`           |
| Handle missing data | Manual checks              | `.fillna(), .dropna()` |

---

## 🧠 Mini Quiz

1. What’s the difference between a Series and a DataFrame?
2. How do you read a CSV file into a Pandas DataFrame?
3. What’s the Pandas equivalent of SQL `GROUP BY`?
4. How do you replace missing values with a column’s mean?
5. How do you select only rows where `Score > 80`?

---

## 💻 Coding Exercise

Try this:

```python
import pandas as pd

# 1. Load CSV (or create manually)
data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [25, 30, 35, 40],
    "Score": [90, 85, 70, 60]
}
df = pd.DataFrame(data)

# 2. Filter students who passed (Score >= 75)
passed = df[df["Score"] >= 75]

# 3. Compute average score
print("Average score:", df["Score"].mean())

# 4. Sort by score descending
print(df.sort_values("Score", ascending=False))

# 5. Save to CSV
df.to_csv("students_output.csv", index=False)
```

---

## 🧩 Summary

| Concept      | Description                 |
| ------------ | --------------------------- |
| `Series`     | 1D labeled array            |
| `DataFrame`  | 2D table of Series          |
| `read_csv()` | Load data easily            |
| `groupby()`  | Aggregate results           |
| `fillna()`   | Handle missing data         |
| `merge()`    | Combine datasets            |
| Integration  | Works seamlessly with NumPy |
 