# Lesson 11: Deep Learning Foundations with TensorFlow & Keras

You've officially reached the core engine of modern AI. Up until now, we've covered traditional ML (structured data, linear/logistic models, trees, ensembles). Now we'll go beyond manual feature engineering - into neural networks that learn features automatically from raw data like text, sound, and images.

## Goal

By the end of this lesson, you’ll:

* Understand how **neural networks** work (conceptually & mathematically)
* Learn about **layers, activation functions, weights, biases, and training**
* Build and train a **deep learning model using TensorFlow/Keras**
* Visualize and evaluate training performance
* Understand the parallels with traditional ML

---

## 1. What Is Deep Learning?

> Deep Learning is a subset of Machine Learning that uses **artificial neural networks (ANNs)** to learn complex representations from data.

Instead of manually designing features (as in classical ML), a neural network **learns feature hierarchies automatically**.

---

### Analogy

| Task                 | ML Approach                           | DL Approach                                   |
| -------------------- | ------------------------------------- | --------------------------------------------- |
| Email Spam Detection | TF-IDF features + Logistic Regression | Feed raw text → Neural Net (LSTM/Transformer) |
| Image Classification | Extract edges, color histograms       | Feed raw pixels → CNN learns features         |
| Speech Recognition   | Manual MFCC features                  | Deep RNN learns directly from waveform        |

## The Building Block: The Artificial Neuron

Each neuron performs:

```
z = w₁x₁ + w₂x₂ + ... + b
a = activation(z)
```

Where:

* **x** → inputs (features)
* **w** → weights (learned parameters)
* **b** → bias
* **activation()** → introduces non-linearity

---

### Activation Functions

| Function | Formula                     | Use                                       |
| -------- | --------------------------- | ----------------------------------------- |
| Sigmoid  | 1 / (1 + e^-x)              | Binary outputs                            |
| ReLU     | max(0, x)                   | Most common, prevents vanishing gradients |
| Tanh     | (e^x - e^-x) / (e^x + e^-x) | Centered version of sigmoid               |
| Softmax  | exp(xᵢ)/Σexp(xⱼ)            | Multi-class classification                |

---

## 3. Neural Network Architecture

A neural network consists of:

```
Input Layer → Hidden Layers → Output Layer
```

Example for predicting exam scores:

```
Hours_Studied → [Dense → Dense → Dense] → Predicted_Score
```

---

## 4. Introducing TensorFlow & Keras

**TensorFlow** is Google’s deep learning framework.
**Keras** is its high-level API for fast prototyping.

Installation:

```bash
pip install tensorflow
```

Import:

```python
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
```

---

## 5. Building Your First Neural Network

We’ll predict student scores again — this time with a neural network.

```python
import numpy as np
from tensorflow import keras
from tensorflow.keras import layers

# Data
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]], dtype=float)
y = np.array([35, 40, 50, 55, 60, 65, 70, 75, 80, 85], dtype=float)

# Define model
model = keras.Sequential([
    layers.Dense(8, activation='relu', input_shape=[1]),
    layers.Dense(8, activation='relu'),
    layers.Dense(1)
])

# Compile model
model.compile(optimizer='adam', loss='mse', metrics=['mae'])

# Train model
history = model.fit(X, y, epochs=200, verbose=0)

# Evaluate
print("Training complete.")
print("Predicted for 11 hours:", model.predict([[11]]))
```

You just built a **2-layer neural network** that *learns the function mapping study hours → score.*

---

### Breakdown

| Step                | Meaning                                |
| ------------------- | -------------------------------------- |
| `Dense(8)`          | Fully connected layer with 8 neurons   |
| `activation='relu'` | Introduces non-linearity               |
| `optimizer='adam'`  | Adjusts weights using gradient descent |
| `loss='mse'`        | Mean Squared Error (regression loss)   |
| `epochs=200`        | Training iterations over the data      |

---

## 6. Visualizing Training Performance

You can visualize how loss changes during training:

```python
import matplotlib.pyplot as plt

plt.plot(history.history['loss'])
plt.title('Model Loss Over Epochs')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.show()
```

