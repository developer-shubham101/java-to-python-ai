"""CSV file handling.

CSV files are common for structured data in ML projects.
Python's csv module makes it easy to read and write them.
"""

import csv
from pathlib import Path


def demonstrate_csv_read() -> None:
    """Read CSV files."""
    csv_file = Path("lesson-05-modules-packages/data/students.csv")
    csv_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Create sample CSV
    with open(csv_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Score"])
        writer.writerow(["Alice", 90])
        writer.writerow(["Bob", 85])
        writer.writerow(["Charlie", 95])
    
    # Read CSV
    print("1. Reading CSV file:")
    with open(csv_file, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(f"   {row}")
    
    # Read CSV as dictionary
    print("\n2. Reading CSV as dictionary:")
    with open(csv_file, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"   {row['Name']}: {row['Score']}")


def demonstrate_csv_write() -> None:
    """Write CSV files."""
    output_file = Path("lesson-05-modules-packages/data/output.csv")
    
    with open(output_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Score"])
        writer.writerow(["Alice", 90])
        writer.writerow(["Bob", 80])
    
    print(f"\n3. Written CSV to {output_file}")


if __name__ == "__main__":
    print("=" * 60)
    print("CSV Handling")
    print("=" * 60)
    
    demonstrate_csv_read()
    demonstrate_csv_write()

