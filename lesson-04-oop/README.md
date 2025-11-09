# Lesson 04: Python OOP

Python's OOP is similar to Java but simpler. No access modifiers (just conventions), and you can overload operators with dunder methods.

## Files

1. **classes.py** - Basic classes and constructors
2. **encapsulation.py** - Naming conventions for private/protected (_ and __)
3. **inheritance.py** - Inheritance and using super()
4. **dunder_methods.py** - Special methods like __str__, __add__, __eq__
5. **abstract_classes.py** - Abstract base classes (like Java abstract classes)
6. **static_class_methods.py** - Static and class methods
7. **coding_exercise.py** - Practice exercise

## Running

```bash
python lesson-04-oop/classes.py
python lesson-04-oop/encapsulation.py
# ... etc
```

Tests:
```bash
pytest lesson-04-oop/tests/ -v
```

## Java vs Python OOP

| Concept | Java | Python |
|---------|------|--------|
| Constructor | `ClassName()` | `__init__(self)` |
| Private/Protected | Keywords | `_` and `__` (conventions) |
| Static methods | `static` keyword | `@staticmethod` |
| Abstract classes | `abstract` keyword | `abc` module |
| Operator overloading | No | Yes (dunder methods) |

**Note:** Python doesn't enforce access modifiers - it's all by convention. The `__` prefix does name-mangling though.

