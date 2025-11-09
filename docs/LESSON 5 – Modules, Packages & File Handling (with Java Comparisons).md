# Lesson 5: Modules, Packages & File Handling

This is a crucial bridge between core Python and AI/ML project work. You'll use these concepts constantly - when loading datasets, organizing ML pipelines, or managing configuration files.

## Goal

* Understand how Python organizes code (modules vs packages)
* Learn how imports work (and differ from Java)
* Master file I/O - text, CSV, JSON
* See how these skills apply to real AI/ML projects

## Modules - Splitting Your Code

A module = any `.py` file that can be imported.

Example:
```
project/
 ├── main.py
 └── utils.py
```

`utils.py`:
```python
def greet(name):
    print(f"Hello, {name}")
```

`main.py`:
```python
import utils
utils.greet("Alice")
```

In Java terms, `utils.py` is like a class inside a package, and `import utils` is like `import com.app.utils.*`.

## Alias Imports

```python
import math as m
print(m.sqrt(25))
```

### Selective Imports

```python
from math import sqrt, pi
print(sqrt(16), pi)
```

### Wildcard Import (not recommended)

```python
from math import *
```

## Packages - Organizing Modules

A **package** = a folder with an `__init__.py` file.

Example structure:

```
mlproject/
 ├── data/
 │    ├── __init__.py
 │    └── loader.py
 └── models/
      ├── __init__.py
      └── linear_model.py
```

Usage:

```python
from data.loader import load_csv
from models.linear_model import LinearRegression
```

> In Java, packages are based on directory names too (e.g. `com.company.data`).

`__init__.py` can be empty or used to expose selective functionality.

---

## 🧠 3. The Import System in Action

When you `import something`:

1. Python searches the **current directory**
2. Then system paths (`sys.path`)
3. Then site-packages (third-party libs)

You can check:

```python
import sys
print(sys.path)
```

In AI projects, you’ll often add paths for custom modules like:

```python
import sys, os
sys.path.append(os.path.abspath(".."))
```

---

## ⚙️ 4. File Handling (Basics)

### Open and Read a File

```python
f = open("data.txt", "r")
content = f.read()
f.close()
print(content)
```

Better way (with context manager):

```python
with open("data.txt", "r") as f:
    content = f.read()
print(content)
```

➡️ Automatically closes the file — similar to Java’s try-with-resources.

---

### Write to a File

```python
with open("output.txt", "w") as f:
    f.write("Hello Python File I/O!")
```

Modes:

| Mode   | Meaning           |
| ------ | ----------------- |
| `"r"`  | read              |
| `"w"`  | write (overwrite) |
| `"a"`  | append            |
| `"r+"` | read + write      |

---

### Read Line by Line

```python
with open("data.txt") as f:
    for line in f:
        print(line.strip())
```

---

## 🧩 5. Working with CSV Files

Python has a built-in `csv` module (you’ll also use `pandas` later).

```python
import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
```

Write to CSV:

```python
with open("output.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Score"])
    writer.writerow(["Alice", 90])
```

---

## 🧱 6. Working with JSON Data (very common in ML APIs)

**Read JSON:**

```python
import json

with open("config.json", "r") as f:
    data = json.load(f)
print(data)
```

**Write JSON:**

```python
config = {"learning_rate": 0.01, "epochs": 10}
with open("config.json", "w") as f:
    json.dump(config, f, indent=4)
```

➡️ Similar to Java’s `ObjectMapper` from Jackson library.

---

## 🧠 7. File Handling in AI/ML Context

Real-world examples you’ll soon use:

* Reading datasets (CSV, JSON, images)
* Writing training logs and model outputs
* Loading configuration files (`config.json`, `.yaml`)
* Managing data pipelines and checkpoint files

Example (ML config file):

```python
with open("params.json") as f:
    params = json.load(f)

print(f"Training with LR={params['learning_rate']}, epochs={params['epochs']}")
```

---

## 🧩 8. Real-World Package Analogy

| Java Concept             | Python Equivalent          |
| ------------------------ | -------------------------- |
| `package com.ai.models;` | `from ai.models import *`  |
| `.jar` file (library)    | `.whl` file (Python wheel) |
| `import static`          | `from module import name`  |
| `Maven dependencies`     | `pip install package`      |

---

## 🧠 Mini Quiz

1. What does `__init__.py` do inside a package?
2. What’s the difference between `import math` and `from math import sqrt`?
3. What is the best practice for file handling in Python?
4. How do you write a dictionary to a JSON file?
5. Which module would you use to handle CSV data?

---

## 💻 Coding Exercise

Try this in a new folder named `lesson5_demo`:

```
lesson5_demo/
 ├── main.py
 ├── utils/
 │    ├── __init__.py
 │    └── io_tools.py
 └── data/
      └── scores.csv
```

`scores.csv`

```
name,score
Alice,90
Bob,85
Charlie,95
```

`utils/io_tools.py`

```python
import csv

def read_scores(filepath):
    with open(filepath, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)
```

`main.py`

```python
from utils.io_tools import read_scores

records = read_scores("data/scores.csv")
for r in records:
    print(f"{r['name']} scored {r['score']}")
```

✅ Run it → you’ve just read structured data like a mini AI dataset!

---

## 🧠 Summary

| Topic    | Key Idea                                     |
| -------- | -------------------------------------------- |
| Module   | Single Python file you can import            |
| Package  | Folder with `__init__.py` containing modules |
| File I/O | Use `with open()` for safe read/write        |
| CSV      | Structured data for ML datasets              |
| JSON     | Common for config and API exchange           |
 