You’ll see loss dropping — that’s your model learning the relationship!

---

## 7. Classification Example — MNIST Digits 🧮

Let’s classify handwritten digits (0–9).

```python
from tensorflow.keras.datasets import mnist
from tensorflow.keras.utils import to_categorical

# Load dataset
(X_train, y_train), (X_test, y_test) = mnist.load_data()

# Preprocess
X_train = X_train.reshape((60000, 28*28)) / 255.0
X_test = X_test.reshape((10000, 28*28)) / 255.0
y_train = to_categorical(y_train)
y_test = to_categorical(y_test)

# Build model
model = keras.Sequential([
    layers.Dense(128, activation='relu', input_shape=(784,)),
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])

# Compile
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Train
model.fit(X_train, y_train, epochs=5, batch_size=32, validation_split=0.1)

# Evaluate
loss, acc = model.evaluate(X_test, y_test)
print("Test Accuracy:", acc)
```

You just trained a **neural classifier** that recognizes digits — with >95% accuracy in just a few epochs.

---

## 8. Key Deep Learning Concepts

| Concept              | Description                                         |
| -------------------- | --------------------------------------------------- |
| **Batch**            | Subset of data used per training step               |
| **Epoch**            | One full pass through the dataset                   |
| **Optimizer**        | Algorithm that updates weights (Adam, SGD, RMSProp) |
| **Loss Function**    | Measures model error                                |
| **Gradient Descent** | Adjusts weights to minimize loss                    |
| **Backpropagation**  | Propagates errors backward to update parameters     |

---

## 9. Comparing ML vs DL

| Step          | Traditional ML      | Deep Learning                    |
| ------------- | ------------------- | -------------------------------- |
| Input         | Engineered features | Raw data (pixels, text, audio)   |
| Model         | Linear, Tree, SVM   | Neural Network                   |
| Training Data | 100s–1000s samples  | 10⁴–10⁶+ samples                 |
| Compute       | CPU                 | GPU/TPU                          |
| Example       | Predict income      | Recognize speech, translate text |

---

## 10. Visualizing Model Layers

You can inspect your model structure:

```python
model.summary()
```

Example output:

```
Layer (type)     Output Shape   Param #
dense (Dense)     (None, 128)    100480
dense_1 (Dense)   (None, 64)     8256
dense_2 (Dense)   (None, 10)     650
```

Each layer learns **weights (parameters)** — these are the model’s *knowledge*.

---

## 11. Model Evaluation

For classification:

```python
from sklearn.metrics import confusion_matrix
import numpy as np

y_pred = np.argmax(model.predict(X_test), axis=1)
y_true = np.argmax(y_test, axis=1)
print(confusion_matrix(y_true, y_pred))
```

For regression:

```python
model.evaluate(X_test, y_test)
```

---

## Mini Quiz

1. What is the purpose of an activation function?
2. Why do we normalize inputs (e.g., divide by 255 for images)?
3. What’s the difference between `loss` and `accuracy`?
4. What optimizer adjusts weights during training?
5. What’s the difference between a Dense and Softmax layer?

---

##  Coding Exercise

Try this simple classification challenge:

```python
import tensorflow as tf
from tensorflow.keras import layers, Sequential

# Binary classification example
X = [[0,0],[0,1],[1,0],[1,1]]
y = [0,1,1,0]  # XOR

model = Sequential([
    layers.Dense(8, activation='relu', input_shape=(2,)),
    layers.Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X, y, epochs=500, verbose=0)
print("Predictions:", model.predict(X))
```

The neural net learns XOR — something *linear regression cannot do!*

---

## Summary

| Concept             | Description                              |
| ------------------- | ---------------------------------------- |
| Neural Network      | Collection of neurons arranged in layers |
| Activation Function | Adds non-linearity                       |
| Backpropagation     | Weight update process                    |
| Optimizer           | Algorithm to minimize loss               |
| Loss Function       | Quantifies error                         |
| TensorFlow/Keras    | Frameworks for Deep Learning             |
| Epochs & Batches    | Training iterations                      |
 