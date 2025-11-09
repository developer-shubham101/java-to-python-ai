# Lesson 12: Deep Learning Advanced — CNNs, RNNs & Transfer Learning

You're now stepping into the specialized architectures that power modern AI - from image recognition and speech understanding to chatbots and large language models like GPT.

This is where deep learning gets truly deep.

## Goal

By the end of this lesson, you’ll understand:

* How **Convolutional Neural Networks (CNNs)** work for images
* How **Recurrent Neural Networks (RNNs)** process sequential data
* The concept and workflow of **Transfer Learning**
* How to use **pretrained models** like ResNet, MobileNet, and BERT
* Build small CNN and RNN models in Keras

---

## 1. Why Specialized Architectures?

Traditional neural networks (fully connected **Dense** layers) treat every input neuron as independent.

But:

* **Images** have spatial structure (pixels nearby are related)
* **Text/speech** have temporal/sequential structure

So we need architectures that **understand relationships**:

* CNNs → spatial (2D grids)
* RNNs → temporal (1D sequences)

## Convolutional Neural Networks (CNNs)

Used for:

* Image classification (e.g. cat vs dog)
* Object detection (YOLO, SSD)
* Facial recognition, OCR, medical imaging

---

### CNN Concept

A **convolution layer** slides small filters (kernels) over the image to detect features like edges, corners, textures.

Then pooling reduces size → deeper layers detect complex features.

```
Input (Image)
 ↓
Conv Layer → Activation → Pooling → Flatten → Dense → Output
```

---

### CNN Building Blocks

| Layer        | Purpose                 |
| ------------ | ----------------------- |
| Conv2D       | Extract local features  |
| MaxPooling2D | Reduce spatial size     |
| Flatten      | Convert to 1D vector    |
| Dense        | Classification decision |

---

### Example — Image Classifier (MNIST Digits)

```python
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import mnist

# Load data
(X_train, y_train), (X_test, y_test) = mnist.load_data()

# Preprocess
X_train = X_train.reshape(-1, 28, 28, 1) / 255.0
X_test = X_test.reshape(-1, 28, 28, 1) / 255.0

# Build CNN
model = models.Sequential([
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),
    layers.MaxPooling2D((2,2)),
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D((2,2)),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])

# Compile & Train
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, epochs=5, validation_split=0.1)

# Evaluate
test_loss, test_acc = model.evaluate(X_test, y_test)
print("Test Accuracy:", test_acc)
```

CNNs reach **>98% accuracy** on MNIST — much better than traditional ML.

---

## 3. Understanding Convolutions

Each convolution filter learns to detect **patterns**:

* Layer 1 → edges & textures
* Layer 2 → shapes
* Layer 3 → complex objects

You can visualize filters and feature maps:

```python
model.summary()
```

---

## 4. Recurrent Neural Networks (RNNs)

### 🔍 Used for:

* Text (sentiment analysis, translation)
* Speech recognition
* Time-series forecasting

---

### RNN Concept

Unlike normal networks, RNNs have **memory** — they keep information from previous steps.

```
Input Sequence → RNN Layer (loops) → Output
```

Each step passes its **hidden state** forward:

```
hₜ = f(Wxₜ + Uhₜ₋₁ + b)
```

---

### RNN Example — Sentiment Analysis (Simple)

```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, SimpleRNN, Dense
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load dataset
num_words = 10000
(X_train, y_train), (X_test, y_test) = imdb.load_data(num_words=num_words)

# Pad sequences (equal length)
X_train = pad_sequences(X_train, maxlen=100)
X_test = pad_sequences(X_test, maxlen=100)

# Build RNN
model = Sequential([
    Embedding(input_dim=num_words, output_dim=32, input_length=100),
    SimpleRNN(64, activation='tanh'),
    Dense(1, activation='sigmoid')
])

# Compile & Train
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, epochs=3, batch_size=128, validation_split=0.2)
```

The model reads movie reviews and classifies them as **positive or negative**.

---

### RNN Variants

| Type     | Description                                        |
| -------- | -------------------------------------------------- |
| **RNN**  | Simple, remembers short sequences                  |
| **LSTM** | Long Short-Term Memory — handles long dependencies |
| **GRU**  | Gated Recurrent Unit — faster, similar power       |

In modern NLP, RNNs have mostly been replaced by **Transformers**, but they’re still foundational.

---

## 5. Transfer Learning — Reusing Pretrained Knowledge

> Why train from scratch when models already know useful patterns?

Transfer learning = **take a pretrained model** (e.g. on ImageNet) and **fine-tune** it on your data.

---

### Example — Using Pretrained MobileNet

```python
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import models, layers

# Load pretrained model (exclude top classifier layer)
base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(128,128,3))
base_model.trainable = False  # Freeze base

# Add custom head
model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
```

This lets you train on a small dataset in **minutes**, not hours — while still achieving high accuracy.

---

### Transfer Learning Workflow

1. Load pretrained model (`ResNet`, `VGG`, `MobileNet`, `BERT`, etc.)
2. Freeze base layers (retain learned weights)
3. Add new Dense layers for your specific task
4. Optionally unfreeze top layers for fine-tuning

---

## 6. Transfer Learning in NLP (BERT)

For text, the same principle applies — use pretrained models like **BERT**, **DistilBERT**, or **GPT** for language understanding.

Example (using Hugging Face Transformers):

```python
from transformers import pipeline
nlp = pipeline("sentiment-analysis")
print(nlp("This course is absolutely amazing!"))
```

Output:

```
[{'label': 'POSITIVE', 'score': 0.999}]
```

---

## 7. Comparing CNN, RNN, and Transformers

| Type            | Best For                 | Data Type           | Parallelizable | Modern Use                           |
| --------------- | ------------------------ | ------------------- | -------------- | ------------------------------------ |
| **CNN**         | Vision                   | Images              | Yes          | Vision models (ResNet, EfficientNet) |
| **RNN**         | Sequence                 | Text, Time          | No           | Legacy NLP                           |
| **Transformer** | Contextual Understanding | Text, Audio, Vision | Yes          | Modern AI (BERT, GPT, CLIP)          |

---

## 8. Practical Tips

* **Normalize inputs** (images → `/255.0`)
* Use **Dropout** for regularization
* Use **early stopping** to prevent overfitting
* Prefer **pretrained models** for small datasets
* For custom models: start small, visualize, then scale

---

## Mini Quiz

1. What’s the key difference between CNNs and RNNs?
2. Why do CNNs perform better on images than Dense networks?
3. What is Transfer Learning, and why is it efficient?
4. What’s the advantage of freezing layers in a pretrained model?
5. What architectures replaced RNNs for NLP tasks?

---

##  Coding Exercise

Try building a mini CNN for classifying images:

```python
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import cifar10

# Load data
(X_train, y_train), (X_test, y_test) = cifar10.load_data()
X_train, X_test = X_train / 255.0, X_test / 255.0

# Build model
model = models.Sequential([
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(32,32,3)),
    layers.MaxPooling2D((2,2)),
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D((2,2)),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])

# Compile & Train
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, epochs=5, validation_split=0.1)
model.evaluate(X_test, y_test)
```

---

## Summary

| Concept           | Description                           |
| ----------------- | ------------------------------------- |
| CNN               | Extracts spatial features from images |
| RNN               | Processes sequential/time-series data |
| LSTM/GRU          | Solve long-term memory issues         |
| Transfer Learning | Reuse pretrained models for new tasks |
| BERT / GPT        | Transformer-based language models     |
| MobileNet, ResNet | Pretrained CNNs for vision            |
| Pipeline          | Freeze → Replace Head → Fine-Tune     |
 