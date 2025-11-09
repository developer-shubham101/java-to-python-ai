# Lesson 14: MLOps, Docker & Model Deployment Automation

This lesson demonstrates a basic MLOps workflow, including model versioning, containerization with Docker, and a CI/CD pipeline using GitHub Actions.

## Files

- `app.py`: A FastAPI application that serves the latest version of the image classification model. It loads the model specified in `models/model_registry.json`.
- `train_model.py`: A script that simulates model training. It creates a dummy model, saves it with a versioned filename (e.g., `cifar10_vYYYYMMDD_HHMMSS.h5`) in the `models/` directory, and updates the `models/model_registry.json` to point to the new model.
- `Dockerfile`: A Dockerfile to containerize the FastAPI application.
- `requirements.txt`: Python dependencies for the project.
- `tests/test_app.py`: Pytest tests for the FastAPI application.
- `.github/workflows/deploy.yml`: A GitHub Actions workflow that automates testing and deployment.

## How to Run

### 1. Initial Model Training

First, you need to "train" a model. This will create a versioned model file and the model registry.

```bash
python -m lesson-14-mlops.train_model
```

This will create a `models` directory with a `.h5` model file and a `model_registry.json`.

### 2. Run the FastAPI Application

Once you have a model, you can run the FastAPI application locally.

```bash
uvicorn lesson-14-mlops.app:app --reload
```

Open your browser to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to access the API documentation and test the endpoints.

### 3. Run Tests

To run the automated tests, use pytest.

```bash
pytest lesson-14-mlops/tests/
```

### 4. Build and Run with Docker

To build the Docker image:

```bash
docker build -t image-classifier:latest -f lesson-14-mlops/Dockerfile .
```

To run the Docker container:

```bash
docker run -p 8000:8000 image-classifier
```

The API will be available at [http://localhost:8000](http://localhost:8000).

## CI/CD Pipeline

The `.github/workflows/deploy.yml` file defines a GitHub Actions workflow that will:
1.  Install dependencies.
2.  Run tests.
3.  Build a Docker image.
4.  (Optionally) Push the image to a container registry like Docker Hub.

This workflow is triggered on every push to the `main` branch.