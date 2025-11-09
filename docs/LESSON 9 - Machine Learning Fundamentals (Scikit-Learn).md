# Lesson 9: Machine Learning Fundamentals (Scikit-Learn)

Now we're entering the real Machine Learning zone - where all the Python, NumPy, and Pandas groundwork pays off.

This is where you'll start building your first models, training them on data, evaluating performance, and understanding what "learning" truly means in AI.

## Goal

By the end of this lesson, you'll understand:

* Core ML concepts: supervised, unsupervised, and reinforcement learning
* The ML workflow (data → model → evaluate → improve)
* How to use Scikit-Learn to train & test models
* How to evaluate predictions and accuracy
* How this maps to real-world AI projects

## What is Machine Learning?

Machine Learning is the process of teaching a system to learn patterns from data - instead of hardcoding rules.

## Analogy

In Java, you might write:
```java
if (marks > 50) pass = true; else pass = false;
```

That's programming - explicit rules.

In ML, you feed the model examples (inputs and outputs) - it learns the rule on its own:
Marks → Pass/Fail (learned rule)

## ML Categories

| Type              | Description                     | Example                                |
| ----------------- | ------------------------------- | -------------------------------------- |
| **Supervised**    | Learn from labeled data (X → y) | Spam detection, house price prediction |
| **Unsupervised**  | Find patterns in unlabeled data | Clustering, anomaly detection          |
| **Reinforcement** | Learn by trial and error        | Game AI, robotics                      |

## Scikit-Learn Overview

Scikit-Learn (sklearn) is the most widely used ML library for:

* Classical ML algorithms (regression, classification, clustering)
* Data preprocessing
* Model evaluation and pipelines

```python
import sklearn
print(sklearn.__version__)
```

---

## 🧱 4. The ML Workflow (Very Important!)

Every ML project follows this loop:

```
Data → Preprocess → Split → Train → Predict → Evaluate → Tune
```

Let’s see it in action 👇

---

## ⚙️ 5. Example: Predicting Student Scores

We’ll predict exam scores based on study hours (a regression problem).

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Step 1: Create sample data
data = pd.DataFrame({
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Score": [35, 40, 50, 55, 60, 65, 70, 75, 80, 85]
})

# Step 2: Split into X (features) and y (target)
X = data[["Hours_Studied"]]
y = data["Score"]

# Step 3: Split into train/test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5: Predict
predictions = model.predict(X_test)

# Step 6: Evaluate
print("Predictions:", predictions)
print("MAE:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))
```

---

### 🧠 Explanation

* **Model:** Learns relationship between hours and scores
* **fit():** Training phase
* **predict():** Inference phase
* **mean_absolute_error / r2_score:** Evaluation metrics

> Java equivalent: You’d have to implement linear regression manually (matrix operations, gradient descent) — Scikit-Learn does all that under the hood.

---

## 🧩 6. Classification Example: Iris Dataset 🌸

Let’s classify flower species (a classic ML dataset).

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load dataset
iris = load_iris()
X, y = iris.data, iris.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Predict
preds = model.predict(X_test)

# Evaluate
print("Accuracy:", accuracy_score(y_test, preds))
print("Confusion Matrix:\n", confusion_matrix(y_test, preds))
```

✅ Output:

```
Accuracy: 0.97
Confusion Matrix:
[[16 0 0]
 [0 14 1]
 [0 0 14]]
```

---

### 🧠 Key Concepts

* **Features (X)** = input variables
* **Target (y)** = what you want to predict
* **Train/Test Split** ensures you test on unseen data
* **Accuracy, F1, Confusion Matrix** measure how well your model performs

---

## ⚙️ 7. Common ML Algorithms (Supervised)

| Task           | Algorithm               | Description                |
| -------------- | ----------------------- | -------------------------- |
| Regression     | Linear Regression       | Predict continuous values  |
| Classification | Logistic Regression     | Predict categories         |
| Decision Trees | Tree-based decisions    | Non-linear patterns        |
| Ensemble       | Random Forest, XGBoost  | Multiple models combined   |
| SVM            | Support Vector Machines | Maximize separation margin |

---

## 🧠 8. Unsupervised Learning Examples

### K-Means Clustering:

```python
from sklearn.cluster import KMeans
import numpy as np

X = np.array([[1,2], [2,3], [10,11], [11,12]])
kmeans = KMeans(n_clusters=2)
kmeans.fit(X)

print("Cluster centers:", kmeans.cluster_centers_)
print("Labels:", kmeans.labels_)
```

Output:

```
Cluster centers: [[1.5 2.5], [10.5 11.5]]
Labels: [0 0 1 1]
```

---

## ⚙️ 9. Model Evaluation Metrics

| Type           | Metric                          | Description            |
| -------------- | ------------------------------- | ---------------------- |
| Regression     | MAE, MSE, R²                    | Error & fit            |
| Classification | Accuracy, Precision, Recall, F1 | Predictive performance |
| Clustering     | Silhouette Score                | Cluster separation     |

Example:

```python
from sklearn.metrics import precision_score, recall_score, f1_score

print(precision_score(y_test, preds, average='macro'))
print(recall_score(y_test, preds, average='macro'))
print(f1_score(y_test, preds, average='macro'))
```

---

## 🧠 10. Visualizing Model Results

```python
import matplotlib.pyplot as plt

plt.scatter(X_test, y_test, color='blue', label='Actual')
plt.scatter(X_test, predictions, color='red', label='Predicted')
plt.title("Linear Regression Predictions")
plt.xlabel("Hours Studied")
plt.ylabel("Score")
plt.legend()
plt.show()
```

You’ll use such plots frequently to **evaluate regression fits** or **classification boundaries**.

---

## 🧩 11. The ML Lifecycle in Practice

1. **Collect Data** → (CSV, API, Database)
2. **Clean Data** → (Pandas)
3. **Explore Data** → (Seaborn/Matplotlib)
4. **Split & Train Model** → (Scikit-Learn)
5. **Evaluate & Tune** → (Metrics & Hyperparameters)
6. **Deploy** → (Flask, FastAPI, Docker — coming soon!)

---

## 🧠 12. Common Pitfalls

* **Overfitting:** Model memorizes training data, fails on new data
  → Use cross-validation, regularization, pruning, etc.
* **Data leakage:** Using test data during training
* **Imbalanced datasets:** Need resampling or weighted loss

---

## 🧠 Mini Quiz

1. What’s the difference between supervised and unsupervised learning?
2. Why do we split data into training and test sets?
3. Which metric measures regression performance?
4. How do you evaluate classification accuracy?
5. What happens if you train too long or too deep (overfitting)?

---

## 💻 Coding Exercise

Try building your own simple ML model:

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Create data
data = {
    "Age": [22, 25, 47, 52, 46, 56, 55, 60],
    "Income": [15000, 29000, 48000, 60000, 52000, 58000, 62000, 80000],
    "Buys_Insurance": [0, 0, 1, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)
X = df[["Age", "Income"]]
y = df["Buys_Insurance"]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# Train model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Predict
preds = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, preds))
```

---

## 🧩 Summary

| Concept          | Description                                       |
| ---------------- | ------------------------------------------------- |
| Supervised ML    | Learn from labeled data                           |
| Unsupervised ML  | Find patterns without labels                      |
| Scikit-Learn     | Python’s ML toolkit                               |
| Train/Test Split | Prevent overfitting                               |
| Evaluation       | Accuracy, MAE, R², F1                             |
| Models           | Linear Regression, Decision Trees, Random Forests |
 