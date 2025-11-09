"""Basic plotting with Matplotlib.

Matplotlib is Python's main plotting library.
It's similar to Java's JFreeChart but more Pythonic.
"""

import matplotlib.pyplot as plt
import numpy as np


def demonstrate_line_plot() -> None:
    """Create a line plot."""
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    plt.figure(figsize=(8, 6))
    plt.plot(x, y, label="sin(x)")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("Line Plot")
    plt.legend()
    plt.grid(True)
    plt.savefig("lesson-08-visualization/data/line_plot.png")
    print("Saved line_plot.png")
    plt.close()


def demonstrate_scatter_plot() -> None:
    """Create a scatter plot."""
    x = np.random.randn(100)
    y = np.random.randn(100)
    
    plt.figure(figsize=(8, 6))
    plt.scatter(x, y, alpha=0.6)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title("Scatter Plot")
    plt.savefig("lesson-08-visualization/data/scatter_plot.png")
    print("Saved scatter_plot.png")
    plt.close()


def demonstrate_histogram() -> None:
    """Create a histogram."""
    data = np.random.normal(100, 15, 1000)
    
    plt.figure(figsize=(8, 6))
    plt.hist(data, bins=30, edgecolor="black")
    plt.xlabel("Value")
    plt.ylabel("Frequency")
    plt.title("Histogram")
    plt.savefig("lesson-08-visualization/data/histogram.png")
    print("Saved histogram.png")
    plt.close()


if __name__ == "__main__":
    import os
    os.makedirs("lesson-08-visualization/data", exist_ok=True)
    
    print("=" * 60)
    print("Matplotlib Basics")
    print("=" * 60)
    
    print("\n1. Line Plot:")
    demonstrate_line_plot()
    
    print("\n2. Scatter Plot:")
    demonstrate_scatter_plot()
    
    print("\n3. Histogram:")
    demonstrate_histogram()
    
    print("\nNote: Plots saved to lesson-08-visualization/data/")

