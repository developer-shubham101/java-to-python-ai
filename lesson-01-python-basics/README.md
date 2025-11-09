# Lesson 01: Python Basics for Java Developers

If you're coming from Java, Python will feel familiar but different. This lesson covers the basics - syntax, typing, and how Python thinks about things.

## What's in Here

Each file shows a different concept:

1. **zen_of_python.py** - Python's design philosophy (fun easter egg)
2. **variables_dynamic_typing.py** - Dynamic typing vs Java's static typing
3. **indentation_structure.py** - How Python uses indentation instead of braces
4. **comments_docstrings.py** - Comments and documentation strings
5. **basic_data_types.py** - Basic types and how they map to Java
6. **type_checking.py** - How to check types at runtime
7. **input_output.py** - Reading input and printing output
8. **operators.py** - Operators (some are different from Java)
9. **multiple_assignment.py** - Tuple unpacking and swapping variables
10. **everything_is_object.py** - Everything in Python is an object (even ints!)
11. **coding_exercise.py** - Practice exercise

## Running the Examples

Just run any file directly:

```bash
python lesson-01-python-basics/zen_of_python.py
python lesson-01-python-basics/variables_dynamic_typing.py
# ... etc
```

Or run all the tests:

```bash
pytest lesson-01-python-basics/tests/ -v
```

## Key Differences from Java

The big things to remember:

1. **Dynamic typing** - Variables can change types (no `int x = 5`, just `x = 5`)
2. **Indentation matters** - No braces, Python uses indentation for blocks
3. **F-strings** - String formatting is way easier: `f"Hello {name}"`
4. **Operators** - `//` is integer division, `**` is power, `and`/`or`/`not` instead of `&&`/`||`/`!`
5. **Everything is an object** - Even `int` and `bool` have methods (unlike Java primitives)
6. **Tuple unpacking** - Swap variables easily: `x, y = y, x`

## Quick Reference

| Concept | Java | Python |
|---------|------|--------|
| Typing | Static | Dynamic |
| Blocks | `{}` | Indentation |
| Semicolons | Required | Not needed |
| Print | `System.out.println()` | `print()` |
| Variables | `int x = 5;` | `x = 5` |
| Null | `null` | `None` |
| Logic ops | `&&`, `\|\|`, `!` | `and`, `or`, `not` |

