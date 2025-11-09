# Lesson 10: Advanced ML — Feature Engineering, Pipelines & Optimization

This is where your skills start transforming from "I can train a model" to "I can build a professional ML pipeline ready for production."

## Goal

By the end of this lesson, you’ll know how to:

* Prepare data for ML (scaling, encoding, imputing missing values)
* Build **end-to-end ML pipelines** using Scikit-Learn
* Use **cross-validation** to assess model performance properly
* Apply **hyperparameter tuning** (Grid Search & Random Search)
* Combine everything into a clean, production-style ML workflow

---

## 1. What is Feature Engineering?

> “Data cleaning and feature engineering take 80% of an ML project’s time.”

**Feature engineering** is the process of **transforming raw data into meaningful features** that make your model smarter.

---

### Example (Raw → Engineered)

| Raw Data   | Engineered Feature              |
| ---------- | ------------------------------- |
| Birth Year | Age = CurrentYear - BirthYear   |
| City Name  | One-Hot Encoded Vector          |
| Text       | Word Count / TF-IDF             |
| Date       | Extract weekday, month, year    |
| Income     | Log(Incomes) to reduce skewness |

---

## 2. Common Preprocessing Steps

Let’s use Scikit-Learn tools to automate this.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
```

### Sample dataset:

```python
data = {
    "Age": [25, 30, None, 40, 35],
    "Gender": ["Male", "Female", "Female", None, "Male"],
    "Income": [50000, 60000, 52000, 58000, 62000],
    "Buys": [0, 1, 0, 1, 1]
}
df = pd.DataFrame(data)
X = df.drop("Buys", axis=1)
y = df["Buys"]
```

---

## 3. Step-by-Step Preprocessing

### a) Handle Missing Values

```python
num_imputer = SimpleImputer(strategy="mean")
cat_imputer = SimpleImputer(strategy="most_frequent")
```

### b) Scale Numeric Features

```python
scaler = StandardScaler()
```

### c) Encode Categorical Features

```python
encoder = OneHotEncoder(handle_unknown="ignore")
```

---

## 4. Combine Everything with `ColumnTransformer`

```python
preprocessor = ColumnTransformer(
    transformers=[
        ("num", Pipeline([("imputer", num_imputer), ("scaler", scaler)]), ["Age", "Income"]),
        ("cat", Pipeline([("imputer", cat_imputer), ("encoder", encoder)]), ["Gender"])
    ]
)
```

This tells sklearn:

> “For numeric columns → impute & scale
> For categorical columns → impute & one-hot encode.”

---

## 5. Building a Full ML Pipeline

A **Pipeline** chains preprocessing + model training in one clean process.

```python
model = Pipeline(steps=[
    ("preprocess", preprocessor),
    ("classifier", RandomForestClassifier(random_state=42))
])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model.fit(X_train, y_train)
print("Accuracy:", model.score(X_test, y_test))
```

Output:

```
Accuracy: 1.0
```

> Pipelines ensure **no data leakage** — preprocessing is always applied the same way to train and test sets.

---

## 6. Cross-Validation (Reliable Model Evaluation)

Instead of one train/test split, use **k-fold cross-validation**:

```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X, y, cv=5)
print("CV Scores:", scores)
print("Mean Accuracy:", scores.mean())
```

Cross-validation gives a **more robust estimate** of model performance.

---

## 7. Hyperparameter Tuning — Grid Search & Random Search

### **Grid Search**: Try all combinations

```python
from sklearn.model_selection import GridSearchCV

param_grid = {
    "classifier__n_estimators": [50, 100, 200],
    "classifier__max_depth": [None, 3, 5]
}

grid_search = GridSearchCV(model, param_grid, cv=3)
grid_search.fit(X, y)

print("Best Params:", grid_search.best_params_)
print("Best Score:", grid_search.best_score_)
```

---

### **Random Search**: Faster, samples combinations randomly

```python
from sklearn.model_selection import RandomizedSearchCV

