# Lesson 02: Python Data Structures

Python's data structures are the foundation of everything you'll do in AI/ML. If you know Java collections, you'll recognize these - but Python makes them easier to use.

## What's Here

1. **lists.py** - Lists (like ArrayList, but simpler)
2. **tuples.py** - Immutable sequences (good for returning multiple values)
3. **sets.py** - Sets (like HashSet, removes duplicates automatically)
4. **dictionaries.py** - Dicts (like HashMap, key-value pairs)
5. **list_comprehensions.py** - The Pythonic way to build lists
6. **nested_structures.py** - Lists of lists, dicts of lists, etc.
7. **conversions.py** - Converting between different structures
8. **common_patterns.py** - Patterns you'll see constantly in ML code
9. **coding_exercise.py** - Practice exercise

## Running Examples

```bash
python lesson-02-data-structures/lists.py
python lesson-02-data-structures/tuples.py
# ... etc
```

Run tests:
```bash
pytest lesson-02-data-structures/tests/ -v
```

## Quick Reference

| Type    | Can Change? | Ordered? | Syntax           | Java Equivalent |
|---------|-------------|----------|------------------|-----------------|
| `list`  | ✅          | ✅       | `[1, 2, 3]`      | `ArrayList`     |
| `tuple` | ❌          | ✅       | `(1, 2, 3)`      | Immutable List  |
| `set`   | ✅          | ❌       | `{1, 2, 3}`      | `HashSet`       |
| `dict`  | ✅          | ✅       | `{"key": value}` | `HashMap`       |

**Pro tip:** List comprehensions are everywhere in Python ML code. Get comfortable with them.
