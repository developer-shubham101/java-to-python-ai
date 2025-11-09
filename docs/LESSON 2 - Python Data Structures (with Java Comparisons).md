# Lesson 2: Python Data Structures

This is one of the most important lessons. These data structures are fundamental to everything in AI/ML - from holding datasets to managing tensor shapes in deep learning.

You'll find many similarities to Java's `List`, `Set`, and `Map`, but Python's syntax is more elegant and flexible.

## Lists (like Java's ArrayList, but more powerful)

In Java:
```java
List<Integer> numbers = new ArrayList<>();
numbers.add(10);
numbers.add(20);
```

In Python:
```python
numbers = [10, 20, 30]
numbers.append(40)
print(numbers)
```

Lists are dynamic - you can mix types:
```python
mixed = [10, "Alice", True, 3.14]
```

Indexing and slicing:
```python
print(numbers[0])    # 10
print(numbers[-1])   # 40 (negative index = from end)
print(numbers[1:3])  # [20, 30]
```

Lists are mutable (like ArrayList):
```python
numbers[1] = 99
print(numbers)  # [10, 99, 30, 40]
```

Common methods:
```python
numbers.append(50)
numbers.insert(1, 15)
numbers.remove(30)
numbers.pop()       # removes last
numbers.sort()
numbers.reverse()
```

Python lists are like ArrayLists that automatically resize and don't care about types.

## Tuples (immutable lists)

**In Java:** You might use a small class or `Pair<A, B>` for fixed-size groups.
**In Python:**

```python
point = (3, 4)
print(point[0])  # 3
```

Tuples are immutable - you can't change elements:
```python
point[0] = 5  # TypeError
```

Great for returning multiple values:

```python
def get_user():
    return ("Alice", 25)

name, age = get_user()
print(name, age)
```

When to use:
* Use `tuple` when the data is fixed (coordinates, RGB colors, DB rows).
* Use `list` when it's mutable.

## Sets (like Java's HashSet)

In Java:
```java
Set<String> cities = new HashSet<>();
cities.add("Paris");
cities.add("Tokyo");
```

In Python:
```python
cities = {"Paris", "Tokyo", "Paris"}  # duplicates auto-removed
print(cities)  # {'Paris', 'Tokyo'}
```

Key properties:
* Unordered
* Unique elements
* Fast membership checking

Common operations:

```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)  # Union {1,2,3,4,5}
print(a & b)  # Intersection {3}
print(a - b)  # Difference {1,2}
print(a ^ b)  # Symmetric difference {1,2,4,5}
```

## Dictionaries (like Java's HashMap)

In Java:
```java
Map<String, Integer> scores = new HashMap<>();
scores.put("Alice", 90);
scores.put("Bob", 80);
```

In Python:
```python
scores = {"Alice": 90, "Bob": 80}
print(scores["Alice"])  # 90
```

Add or update:
```python
scores["Charlie"] = 70
scores["Alice"] = 95
```

Remove:

```python
scores.pop("Bob")
```

➡️ **Iterate:**

```python
for name, score in scores.items():
    print(f"{name}: {score}")
```

➡️ **Dictionary methods:**

```python
scores.keys()     # dict_keys(['Alice', 'Charlie'])
scores.values()   # dict_values([95, 70])
scores.items()    # dict_items([('Alice', 95), ('Charlie', 70)])
```

## List Comprehensions - Pythonic Power Move

Instead of writing loops to build lists:

In Java:
```java
List<Integer> squares = new ArrayList<>();
for (int i = 0; i < 5; i++) {
    squares.add(i * i);
}
```

In Python:
```python
squares = [i * i for i in range(5)]
print(squares)  # [0, 1, 4, 9, 16]
```

With conditions:
```python
evens = [i for i in range(10) if i % 2 == 0]
print(evens)  # [0, 2, 4, 6, 8]
```

This syntax is heavily used in AI/ML code (data preprocessing, filtering, vector transformations, etc.)

## Nested Structures

Python allows deep nesting (and it's common in ML data):
```python
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

print(matrix[1][2])  # 6
```

Combine with comprehensions:
```python
flattened = [num for row in matrix for num in row]
print(flattened)  # [1, 2, 3, 4, 5, 6]
```

## Useful Conversions

```python
# List <-> Tuple
tuple([1, 2, 3])
list((1, 2, 3))

# List <-> Set
set([1, 2, 2, 3])   # {1,2,3}
list({1, 2, 3})     # [1,2,3]

# Dict from list of pairs
dict([("Alice", 90), ("Bob", 80)])
```

## Common Patterns You'll Use Constantly in AI/ML

Count frequencies:

  ```python
  from collections import Counter
  counts = Counter(["cat", "dog", "cat"])
  print(counts)  # Counter({'cat': 2, 'dog': 1})
  ```

Sort by value:
```python
scores = {"Alice": 95, "Bob": 80, "Charlie": 70}
sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
print(sorted_scores)  # [('Alice', 95), ('Bob', 80), ('Charlie', 70)]
```

Dictionary comprehension:

  ```python
  squared = {x: x*x for x in range(5)}
  print(squared)  # {0:0, 1:1, 2:4, 3:9, 4:16}
  ```

---

## 🧩 Quick Recap

| Type    | Mutable | Ordered              | Syntax           | Java Equivalent       |
| ------- | ------- | -------------------- | ---------------- | --------------------- |
| `list`  | ✅       | ✅                    | `[1, 2, 3]`      | `ArrayList`           |
| `tuple` | ❌       | ✅                    | `(1, 2, 3)`      | Immutable List / Pair |
| `set`   | ✅       | ❌                    | `{1, 2, 3}`      | `HashSet`             |
| `dict`  | ✅       | ✅ (since Python 3.7) | `{"key": value}` | `HashMap`             |

---

## 🧠 Mini Quiz (Check Your Understanding)

1. Which structure automatically removes duplicates?
2. What happens if you try to modify a tuple?
3. How do you get all keys of a dictionary?
4. What’s the Pythonic one-liner to get squares of even numbers from 0–9?
5. What’s the difference between `list()` and `tuple()`?

---

## 💻 Coding Exercise

Try the following:

```python
# 1. Create a list of your top 3 favorite programming languages
languages = ["Python", "Java", "C++"]

# 2. Add one more language
languages.append("Go")

# 3. Convert it into a tuple
languages_tuple = tuple(languages)

# 4. Make a set of unique letters from the languages
unique_letters = set("".join(languages))
print(unique_letters)

# 5. Create a dictionary mapping language -> length of name
lang_length = {lang: len(lang) for lang in languages}
print(lang_length)
```
 