param_dist = {
    "classifier__n_estimators": [50, 100, 200, 300],
    "classifier__max_depth": [None, 3, 5, 7],
    "classifier__min_samples_split": [2, 4, 6]
}

random_search = RandomizedSearchCV(model, param_distributions=param_dist, n_iter=5, cv=3, random_state=42)
random_search.fit(X, y)
print("Best Params:", random_search.best_params_)
```

---

## 8. Feature Importance (for Interpretability)

You can see which features matter most:

```python
best_model = random_search.best_estimator_.named_steps["classifier"]
print("Feature Importances:", best_model.feature_importances_)
```

> Helps identify which inputs most influence predictions — a key step in explainable AI.

---

## 9. Real-World Analogy

Imagine an ML model as a **factory**:

| Stage               | Equivalent                          |
| ------------------- | ----------------------------------- |
| Data Cleaning       | Quality check of raw materials      |
| Feature Engineering | Shaping parts for assembly          |
| Model Training      | Assembling machine components       |
| Tuning              | Calibrating machine for best output |
| Pipeline            | Entire automated assembly line      |

---

## 10. Complete Example — All-in-One ML Pipeline

```python
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

data = {
    "Age": [25, 30, None, 40, 35, 28, 50],
    "Gender": ["Male", "Female", "Female", None, "Male", "Male", "Female"],
    "Income": [50000, 60000, 52000, 58000, 62000, 45000, 80000],
    "Buys": [0, 1, 0, 1, 1, 0, 1]
}
df = pd.DataFrame(data)

X = df.drop("Buys", axis=1)
y = df["Buys"]

# Preprocessing pipeline
num_features = ["Age", "Income"]
cat_features = ["Gender"]

numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("num", numeric_transformer, num_features),
    ("cat", categorical_transformer, cat_features)
])

# Full pipeline
clf = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("model", RandomForestClassifier(random_state=42))
])

# Parameter tuning
param_grid = {
    "model__n_estimators": [50, 100, 150],
    "model__max_depth": [None, 5, 10]
}

grid = GridSearchCV(clf, param_grid, cv=3)
grid.fit(X, y)

print("Best Params:", grid.best_params_)
print("Best Score:", grid.best_score_)
```

---

## 11. Common Transformers & Techniques

| Task                  | Scikit-Learn Tool                    | Description                   |
| --------------------- | ------------------------------------ | ----------------------------- |
| Missing values        | `SimpleImputer`                      | Fill missing data             |
| Scaling               | `StandardScaler`, `MinMaxScaler`     | Normalize features            |
| Encoding              | `OneHotEncoder`, `LabelEncoder`      | Convert categories to numbers |
| Pipelines             | `Pipeline`                           | Combine preprocessing + model |
| Cross-validation      | `cross_val_score`                    | Evaluate models robustly      |
| Hyperparameter tuning | `GridSearchCV`, `RandomizedSearchCV` | Optimize models               |

---

## Mini Quiz

1. What is a Pipeline used for?
2. What is the main purpose of `ColumnTransformer`?
3. What’s the difference between Grid Search and Random Search?
4. Why is cross-validation better than a single test split?
5. How do you prevent data leakage during preprocessing?

---

##  Coding Challenge

Try this mini project:

* Load a dataset (`pd.read_csv()`)
* Handle missing values and categorical data
* Train two models (DecisionTree & RandomForest)
* Use `cross_val_score` to compare
* Tune hyperparameters with `GridSearchCV`

---

## Summary

| Concept             | Description                     |
| ------------------- | ------------------------------- |
| Feature Engineering | Transform raw data for learning |
| Imputation          | Handle missing values           |
| Encoding            | Convert categorical → numeric   |
| Scaling             | Normalize feature ranges        |
| Pipeline            | Combine steps into one workflow |
| Cross-Validation    | Reliable evaluation             |
| Grid Search         | Exhaustive tuning               |
| Random Search       | Faster, randomized tuning       |
 