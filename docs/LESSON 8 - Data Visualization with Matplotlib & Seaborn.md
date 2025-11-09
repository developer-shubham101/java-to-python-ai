# Lesson 8: Data Visualization with Matplotlib & Seaborn

Now that you know how to load and analyze data with Pandas, it's time to visualize it!

Visualization is essential for exploratory data analysis (EDA) in Machine Learning - it helps you see the relationships, patterns, and distributions that models will later learn.

## Goal

By the end of this lesson, you'll be able to:

* Create 1D and 2D visualizations (line, bar, scatter, histograms, boxplots)
* Use Seaborn for beautiful, statistical plots
* Combine visualizations with Pandas for EDA
* Understand how visual data insights guide ML preprocessing

## Matplotlib Overview

Matplotlib is Python's base plotting library - think of it like Java AWT/Swing, but much more flexible.

We'll usually import it like this:
```python
import matplotlib.pyplot as plt
```

## Example 1: Basic Line Plot

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y)
plt.title("Simple Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
```

`plt.show()` displays the plot (especially needed in scripts).

## Example 2: Scatter Plot

```python
plt.scatter(x, y)
plt.title("Scatter Plot Example")
plt.xlabel("x values")
plt.ylabel("y values")
plt.show()
```

In ML, scatter plots are often used to visualize **feature relationships**.

---

### 🧩 Example 3: Bar Chart

```python
languages = ["Python", "Java", "C++", "Go"]
popularity = [90, 80, 70, 60]

plt.bar(languages, popularity, color="orange")
plt.title("Programming Language Popularity")
plt.ylabel("Popularity (%)")
plt.show()
```

---

### 🧩 Example 4: Histogram

```python
import numpy as np

data = np.random.randn(1000)  # normal distribution
plt.hist(data, bins=30, color="steelblue", edgecolor="black")
plt.title("Histogram Example")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()
```

Histograms are critical for **understanding distributions** of features in ML datasets (e.g., age, income, etc.).

---

### 🧩 Example 5: Multiple Lines on the Same Chart

```python
x = np.linspace(0, 10, 100)
plt.plot(x, np.sin(x), label="sin(x)")
plt.plot(x, np.cos(x), label="cos(x)")
plt.legend()
plt.title("Sine and Cosine Waves")
plt.show()
```

---

## 🧠 2. Pandas + Matplotlib Integration

Since Pandas is built on top of NumPy, it integrates perfectly with Matplotlib.

```python
import pandas as pd

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr"],
    "Sales": [300, 400, 350, 500]
}

df = pd.DataFrame(data)
df.plot(kind="bar", x="Month", y="Sales", legend=False, color="green")
plt.title("Monthly Sales")
plt.ylabel("Revenue")
plt.show()
```

> In Java, this would require using a charting library like JFreeChart or XChart — much more boilerplate.

---

## 🧩 3. Introduction to Seaborn

**Seaborn** is a higher-level visualization library built on top of Matplotlib — with a *cleaner, more beautiful, and statistical* design.

```python
import seaborn as sns
```

Seaborn automatically handles aesthetics like color palettes, grid styles, etc.

---

### Example 1: Distribution Plot

```python
sns.histplot(data, bins=30, kde=True)
plt.title("Data Distribution with KDE")
plt.show()
```

> `kde=True` adds a smooth curve — helpful for understanding data shape (normal, skewed, etc.).

---

### Example 2: Box Plot (Outlier Detection)

```python
tips = sns.load_dataset("tips")
sns.boxplot(x="day", y="total_bill", data=tips)
plt.title("Box Plot of Total Bills by Day")
plt.show()
```

➡️ Useful for spotting **outliers** (e.g., extreme values in ML features).

---

### Example 3: Scatter + Regression Line (Linear Relationship)

```python
sns.lmplot(x="total_bill", y="tip", data=tips)
plt.title("Total Bill vs Tip with Regression Line")
plt.show()
```

> Great for visualizing correlations between two continuous variables.

---

### Example 4: Heatmap (Correlations)

```python
corr = tips.corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
```

➡️ In ML, correlation heatmaps help you identify **feature redundancy** or multicollinearity.

---

### Example 5: Pairplot (EDA in One Line)

```python
sns.pairplot(tips, vars=["total_bill", "tip", "size"], hue="sex")
plt.show()
```

This creates scatter plots between all variable pairs — a quick, powerful EDA technique before model training.

---

## 🧱 4. Customizing Visuals

You can adjust **figure size, labels, colors, gridlines**, etc.

```python
plt.figure(figsize=(8, 5))
sns.barplot(x="day", y="tip", data=tips, palette="mako")
plt.title("Average Tip per Day")
plt.grid(True, linestyle="--", alpha=0.6)
plt.show()
```

---

## 🧠 5. Common Visualization Patterns in AI/ML

| Visualization | Use Case                                      |
| ------------- | --------------------------------------------- |
| Histogram     | Feature distribution                          |
| Scatter Plot  | Relationship between variables                |
| Box Plot      | Outlier detection                             |
| Heatmap       | Feature correlation                           |
| Line Plot     | Learning curves (training vs validation loss) |
| Bar Chart     | Category comparison (class balance)           |

---

### Example: Visualizing Model Training

You’ll often plot training loss like this:

```python
epochs = [1, 2, 3, 4, 5]
train_loss = [0.8, 0.6, 0.4, 0.3, 0.25]
val_loss = [0.9, 0.7, 0.5, 0.35, 0.3]

plt.plot(epochs, train_loss, label="Training Loss")
plt.plot(epochs, val_loss, label="Validation Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Training vs Validation Loss")
plt.legend()
plt.show()
```

---

## 🧠 Mini Quiz

1. What library does Seaborn build upon?
2. Which plot would you use to find outliers?
3. What’s the difference between a histogram and a box plot?
4. How can you visualize correlations between features?
5. How do you add a regression line to a scatter plot?

---

## 💻 Coding Exercise

Try this mini EDA project:

```python
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Load example dataset
df = sns.load_dataset("iris")

# 1. Display basic info
print(df.head())

# 2. Histogram of sepal length
sns.histplot(df["sepal_length"], bins=20, kde=True)
plt.title("Distribution of Sepal Length")
plt.show()

# 3. Scatter plot
sns.scatterplot(x="sepal_length", y="petal_length", hue="species", data=df)
plt.title("Sepal vs Petal Length")
plt.show()

# 4. Correlation heatmap
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Feature Correlation")
plt.show()
```

---

## 🧩 Summary

| Concept      | Tool              | Description                   |
| ------------ | ----------------- | ----------------------------- |
| Line/Scatter | Matplotlib        | Basic visualizations          |
| Hist/Bar     | Matplotlib/Pandas | Distributions & comparisons   |
| Boxplot      | Seaborn           | Outlier detection             |
| Heatmap      | Seaborn           | Feature correlation           |
| Pairplot     | Seaborn           | EDA overview                  |
| Integration  | Pandas + Seaborn  | Fast plotting from DataFrames |
 