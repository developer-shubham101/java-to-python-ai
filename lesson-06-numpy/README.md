# Lesson 06: NumPy Essentials

NumPy is the foundation of everything in Python ML. It's like having fast arrays that can do math operations without loops.

## Files

1. **array_creation.py** - Creating arrays (zeros, ones, random, ranges)
2. **array_operations.py** - Array properties, indexing, vectorized operations
3. **linear_algebra.py** - Matrix operations and statistics

## Running

```bash
python lesson-06-numpy/array_creation.py
python lesson-06-numpy/array_operations.py
python lesson-06-numpy/linear_algebra.py
```

Tests:
```bash
pytest lesson-06-numpy/tests/ -v
```

## Install

Add to `requirements.txt`:
```
numpy>=1.24.0
```

## Key Concepts

- **ndarray** = NumPy's n-dimensional array (way faster than Python lists for numbers)
- **Vectorization** = operations on entire arrays without loops
- **Broadcasting** = operations between arrays of different shapes
- **Linear Algebra** = matrix operations (essential for ML)

