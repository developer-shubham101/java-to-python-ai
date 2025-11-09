# Lesson 6: NumPy Essentials for AI/ML Developers

We've now reached the core of AI & ML coding in Python. From this point onward, we move into the mathematical and data-handling foundation of Machine Learning - and NumPy is the beating heart of it all.

If you ever wondered how Python (a dynamic language) can outperform Java or C++ in numerical workloads - this is where the magic begins.

## Goal

* Understand how NumPy arrays replace traditional lists and loops
* Learn vectorized operations (massively faster than pure Python)
* Perform matrix algebra (core to ML math)
* Compare with Java equivalents
* Prepare for pandas and ML model data handling

## What is NumPy?

NumPy = Numerical Python

It's a high-performance library that provides:

* n-dimensional arrays (faster than lists)
* vectorized math (no Python loops)
* linear algebra, statistics, random sampling
* The base layer for Pandas, TensorFlow, PyTorch, Scikit-learn, etc.

## Import and Basics

```python
import numpy as np

arr = np.array([1, 2, 3, 4])
print(arr)
print(type(arr))
```

Output:

```
[1 2 3 4]
<class 'numpy.ndarray'>
```

Think of `ndarray` as Java's `int[]`, but with superpowers - math operations, slicing, broadcasting, etc.

## Creating Arrays

### From lists:

```python
a = np.array([1, 2, 3])
```

### Multi-dimensional:

```python
b = np.array([[1, 2], [3, 4]])
```

### With zeros/ones/random:

```python
np.zeros((2, 3))        # 2x3 matrix of zeros
np.ones((3, 3))         # 3x3 matrix of ones
np.random.rand(2, 2)    # random values [0,1)
np.eye(3)               # 3x3 identity matrix
```

### Range & Linspace:

```python
np.arange(0, 10, 2)      # [0 2 4 6 8]
np.linspace(0, 1, 5)     # [0.  0.25 0.5 0.75 1.]
```

---

## 🧠 3. Array Properties

```python
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a.shape)   # (2, 3)
print(a.ndim)    # 2
print(a.size)    # 6
print(a.dtype)   # int64 (depends on system)
```

In Java, you’d use nested arrays:

```java
int[][] a = {{1,2,3}, {4,5,6}};
System.out.println(a.length);  // 2
```

But NumPy arrays carry **metadata + fast C-level computation**.

---

## 🧩 4. Indexing & Slicing

```python
arr = np.array([10, 20, 30, 40, 50])
print(arr[0])     # 10
print(arr[-1])    # 50
print(arr[1:4])   # [20 30 40]
```

Multi-dimensional:

```python
m = np.array([[1, 2, 3], [4, 5, 6]])
print(m[0, 2])     # 3
print(m[:, 1])     # [2 5]  (column)
print(m[1, :])     # [4 5 6] (row)
```

➡️ **Slicing returns views, not copies**, so modifying slices affects the original array unless you explicitly `.copy()` it.

---

## ⚙️ 5. Vectorized Operations (Key ML Concept)

Instead of loops:

```python
nums = np.array([1, 2, 3, 4])
print(nums * 2)          # [2 4 6 8]
print(nums + 10)         # [11 12 13 14]
print(nums ** 2)         # [1 4 9 16]
```

**In Java:**

```java
for (int i = 0; i < nums.length; i++) {
    nums[i] = nums[i] * 2;
}
```

→ Slower, explicit, verbose.

NumPy does **element-wise operations at C speed**, no Python-level iteration.

---

### Element-wise Operations

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)    # [5 7 9]
print(a * b)    # [4 10 18]
```

---

## 🧠 6. Matrix Operations (Core of ML/Deep Learning)

### Dot Product

```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(np.dot(a, b))
```

Output:

```
[[19 22]
 [43 50]]
```

Equivalent Java (conceptually):

```java
// Nested for-loops multiplying matrices
```

But NumPy does this in **optimized C code**.

---

### Transpose

```python
a.T
```

### Determinant, Inverse, etc.

```python
np.linalg.det(a)
np.linalg.inv(a)
```

---

## ⚙️ 7. Broadcasting (Very Important!)

Broadcasting allows operations between arrays of different shapes:

```python
a = np.array([[1, 2, 3], [4, 5, 6]])
b = np.array([10, 20, 30])
print(a + b)
```

Output:

```
[[11 22 33]
 [14 25 36]]
```

NumPy automatically “expands” smaller arrays to match dimensions — similar to implicit broadcasting in tensors (like PyTorch).

---

## 🧠 8. Useful Functions in ML Context

| Function                     | Description        |
| ---------------------------- | ------------------ |
| `np.mean(a)`                 | Mean               |
| `np.median(a)`               | Median             |
| `np.std(a)`                  | Standard deviation |
| `np.max(a), np.min(a)`       | Extremes           |
| `np.argmax(a), np.argmin(a)` | Index of max/min   |
| `np.sum(a, axis=0)`          | Column sums        |
| `np.sum(a, axis=1)`          | Row sums           |

---

### Example — Feature Normalization

```python
data = np.array([[1, 2], [3, 4], [5, 6]])
mean = np.mean(data, axis=0)
std = np.std(data, axis=0)
normalized = (data - mean) / std
print(normalized)
```

This is the **exact preprocessing logic** behind most ML pipelines.

---

## 🧩 9. Random Numbers (Used in ML for initialization, sampling)

```python
np.random.seed(42)
np.random.randint(0, 10, (2, 3))
np.random.randn(3, 3)   # normal distribution
```

➡️ Common in ML: initializing neural network weights, shuffling data, sampling mini-batches.

---

## 🧱 10. Saving and Loading Data

```python
np.save("data.npy", arr)           # save binary
loaded = np.load("data.npy")       # load
```

For text:

```python
np.savetxt("data.csv", arr, delimiter=",")
np.loadtxt("data.csv", delimiter=",")
```

---

## 🧠 Quick Recap

| Concept               | Python (NumPy) | Java Equivalent       |
| --------------------- | -------------- | --------------------- |
| Array Type            | `ndarray`      | `int[]`, `double[][]` |
| Elementwise Ops       | Vectorized     | Loops                 |
| Matrix Multiplication | `np.dot(a, b)` | Nested loops          |
| Mean, Std Dev         | `np.mean(a)`   | Manual sum + count    |
| Broadcasting          | Automatic      | Not built-in          |
| Performance           | C-level        | Depends on JVM        |

---

## 💡 Real-World Analogy

> Think of **NumPy arrays** as “Excel sheets on steroids” — except you can run thousands of rows of math instantly without writing formulas.

---

## 🧠 Mini Quiz

1. What’s the main difference between a NumPy array and a Python list?
2. What happens if you add arrays of shapes `(3, 3)` and `(1, 3)`?
3. What does `np.dot(a, b)` compute?
4. How do you compute column-wise means in a 2D array?
5. What’s broadcasting and why is it useful?

---

## 💻 Coding Exercise

Try this in a Jupyter notebook:

```python
import numpy as np

# 1. Create a 3x3 matrix of random integers between 1–10
A = np.random.randint(1, 10, (3, 3))
print("Matrix A:\n", A)

# 2. Compute its transpose and dot product with itself
B = A.T
print("A dot A^T:\n", np.dot(A, B))

# 3. Compute row-wise mean and std deviation
print("Row means:", np.mean(A, axis=1))
print("Row std:", np.std(A, axis=1))

# 4. Normalize A
A_norm = (A - np.mean(A)) / np.std(A)
print("Normalized A:\n", A_norm)
```
 