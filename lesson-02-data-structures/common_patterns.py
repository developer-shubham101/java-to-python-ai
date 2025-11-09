"""Common patterns used in AI/ML code.

Counter for frequencies, sorting, grouping, zipping - these patterns
appear constantly in data science and ML projects.
"""

from collections import Counter


def demonstrate_counter() -> None:
    """Count frequencies with Counter."""
    # Count frequencies
    words = ["cat", "dog", "cat", "bird", "dog", "cat"]
    counts = Counter(words)
    print(f"Words: {words}")
    print(f"Counts: {counts}")
    print(f"Most common: {counts.most_common(2)}")


def demonstrate_sorting() -> None:
    """Sort dictionaries and lists."""
    # Sort dictionary by value
    scores = {"Alice": 95, "Bob": 80, "Charlie": 70, "David": 90}
    
    # Sort by value (descending)
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    print(f"Original: {scores}")
    print(f"Sorted by value: {sorted_scores}")
    
    # Sort by key
    sorted_by_key = sorted(scores.items(), key=lambda x: x[0])
    print(f"Sorted by key: {sorted_by_key}")


def demonstrate_dict_comprehension_patterns() -> None:
    """Dictionary comprehension patterns."""
    # Create dictionary of squares
    squared = {x: x * x for x in range(5)}
    print(f"Squared: {squared}")
    
    # Filter dictionary
    scores = {"Alice": 95, "Bob": 80, "Charlie": 70, "David": 90}
    high_scores = {name: score for name, score in scores.items() if score >= 85}
    print(f"All scores: {scores}")
    print(f"High scores: {high_scores}")
    
    # Transform values
    doubled_scores = {name: score * 2 for name, score in scores.items()}
    print(f"Doubled scores: {doubled_scores}")


def demonstrate_grouping() -> None:
    """Group data by a key."""
    students = [
        {"name": "Alice", "grade": "A"},
        {"name": "Bob", "grade": "B"},
        {"name": "Charlie", "grade": "A"},
        {"name": "David", "grade": "C"}
    ]
    
    # Group by grade
    from collections import defaultdict
    grouped = defaultdict(list)
    for student in students:
        grouped[student["grade"]].append(student["name"])
    
    print(f"Students: {students}")
    print(f"Grouped by grade: {dict(grouped)}")


def demonstrate_zipping() -> None:
    """Zip lists together and unzip them."""
    names = ["Alice", "Bob", "Charlie"]
    scores = [95, 80, 70]
    
    # Zip into list of tuples
    zipped = list(zip(names, scores))
    print(f"Names: {names}")
    print(f"Scores: {scores}")
    print(f"Zipped: {zipped}")
    
    # Create dictionary from zipped lists
    score_dict = dict(zip(names, scores))
    print(f"Dictionary: {score_dict}")
    
    # Unzip
    names2, scores2 = zip(*zipped)
    print(f"Unzipped names: {names2}")
    print(f"Unzipped scores: {scores2}")


if __name__ == "__main__":
    print("=" * 60)
    print("Common Patterns in AI/ML")
    print("=" * 60)
    
    print("\n1. Counting Frequencies (Counter):")
    demonstrate_counter()
    
    print("\n2. Sorting:")
    demonstrate_sorting()
    
    print("\n3. Dictionary Comprehensions:")
    demonstrate_dict_comprehension_patterns()
    
    print("\n4. Grouping Data:")
    demonstrate_grouping()
    
    print("\n5. Zipping and Unzipping:")
    demonstrate_zipping()
    
    print("\nNote: These patterns are used constantly in AI/ML for data preprocessing.")

