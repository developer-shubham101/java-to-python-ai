# Lesson 05: Modules, Packages & File Handling

Organizing code into modules and working with files. Pretty straightforward stuff, but essential.

## Files

1. **modules.py** - How to import and use modules
2. **file_handling.py** - Reading and writing text files
3. **csv_handling.py** - Working with CSV files
4. **json_handling.py** - Reading/writing JSON (common for configs and APIs)

## Running

```bash
python lesson-05-modules-packages/modules.py
python lesson-05-modules-packages/file_handling.py
python lesson-05-modules-packages/csv_handling.py
python lesson-05-modules-packages/json_handling.py
```

Tests:
```bash
pytest lesson-05-modules-packages/tests/ -v
```

## Quick Notes

- **Module** = any `.py` file you can import
- **Package** = folder with `__init__.py` containing modules
- **File I/O** = use `with open()` (like Java's try-with-resources)
- **CSV** = use the `csv` module for structured data
- **JSON** = use `json` module (like Jackson in Java)

