"""File handling in Python.

Use 'with open()' for safe file operations - it automatically
closes the file, like Java's try-with-resources.
"""

import os
from pathlib import Path


def demonstrate_file_read() -> None:
    """Read files safely with context managers."""
    # Create a sample file
    test_file = Path("lesson-05-modules-packages/data/sample.txt")
    test_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Write to file
    with open(test_file, "w") as f:
        f.write("Hello Python File I/O!\n")
        f.write("This is line 2.\n")
        f.write("This is line 3.")
    
    # Read entire file
    print("1. Reading entire file:")
    with open(test_file, "r") as f:
        content = f.read()
        print(content)
    
    # Read line by line
    print("\n2. Reading line by line:")
    with open(test_file, "r") as f:
        for i, line in enumerate(f, 1):
            print(f"   Line {i}: {line.strip()}")


def demonstrate_file_write() -> None:
    """Write to files."""
    output_file = Path("lesson-05-modules-packages/data/output.txt")
    
    with open(output_file, "w") as f:
        f.write("This is written to a file.\n")
        f.write("File modes: 'r' (read), 'w' (write), 'a' (append)\n")
    
    print(f"\n3. Written to {output_file}")
    print("   File contents:")
    with open(output_file, "r") as f:
        print(f.read())


if __name__ == "__main__":
    print("=" * 60)
    print("File Handling")
    print("=" * 60)
    
    demonstrate_file_read()
    demonstrate_file_write()

