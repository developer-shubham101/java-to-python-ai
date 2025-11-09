# Lesson 15: Cloud Deployment — AWS, GCP & Hugging Face Spaces

This lesson provides a simple example of how to create a web interface for a machine learning model using Gradio and deploy it to Hugging Face Spaces.

## Files

- `app.py`: A Python script that uses Gradio to create a web UI for the CIFAR-10 image classification model.
- `requirements.txt`: The Python dependencies required to run the Gradio app.
- `tests/test_app.py`: Basic tests for the Gradio application.

## How to Run Locally

1.  **Install Dependencies**:
    ```bash
    pip install -r lesson-15-cloud-deployment/requirements.txt
    ```

2.  **Run the App**:
    You need a trained model file. The `app.py` script will create a dummy model for you if it doesn't find one at the default path (`models/cifar10_v20251109_120000.h5`).

    To run the app, execute the following command from the root of the project:
    ```bash
    python -m lesson-15-cloud-deployment.app
    ```
    This will start a local web server, and you can access the Gradio interface in your browser at the URL provided in the console (usually `http://127.0.0.1:7860`).

## How to Deploy to Hugging Face Spaces

Hugging Face Spaces is a free and easy way to host ML models and demos.

1.  **Create a Hugging Face Account**:
    If you don't have one, sign up at [huggingface.co](https://huggingface.co/).

2.  **Create a New Space**:
    - Go to [huggingface.co/spaces](https://huggingface.co/spaces) and click "New Space".
    - Give your space a name.
    - Select "Gradio" as the SDK.
    - Choose the "Public" visibility to share it with others.
    - Click "Create Space".

3.  **Upload Files**:
    You can upload files directly through the web interface or by cloning the repository that Hugging Face creates for your space. You will need to upload:
    - `app.py` (from this lesson)
    - `requirements.txt` (from this lesson)
    - Your trained model file (e.g., `cifar10_cnn_model.h5`). You may need to rename the model file or update the `MODEL_PATH` in `app.py` to match the name of your model file.

4.  **App is Live**:
    Once you push the files, Hugging Face Spaces will automatically build the environment and launch your application. You will have a public URL to your interactive model demo.