# Lesson 13: End-to-End Image Classification Project

This is the moment we've been building toward. You're now ready to apply everything you've learned - from Python fundamentals to Deep Learning - in a real-world AI project.

This lesson will show you how to train, save, and deploy a CNN model as a simple API that can classify images sent to it - a realistic workflow used in AI-driven applications like object recognition or automated tagging.

## Goal

By the end of this lesson, you’ll know how to:

* Build and train a CNN model for image classification
* Save and load trained models
* Serve predictions via a **FastAPI** REST endpoint
* Test it using an image input
* Understand the full MLOps-style workflow

---

## 1. Project Overview

You’ll build a model that can classify small color images (e.g. CIFAR-10 dataset).
Then, you’ll wrap it in a FastAPI web service that can handle image uploads and return predictions.

**Pipeline:**

```
Train CNN → Save Model → Build API → Load Model → Predict → Return JSON
```

## Step 1 – Train the Model

We’ll train a CNN using **TensorFlow/Keras** on CIFAR-10 (10 image classes).

```python
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.datasets import cifar10

# Load data
(X_train, y_train), (X_test, y_test) = cifar10.load_data()
X_train, X_test = X_train / 255.0, X_test / 255.0

# Class names for human-readable predictions
class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer',
               'dog', 'frog', 'horse', 'ship', 'truck']

# Build CNN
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

# Evaluate
test_loss, test_acc = model.evaluate(X_test, y_test)
print("Test Accuracy:", test_acc)

# Save model
model.save("cifar10_cnn_model.h5")
print("Model saved as cifar10_cnn_model.h5")
```

You now have a trained model (`cifar10_cnn_model.h5`) ready for deployment.

---

## 3. Step 2 – Load and Test the Model

Before deploying, verify the saved model can still make predictions:

```python
from tensorflow.keras.models import load_model
import numpy as np

model = load_model("cifar10_cnn_model.h5")

# Test with a random sample
pred = model.predict(X_test[:1])
print("Predicted class:", class_names[np.argmax(pred)])
```

Output should look like:

```
Predicted class: airplane
```

---

## 4. Step 3 – Create a FastAPI App for Deployment

Now we’ll turn the trained model into a **REST API**.

### Install dependencies:

```bash
pip install fastapi uvicorn python-multipart pillow tensorflow
```

---

### Create `app.py`

```python
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image

# Initialize API and load model
app = FastAPI(title="CIFAR-10 Image Classifier")
model = load_model("cifar10_cnn_model.h5")

class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer',
               'dog', 'frog', 'horse', 'ship', 'truck']

@app.get("/")
def home():
    return {"message": "Welcome to CIFAR-10 Image Classifier API"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # Read and preprocess image
    img = Image.open(file.file).resize((32, 32))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    # Make prediction
    preds = model.predict(img_array)
    pred_class = class_names[np.argmax(preds)]
    confidence = round(float(np.max(preds)) * 100, 2)
    
    return JSONResponse({
        "predicted_class": pred_class,
        "confidence": f"{confidence}%",
        "all_probabilities": {name: round(float(p)*100, 2) for name, p in zip(class_names, preds[0])}
    })
```

---

## 5. Step 4 – Run the API

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

Output:

```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

Open your browser → go to
👉 `http://127.0.0.1:8000/docs`

FastAPI automatically generates a **Swagger UI** interface for you to upload images and see predictions.

---

## 6. Step 5 – Test the Model

You can test your model via:

* Swagger UI (`/docs`)
* `curl` command
* Any REST client (like Postman)

Example using `curl`:

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
-F "file=@cat.jpg"
```

Response:

```json
{
  "predicted_class": "cat",
  "confidence": "92.37%",
  "all_probabilities": {
    "airplane": 0.12,
    "automobile": 0.07,
    "bird": 1.21,
    "cat": 92.37,
    "deer": 0.42,
    ...
  }
}
```

Congratulations — you just deployed a **deep learning image classifier API** 🎉

---

## 7. Project Structure Summary

```
project/
 ├── cifar10_cnn_model.h5      # trained model
 ├── app.py                    # FastAPI backend
 ├── sample_images/
 │     ├── cat.jpg
 │     ├── airplane.jpg
 │     └── dog.jpg
 └── requirements.txt
```

---

## 8. Scaling Up — Next Steps

You can easily extend this:

* Deploy to **Docker** or **AWS/GCP**
* Add an **HTML front-end** with file upload
* Use **Gunicorn + Nginx** for production
* Log predictions for monitoring (MLOps)
* Swap dataset/model (e.g. MobileNet, ResNet)

---

## Mini Quiz

1. What does `model.save()` do in Keras?
2. Why do we use `np.expand_dims()` before predicting?
3. What is the advantage of using FastAPI over Flask?
4. How does `/predict` handle uploaded files?
5. What’s the benefit of Swagger UI for your ML API?

---

##  Challenge Exercise

Enhance the project by:

1. Adding a second route `/batch_predict` that takes multiple images
2. Logging predictions (time + result) into a CSV file
3. Returning top 3 probable classes per image

This brings you closer to **real-world ML service design**.

---

## Summary

| Stage             | Tool/Concept                | Purpose                      |
| ----------------- | --------------------------- | ---------------------------- |
| Model Training    | TensorFlow/Keras            | Build CNN for classification |
| Model Persistence | `.save()` / `.load_model()` | Save and reuse trained model |
| API               | FastAPI                     | Serve predictions via REST   |
| Input Processing  | Pillow, NumPy               | Convert image → tensor       |
| Deployment        | Uvicorn / Docker            | Host model API               |
| Testing           | Swagger UI / curl           | Verify endpoint behavior     |
 