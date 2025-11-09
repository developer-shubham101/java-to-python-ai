# Java to Python: AI, Machine Learning & Deep Learning Roadmap

If you're a Java developer looking to get into AI/ML, this repo has everything you need. I've converted all the lesson examples into runnable Python code with tests, so you can actually run things instead of just reading about them.

## 📚 Lessons

Here's what's covered. Each lesson has runnable code examples:

| Lesson | Title | Status | What You'll Learn |
|--------|-------|--------|-------------------|
| [Lesson 01](lesson-01-python-basics/) | Python Basics | ✅ Done | Python syntax basics, dynamic typing, how it differs from Java |
| [Lesson 02](lesson-02-data-structures/) | Data Structures | ✅ Done | Lists, tuples, sets, dicts - the building blocks of Python |
| [Lesson 03](lesson-03-functions-lambdas/) | Functions & Lambdas | ✅ Done | Functions, lambdas, map/filter/reduce - functional programming |
| [Lesson 04](lesson-04-oop/) | OOP in Python | ✅ Done | Classes, inheritance, dunder methods - OOP the Python way |
| [Lesson 05](lesson-05-modules-packages/) | Modules & Files | ✅ Done | How to organize code and work with files |
| [Lesson 06](lesson-06-numpy/) | NumPy | ✅ Done | Arrays and numerical computing - essential for ML |
| [Lesson 07](lesson-07-pandas/) | Pandas | ✅ Done | DataFrames and data manipulation |
| [Lesson 08](lesson-08-visualization/) | Visualization | ✅ Done | Plotting with Matplotlib |
| [Lesson 09](lesson-09-ml-fundamentals/) | ML Basics | ✅ Done | Scikit-learn fundamentals |
| [Lesson 10](lesson-10-advanced-ml/) | Advanced ML | ✅ Done | Feature engineering, pipelines, optimization |
| [Lesson 11](lesson-11-deep-learning/) | Deep Learning | ✅ Done | TensorFlow & Keras basics |
| [Lesson 12](lesson-12-advanced-dl/) | Advanced DL | ✅ Done | CNNs, RNNs, transfer learning |
| [Lesson 13](lesson-13-image-classification/) | Image Classification | ✅ Done | Full project from training to deployment |
| [Lesson 14](lesson-14-mlops/) | MLOps | ✅ Done | Docker, CI/CD, model deployment |
| [Lesson 15](lesson-15-cloud-deployment/) | Cloud Deployment | ✅ Done | Deploy to AWS, GCP, Hugging Face |

## 🚀 Getting Started

You'll need Python 3.8+ and pip. Then:

1. Clone this repo:
```bash
git clone <repository-url>
cd java-to-python
```

2. Set up a virtual environment (trust me, you want this):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install the dev tools:
```bash
pip install -r dev-requirements.txt
```

4. Install dependencies as you go through lessons:
```bash
pip install -r requirements.txt
```

## 📖 How to Use This

Each lesson folder has:
- Python example files you can actually run
- Tests (using pytest)
- A README with details
- Sometimes sample data files

To run examples, just execute the Python files directly:

```bash
# Run any example file
python lesson-01-python-basics/zen_of_python.py

# Or run all tests for a lesson
pytest lesson-01-python-basics/tests/ -v
```

## 🧪 Testing

Run all tests:
```bash
pytest -q
```

Or test a specific lesson:
```bash
pytest lesson-01-python-basics/tests/ -v
```

## 🎨 Code Quality

I use `black` for formatting and `mypy` for type checking:

```bash
black .
mypy . --ignore-missing-imports
```

## 📁 Project Structure

Pretty straightforward:
```
java-to-python/
├── docs/                    # Original lesson markdown files
├── lesson-01-python-basics/  # Each lesson has its own folder
│   ├── *.py                 # Example files
│   ├── tests/               # Unit tests
│   ├── data/                # Sample data (if needed)
│   └── README.md            # Lesson details
├── requirements.txt         # Dependencies
└── dev-requirements.txt    # Dev tools
```

## 📝 Where This Comes From

All the lessons are based on markdown files in `docs/`. The main roadmap is in `docs/AI, Machine Learning & Deep Learning — Complete Roadmap for a Senior Java Developer.md`, and each lesson has its own file.

## 🤝 Contributing

This is a learning repo - feel free to use it however you want. Each lesson is self-contained so you can jump around.

## 🎯 Progress

Check `INSTRUCTIONS.txt` if you want to see what's done and what's still pending.

