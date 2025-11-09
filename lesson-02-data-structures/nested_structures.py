"""Nested data structures.

Python allows deep nesting, which is common in ML data.
You can have lists of lists, lists of dicts, dicts of lists, etc.
"""


def demonstrate_nested_lists() -> None:
    """Nested lists - matrices and tensors."""
    # 2D matrix
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    
    print(f"Matrix: {matrix}")
    print(f"matrix[1][2] = {matrix[1][2]}")  # Access element
    
    # 3D structure
    tensor = [
        [[1, 2], [3, 4]],
        [[5, 6], [7, 8]]
    ]
    print(f"Tensor: {tensor}")
    print(f"tensor[0][1][0] = {tensor[0][1][0]}")


def demonstrate_list_of_dicts() -> None:
    """List of dictionaries - common for structured data."""
    students = [
        {"name": "Alice", "age": 20, "grade": 95},
        {"name": "Bob", "age": 21, "grade": 87},
        {"name": "Charlie", "age": 20, "grade": 92}
    ]
    
    print("Students:")
    for student in students:
        print(f"  {student['name']}: {student['grade']}")
    
    # Filter students with grade >= 90
    top_students = [s for s in students if s["grade"] >= 90]
    print(f"\nTop students: {top_students}")


def demonstrate_dict_of_lists() -> None:
    """Dictionary containing lists."""
    classes = {
        "math": [90, 85, 92, 88],
        "science": [87, 91, 89, 93],
        "english": [88, 90, 85, 91]
    }
    
    print("Class scores:")
    for subject, scores in classes.items():
        avg = sum(scores) / len(scores)
        print(f"  {subject}: {scores} (avg: {avg:.1f})")


def demonstrate_flattening() -> None:
    """Flatten nested structures with comprehensions."""
    matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    
    # Flatten using comprehension
    flattened = [num for row in matrix for num in row]
    print(f"Matrix: {matrix}")
    print(f"Flattened: {flattened}")


def demonstrate_nested_comprehensions() -> None:
    """Nested comprehensions for complex structures."""
    # Create matrix
    matrix = [[i * 3 + j for j in range(3)] for i in range(3)]
    print(f"Generated matrix: {matrix}")
    
    # Flatten and filter
    matrix2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    evens = [num for row in matrix2 for num in row if num % 2 == 0]
    print(f"Even numbers: {evens}")


if __name__ == "__main__":
    print("=" * 60)
    print("Nested Structures")
    print("=" * 60)
    
    print("\n1. Nested Lists (Matrices):")
    demonstrate_nested_lists()
    
    print("\n2. List of Dictionaries:")
    demonstrate_list_of_dicts()
    
    print("\n3. Dictionary of Lists:")
    demonstrate_dict_of_lists()
    
    print("\n4. Flattening:")
    demonstrate_flattening()
    
    print("\n5. Nested Comprehensions:")
    demonstrate_nested_comprehensions()
    
    print("\nNote: Nested structures are common in ML for representing multi-dimensional data.")

