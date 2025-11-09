# Lesson 4: Python OOP Deep Dive

This is where your Java background really helps. We'll explore Python OOP - how it compares to Java, what's different, and how these differences empower AI frameworks like TensorFlow and PyTorch.

## Goal

* Master Python's class system
* Understand `self`, constructors, inheritance, and encapsulation
* Learn about "dunder" (`__double_underscore__`) methods
* Compare everything directly to Java OOP

## Defining a Class in Python

In Java:
```java
public class Person {
    private String name;

    public Person(String name) {
        this.name = name;
    }

    public void greet() {
        System.out.println("Hello, " + name);
    }
}
```

In Python:
```python
class Person:
    def __init__(self, name):     # constructor
        self.name = name          # instance variable

    def greet(self):              # method
        print(f"Hello, {self.name}")
```

Creating objects:
```python
p = Person("Alice")
p.greet()  # Hello, Alice
```

## Key Differences from Java

| Concept           | Java                             | Python                                           |
| ----------------- | -------------------------------- | ------------------------------------------------ |
| Constructor       | `public ClassName()`             | `def __init__(self)`                             |
| `this` keyword    | Used explicitly                  | `self` used explicitly in methods                |
| Access modifiers  | `public`, `private`, `protected` | Not enforced, only conventions (`_var`, `__var`) |
| Semicolons/braces | Required                         | Indentation-based                                |
| Class methods     | Explicit type signature          | No types unless using hints                      |
| Static context    | Supported with `static`          | Use `@staticmethod` decorator                    |

## Instance vs Class Variables

**In Java:**

```java
public class Dog {
    static int count = 0;
    String name;

    Dog(String name) {
        this.name = name;
        count++;
    }
}
```

**In Python:**

```python
class Dog:
    count = 0  # class variable

    def __init__(self, name):
        self.name = name    # instance variable
        Dog.count += 1

dog1 = Dog("Rex")
dog2 = Dog("Max")

print(Dog.count)  # 2
```

➡️ `self` refers to *instance data*,
➡️ `ClassName.variable` refers to *class-level data*.

---

## 🧠 3. Encapsulation (Soft Privacy)

Python doesn’t enforce access modifiers like Java (`private`, `protected`, `public`),
but uses naming conventions:

```python
class Account:
    def __init__(self, balance):
        self._balance = balance      # protected (by convention)
        self.__secret_code = "xyz"   # private (name-mangled)

a = Account(500)
print(a._balance)           # accessible, but "please don’t"
# print(a.__secret_code)    # ❌ AttributeError
print(a._Account__secret_code)  # 🧠 works via name mangling
```

> Python’s philosophy: *“We’re all adults here.”*
> You can access private data, but you **shouldn’t**.

---

## 🧱 4. Inheritance

**In Java:**

```java
class Animal {
    void speak() { System.out.println("Some sound"); }
}

class Dog extends Animal {
    void speak() { System.out.println("Woof"); }
}
```

**In Python:**

```python
class Animal:
    def speak(self):
        print("Some sound")

class Dog(Animal):           # inheritance
    def speak(self):
        print("Woof")

d = Dog()
d.speak()
```

---

### 🧩 Using `super()`

**In Java:**

```java
class Dog extends Animal {
    Dog() {
        super();
    }
}
```

**In Python:**

```python
class Dog(Animal):
    def __init__(self, name):
        super().__init__()
        self.name = name
```

---

### 🧠 Multiple Inheritance (Not in Java)

Python allows it (carefully!):

```python
class A: pass
class B: pass
class C(A, B): pass
```

Uses **MRO (Method Resolution Order)** to decide which parent’s method to call first.
You can check via:

```python
print(C.mro())
```

---

## ⚙️ 5. Class vs Static Methods

**Class methods** access the class itself,
**Static methods** don’t need `self` or `cls`.

```python
class MathOps:
    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def description(cls):
        return f"This is {cls.__name__} class."

print(MathOps.add(2, 3))         # 5
print(MathOps.description())     # This is MathOps class.
```

Equivalent in Java:

```java
class MathOps {
    static int add(int a, int b) { return a + b; }
}
```

---

## 🧩 6. Special ("Dunder") Methods

Python classes can override built-in operators and behavior via **dunder methods** (double underscores).

| Method     | Called When              | Example               |
| ---------- | ------------------------ | --------------------- |
| `__init__` | Object created           | Constructor           |
| `__str__`  | `print(obj)`             | Human-readable string |
| `__repr__` | `repr(obj)` or debugging | Developer string      |
| `__len__`  | `len(obj)`               | Length                |
| `__add__`  | `obj1 + obj2`            | Overload `+`          |
| `__eq__`   | `obj1 == obj2`           | Equality check        |

Example:

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

p1 = Point(1, 2)
p2 = Point(3, 4)
print(p1 + p2)  # (4, 6)
```

> Think of these like operator overloading or method overriding hooks.

---

## 🧩 7. Abstract Classes (via `abc`)

Unlike Java’s `abstract` keyword, Python uses the `abc` module:

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r ** 2
```

Now:

```python
s = Shape()   # ❌ TypeError
c = Circle(5)
print(c.area())  # 78.5
```

---

## 🧠 8. Real-World Example — AI Analogy

In deep learning libraries like **PyTorch**, you often subclass classes like this:

```python
import torch.nn as nn

class MyModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = nn.Linear(10, 2)

    def forward(self, x):
        return self.linear(x)
```

➡️ This is *exactly* how custom model architectures are defined — pure Python OOP.

---

## 🧩 Quick Recap

| Concept              | Java                     | Python                       |
| -------------------- | ------------------------ | ---------------------------- |
| Constructor          | `ClassName()`            | `__init__()`                 |
| Access modifiers     | Strict (`private`, etc.) | Convention-based (`_`, `__`) |
| Static methods       | `static` keyword         | `@staticmethod` decorator    |
| Abstract classes     | `abstract` keyword       | `abc` module                 |
| Interfaces           | `interface`              | Duck typing                  |
| Operator overload    | No                       | Dunder methods               |
| Multiple inheritance | No                       | Yes (with MRO)               |

---

## 🧠 Mini Quiz

1. What’s the Python equivalent of Java’s `this` keyword?
2. What’s the purpose of `super()` in Python?
3. What’s the difference between `@staticmethod` and `@classmethod`?
4. How would you make a class abstract in Python?
5. What happens when you print an object that has a `__str__` method?

---

## 💻 Coding Exercise

Try this small OOP program:

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, brand):
        self.brand = brand

    @abstractmethod
    def drive(self):
        pass

class Car(Vehicle):
    def __init__(self, brand, speed):
        super().__init__(brand)
        self.speed = speed

    def drive(self):
        print(f"{self.brand} car driving at {self.speed} km/h")

    def __str__(self):
        return f"Car(brand={self.brand}, speed={self.speed})"

my_car = Car("Tesla", 120)
my_car.drive()
print(my_car)
```

**Output:**

```
Tesla car driving at 120 km/h
Car(brand=Tesla, speed=120)
```
 