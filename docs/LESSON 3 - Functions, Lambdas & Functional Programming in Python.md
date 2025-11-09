# Lesson 3: Functions, Lambdas & Functional Programming

This lesson is super important because functions are the building blocks of all ML/AI code - from feature transformations to model training.

## Goal

* Understand how Python defines and uses functions
* Learn anonymous (lambda) functions
* See how functional tools like `map`, `filter`, and `reduce` compare to Java Streams

## Defining Functions in Python

In Java:
```java
int add(int a, int b) {
    return a + b;
}
```

In Python:
```python
def add(a, b):
    return a + b
```

No need to specify types, indentation defines the block, and the return statement is optional (functions return `None` by default).

Example:

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
```

Output:
```
Hello, Alice!
```

## Functions Can Return Multiple Values

Unlike Java (which needs a wrapper class), Python can return multiple values easily:
```python
def divide(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder

q, r = divide(10, 3)
print(q, r)  # 3 1
```

## Default Parameters and Keyword Arguments

**Default arguments:**

```python
def greet(name="User"):
    print(f"Hello, {name}")

greet()        # Hello, User
greet("Bob")   # Hello, Bob
```

**Keyword arguments:**

```python
def power(base, exp):
    return base ** exp

print(power(exp=3, base=2))  # 8
```

> Think of this as Python’s version of *method overloading*, achieved through default parameters.

---

### 🧩 Variable-Length Arguments

Like Java’s varargs (`...`), Python supports:

```python
def add_all(*nums):
    return sum(nums)

print(add_all(1, 2, 3, 4))  # 10
```

And for key-value arguments:

```python
def show_info(**info):
    for k, v in info.items():
        print(f"{k}: {v}")

show_info(name="Alice", age=25, city="Paris")
```

---

## 🧠 2. Anonymous (Lambda) Functions

**In Java:**

```java
List<Integer> nums = Arrays.asList(1,2,3);
nums.stream().map(n -> n * n).forEach(System.out::println);
```

**In Python:**

```python
nums = [1, 2, 3]
squares = map(lambda n: n * n, nums)
print(list(squares))
```

Output:

```
[1, 4, 9]
```

➡️ Lambdas are single-line anonymous functions:

```python
lambda arguments: expression
```

Example:

```python
square = lambda x: x ** 2
print(square(5))  # 25
```

---

## ⚙️ 3. Functional Programming Tools

Python supports **map, filter, and reduce** — very similar to Java Streams.

---

### 🔹 `map(function, iterable)`

Applies a function to each element.

```python
nums = [1, 2, 3, 4]
result = map(lambda x: x * 2, nums)
print(list(result))  # [2, 4, 6, 8]
```

Equivalent in Java:

```java
nums.stream().map(x -> x * 2).collect(Collectors.toList());
```

---

### 🔹 `filter(function, iterable)`

Keeps only elements where the function returns `True`.

```python
nums = [1, 2, 3, 4, 5]
even = filter(lambda x: x % 2 == 0, nums)
print(list(even))  # [2, 4]
```

Equivalent in Java:

```java
nums.stream().filter(x -> x % 2 == 0).collect(Collectors.toList());
```

---

### 🔹 `reduce(function, iterable)`

Cumulatively applies a function to reduce the iterable to a single value.

```python
from functools import reduce

nums = [1, 2, 3, 4]
product = reduce(lambda a, b: a * b, nums)
print(product)  # 24
```

Equivalent in Java:

```java
nums.stream().reduce(1, (a, b) -> a * b);
```

---

### 🧠 4. List Comprehensions vs Functional Style

Python offers a more elegant alternative to `map`/`filter`: **list comprehensions**

Instead of:

```python
result = list(map(lambda x: x**2, range(5)))
```

You can write:

```python
result = [x**2 for x in range(5)]
```

Add a filter:

```python
even_squares = [x**2 for x in range(10) if x % 2 == 0]
```

✅ Cleaner, faster, and more Pythonic.

---

## 🧱 5. Higher-Order Functions

Functions are first-class citizens — you can:

* Pass them as arguments
* Return them from other functions

```python
def multiply_by(factor):
    def multiply(n):
        return n * factor
    return multiply

double = multiply_by(2)
print(double(5))  # 10
```

➡️ Equivalent concept: **Java functional interfaces** like `Function<T, R>`, `Predicate<T>`, etc.

---

## 🧩 6. Lambda Use Cases in AI/ML

Lambdas appear everywhere:

* Data preprocessing (`map`, `apply`, etc.)
* Filtering data in Pandas
* Activation functions (`lambda x: max(0, x)` for ReLU)
* Custom sorting or feature extraction

Example:

```python
data = ["apple", "banana", "pear"]
sorted_data = sorted(data, key=lambda s: len(s))
print(sorted_data)  # ['pear', 'apple', 'banana']
```

---

## 🧠 Quick Recap

| Concept                | Java                      | Python                    |
| ---------------------- | ------------------------- | ------------------------- |
| Function definition    | `int f(int x)`            | `def f(x):`               |
| Anonymous function     | `x -> x*x`                | `lambda x: x*x`           |
| Varargs                | `void f(int... nums)`     | `def f(*nums):`           |
| Default params         | Overloading               | Default arguments         |
| Streams API            | `map`, `filter`, `reduce` | `map`, `filter`, `reduce` |
| Return multiple values | Create wrapper class      | Return tuple              |

---

## 🧠 Mini Quiz

1. What does this output?

   ```python
   f = lambda x, y=2: x ** y
   print(f(3))
   print(f(3, 3))
   ```
2. What’s the difference between `*args` and `**kwargs`?
3. What happens if a Python function doesn’t return anything?
4. How do you square all numbers in `[1, 2, 3, 4]` using a list comprehension?
5. Which is more Pythonic — `map(lambda x: x+1, nums)` or `[x+1 for x in nums]`?

---

## 💻 Coding Exercise

Try this in a Python file or Jupyter cell:

```python
# 1. Define a function to find factorial of a number
def factorial(n):
    return 1 if n == 0 else n * factorial(n - 1)

print(factorial(5))  # 120

# 2. Use map and filter to process data
nums = list(range(1, 11))
squared_evens = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, nums)))
print(squared_evens)  # [4, 16, 36, 64, 100]

# 3. Use reduce to compute product of a list
from functools import reduce
product = reduce(lambda a, b: a * b, [1, 2, 3, 4])
print(product)  # 24
```
 