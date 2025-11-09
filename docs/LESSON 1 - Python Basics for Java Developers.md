# Lesson 1: Python Basics for Java Developers

If you're coming from Java, Python will feel familiar but different. This covers the basics - syntax, typing, and how Python thinks about things. These differences are why Python is so popular for AI/ML.

## Python Philosophy

Python emphasizes simplicity and readability. Try this in your Python console:

```python
import this
```

You'll see principles like "Beautiful is better than ugly" and "Readability counts". Python is like Java's younger, more expressive cousin - fewer lines, more flexibility.

## Variables & Dynamic Typing

In Java you declare types:
```java
int x = 10;
String name = "Alice";
```

In Python, no type declarations needed:
```python
x = 10
name = "Alice"
```

Python infers types dynamically. But that also means types can change at runtime:
```python
x = 10
x = "Now I'm a string"  # This works in Python!
```

In Java this would be a compile-time error. In Python it's fine, but you need to be careful.

## Indentation = Structure

Python doesn't use `{}` or `;` - indentation defines code blocks.

In Java:
```java
if (x > 5) {
    System.out.println("Big");
}
```

In Python:
```python
if x > 5:
    print("Big")
```

The `:` starts a block, and indentation (4 spaces by convention) defines scope. If you mix tabs and spaces, Python will throw an IndentationError.

## Comments & Docstrings

Single-line comments use `#`:
```python
# This is a comment
```

Multi-line comments/docstrings use triple quotes:
```python
"""
This is a multi-line comment or
a function/class documentation string.
"""
```

Docstrings are the preferred way to document code in Python.

## Basic Data Types

Here's how Java types map to Python:

| Java Type         | Python Equivalent               | Example           |
| ----------------- | ------------------------------- | ----------------- |
| `int`             | `int`                           | `x = 10`          |
| `double`, `float` | `float`                         | `pi = 3.14`       |
| `boolean`         | `bool`                          | `is_valid = True` |
| `char`            | `str` (single char is still a string) | `letter = 'a'`    |
| `String`          | `str`                           | `name = "Alice"`  |
| `null`            | `None`                          | `result = None`   |

Example:
```python
x = 10
pi = 3.14
is_valid = True
name = "Bob"
result = None
```

## Type Checking

Use `type()` or `isinstance()` to check types:
```python
x = 10
print(type(x))         # <class 'int'>
print(isinstance(x, int))  # True
```

Unlike Java's strict typing, you can reassign variables to different types:
```python
x = 42
x = "Hello"  # This works
```

## Basic Input/Output

In Java:
```java
System.out.println("Hello " + name);
```

In Python:
```python
print("Hello", name)
# or with f-strings (much cleaner):
print(f"Hello {name}")
```

F-strings are Python's formatted string literals - like Java's `String.format()` but way simpler.

For input:
```python
name = input("Enter your name: ")
print(f"Hi {name}!")
```

Note: `input()` always returns a string, so convert if needed:
```python
age = int(input("Enter age: "))
```

## Operators

Most operators are the same as Java, with a few differences:

* `+`, `-`, `*`, `/` - same as Java
* `//` - integer division (like Java's `/` for ints)
* `**` - power (Java doesn't have this)
* `%` - modulus, same as Java
* Comparison: `==`, `!=`, `<`, `>`, `<=`, `>=` - same
* Logical: `and`, `or`, `not` (instead of `&&`, `||`, `!`)

Example:
```python
a, b = 5, 2
print(a ** b)  # 25 (power)
print(a // b)  # 2 (integer division)
```

## Multiple Assignment

Python supports tuple unpacking:
```python
x, y, z = 10, 20, 30
x, y = y, x  # swap values easily - no temp variable needed!
```

In Java you'd need a temp variable for swapping.

## Everything Is an Object

In Python, even primitive types (`int`, `bool`, `str`) are objects. You can call methods directly:
```python
name = "Alice"
print(name.upper())  # ALICE
```

In Java, this only works on wrapper classes like `Integer` or `String`.

## Quick Recap

| Concept              | Java                   | Python      |
| -------------------- | ---------------------- | ----------- |
| Typing               | Static                 | Dynamic     |
| Blocks               | `{}`                   | Indentation |
| End of line          | `;`                    | Newline     |
| Print                | `System.out.println()` | `print()`   |
| Variable declaration | `int x = 5;`           | `x = 5`     |
| Null                 | `null`                 | `None`      |
| Logical ops          | `&&`, `\|\|`, `!`      | `and`, `or`, `not` |

## Quick Check

1. What happens if you write this in Python?
   ```python
   x = 10
   x = "ten"
   print(x + 5)
   ```
   Answer: It throws a runtime `TypeError` - you can't add a string and int.

2. What defines scope in Python? Indentation (not braces).

3. What's the Python equivalent of Java's `null`? `None`

4. How do you swap two variables? `x, y = y, x`

5. What's the output of `a // b, a / b` when `a=5, b=2`? `2 2.5` (integer division vs float division)

## Coding Exercise

Try this:
```python
# Take user input for name and age
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Display message using f-string
print(f"Hello {name}, next year you'll be {age + 1} years old!")

# Bonus: print the data types
print(type(name))
print(type(age))
```
