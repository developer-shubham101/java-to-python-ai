# Lesson 14: MLOps, Docker & Model Deployment Automation

You're now entering the final professional phase of your AI learning journey.

This is where Machine Learning meets DevOps - turning your trained models into reliable, scalable, production-grade systems.

You'll learn how real-world companies like Google, Netflix, or Amazon continuously train, deploy, and monitor ML models using MLOps pipelines.

## Goal

By the end of this lesson, you’ll be able to:

* Understand **MLOps** (Machine Learning Operations) and why it matters
* Containerize your ML model using **Docker**
* Automate deployment with **CI/CD** principles
* Implement model **versioning, monitoring, and retraining** strategies
* Build a professional deployment-ready ML workflow

---

## 🧱 1. What is MLOps?

> MLOps = Machine Learning + DevOps

Just like DevOps automates **software delivery**, MLOps automates **the full ML lifecycle** — from data to deployment.

---

### 🧩 MLOps Lifecycle

```
Data → Training → Validation → Deployment → Monitoring → Retraining
```

| Stage           | Description                        |
| --------------- | ---------------------------------- |
| Data Collection | Get new data regularly             |
| Training        | Build/update models automatically  |
| Validation      | Check performance metrics          |
| Deployment      | Push model to API or edge device   |
| Monitoring      | Track accuracy, drift, performance |
| Retraining      | Trigger retraining on new data     |

---

## ⚙️ 2. Why MLOps?

Without MLOps, ML models:
❌ Decay over time (data drift)
❌ Are hard to reproduce
❌ Break in production due to version mismatch
❌ Take months to redeploy manually

With MLOps:
✅ Reproducible training
✅ Automated deployment (CI/CD)
✅ Versioned models and datasets
✅ Continuous monitoring and retraining

---

## 🧱 3. Containerizing ML Models with Docker

### 🧠 Why Docker?

* Makes your model **portable** (same environment everywhere)
* Encapsulates dependencies
* Easy to deploy to cloud (AWS, GCP, Azure, etc.)

---

### Step 1: Create a `Dockerfile`

Assume you already have `app.py` (FastAPI model API) and `cifar10_cnn_model.h5`.

```dockerfile
# Base image with Python + TensorFlow
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# Expose port
EXPOSE 8000

# Start the FastAPI app
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

### Step 2: Create `requirements.txt`

```text
fastapi
uvicorn
tensorflow
pillow
numpy
python-multipart
```

---

### Step 3: Build the Image

```bash
docker build -t image-classifier:latest .
```

---

### Step 4: Run the Container

```bash
docker run -p 8000:8000 image-classifier
```

✅ Visit: [http://localhost:8000/docs](http://localhost:8000/docs)
You’ll see your ML model running inside Docker — production-ready!

---

## ⚙️ 4. Automating Model Deployment (CI/CD)

### 🧠 Concept:

Continuous Integration (CI) + Continuous Deployment (CD)

Whenever:

* New code is pushed
* New model is trained
  → Automatically build, test, and deploy.

---

### Example: GitHub Actions Workflow

Create `.github/workflows/deploy.yml`

```yaml
name: Deploy ML Model

on:
  push:
    branches:
      - main

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest

    steps:
    - name: Checkout repo
      uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: "3.10"

    - name: Install dependencies
      run: |
        pip install -r requirements.txt

    - name: Run tests
      run: pytest

    - name: Build Docker image
      run: docker build -t image-classifier:latest .

    - name: Push to Docker Hub
      run: |
        echo "${{ secrets.DOCKER_PASSWORD }}" | docker login -u ${{ secrets.DOCKER_USERNAME }} --password-stdin
        docker tag image-classifier ${{ secrets.DOCKER_USERNAME }}/image-classifier:latest
        docker push ${{ secrets.DOCKER_USERNAME }}/image-classifier:latest
```

✅ Each time you push to `main`, your model container is built and deployed automatically.

---

## 🧩 5. Model Versioning

Every time you retrain your model, **save it with version metadata**:

```python
from datetime import datetime
version = datetime.now().strftime("%Y%m%d_%H%M%S")
model.save(f"models/cifar10_v{version}.h5")
```

Maintain a small JSON registry:

```json
{
  "latest_model": "cifar10_v20251107_1400.h5",
  "previous_models": [
    "cifar10_v20251025_1030.h5",
    "cifar10_v20251018_0912.h5"
  ]
}
```

Your API can then **auto-load the latest model** on startup.

---

## 🧱 6. Monitoring Models in Production

Even perfect models degrade over time due to **data drift** or **concept drift**.

| Drift Type        | Example                                        |
| ----------------- | ---------------------------------------------- |
| Data Drift        | Input images change (e.g., new camera quality) |
| Concept Drift     | Meaning of “cat” evolves (new labels)          |
| Performance Drift | Accuracy slowly decreases                      |

---

### 🧠 Monitoring Metrics

* Prediction confidence
* Accuracy vs time
* Input data statistics
* Request frequency
* Latency per request

You can log these metrics with:

* **Prometheus + Grafana**
* **MLflow**
* **Weights & Biases (wandb)**

Example:

```python
import mlflow
mlflow.log_metric("accuracy", test_acc)
mlflow.log_param("epochs", 5)
mlflow.log_artifact("cifar10_cnn_model.h5")
```

---

## ⚙️ 7. Retraining & Continuous Learning

You can schedule **automated retraining** when:

* Model accuracy < threshold
* New data arrives
* Drift detected

Example pseudo-pipeline:

```bash
cronjob → fetch_new_data.py → retrain_model.py → evaluate → push_model → redeploy
```

For enterprise workflows, tools like:

* **Kubeflow**
* **Airflow**
* **MLflow**
* **SageMaker Pipelines**
  are used to automate all of this.

---

## 🧠 8. Real-World Analogy

| Phase   | Traditional Dev | Machine Learning   |
| ------- | --------------- | ------------------ |
| Build   | Compile code    | Train model        |
| Test    | Unit tests      | Validation metrics |
| Deploy  | Deploy app      | Deploy model API   |
| Monitor | Logs, uptime    | Accuracy, drift    |
| Update  | Code fix        | Model retraining   |

> MLOps = the “DevOps” of the AI world.

---

## 🧠 Mini Quiz

1. What problem does Docker solve for ML models?
2. Why do we version trained models?
3. What triggers a retraining pipeline?
4. Which tools are used for model monitoring?
5. What is the purpose of GitHub Actions in CI/CD?

---

## 💻 Hands-on Challenge

Enhance your image classifier deployment by:

1. Containerizing it with Docker (use the provided Dockerfile).
2. Pushing the image to **Docker Hub**.
3. Automating deployment via **GitHub Actions**.
4. Logging prediction stats to a file (timestamp + result + confidence).

✅ This setup will mimic a **production-ready MLOps pipeline**.

---

## 🧩 Summary

| Concept          | Tool / Technique             | Purpose                         |
| ---------------- | ---------------------------- | ------------------------------- |
| Containerization | Docker                       | Package and deploy model easily |
| CI/CD            | GitHub Actions, Jenkins      | Automate training & deployment  |
| Monitoring       | MLflow, Prometheus           | Track model performance         |
| Versioning       | Model naming/version control | Ensure reproducibility          |
| Retraining       | Scheduled pipelines          | Keep models updated             |
| Deployment       | FastAPI + Uvicorn            | Serve predictions as REST API   |
 